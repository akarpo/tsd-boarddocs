"""Generate + store per-document AI summaries (Opus, local, resumable).

Documents are grouped from _index/chunks.jsonl. "Pending" = a document whose url
is not yet in the D1 `summaries` table, so generation resumes across sessions and
days. The only expensive step is Claude writing the summaries — everything here is
plumbing.

  python summarize.py --stats                 # done / pending counts
  python summarize.py --next 20               # -> /tmp/tsd_batch.json (next 20 pending docs)
  #   Claude reads that batch and writes /tmp/tsd_summaries.json
  #      = { "<url>": {"paragraph": "...", "page": "...", "verbose": "..."}, ... }
  python summarize.py --store /tmp/tsd_summaries.json   # upsert to D1, marks them done
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import tsd_secrets

ROOT = Path(os.environ.get("TSD_BOE_ROOT") or
        Path(__file__).resolve().parent / "data" / "tsd-boe-data")
CHUNKS = ROOT / "_index" / "chunks.jsonl"
DB = os.environ.get("D1_DB", "tsd-boarddocs")
SUMPUT = os.environ.get("SUMMARYPUT_URL", "https://tsd-ingest.akarpo.workers.dev/summaryput")
SECRET = tsd_secrets.get("R2PUT_SECRET")  # env, else ~/Downloads/tsd-secrets.env
BATCH_JSON = Path("/tmp/tsd_batch.json")
STORE_BATCH = 10
# A safety ceiling on how much of one document is handed to a single agent --
# NOT a summarization budget. It was 6,000, which is the bug the whole
# re-summarization campaign existed to undo: a 100-page budget book was
# summarized from its cover page and table of contents, and nothing failed, so
# it stayed that way for 788 documents. Anything at or near a document's real
# length belongs here; batching, not truncation, is what keeps context bounded
# (see --batch-chars). Only one document in the corpus exceeds 153K characters.
TEXT_CAP = 200_000


def _post(rows):
    """POST a batch to /summaryput, retrying on timeout / transient errors.

    The FTS `sum:` writes get slow as the index grows, so a single POST can
    exceed the socket timeout; retry with backoff instead of losing the run.
    """
    body = json.dumps({"rows": rows}).encode()
    for attempt in range(4):
        try:
            req = urllib.request.Request(SUMPUT + "?secret=" + urllib.parse.quote(SECRET), data=body,
                                         method="POST", headers={"content-type": "application/json",
                                                                 "user-agent": "Mozilla/5.0"})
            urllib.request.urlopen(req, timeout=240).read()
            return
        except Exception:
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))


def _clean_json(s):
    """Tolerate a leading ```json fence if a subagent wrapped its output file."""
    s = s.strip()
    if s.startswith("```"):
        s = (s.split("\n", 1)[1] if "\n" in s else s).rsplit("```", 1)[0]
    return s.strip()


def docs():
    d = {}
    for line in CHUNKS.open(encoding="utf-8"):
        c = json.loads(line)
        u = c.get("url")
        if not u:
            continue
        e = d.setdefault(u, {"url": u, "title": c.get("title"), "meeting_date": c.get("meeting_date"),
                             "meeting_type": c.get("meeting_type"), "meeting_name": c.get("meeting_name"),
                             "agenda_item": c.get("agenda_item"), "_chunks": [], "_source": c.get("source")})
        e["_chunks"].append((c.get("chunk_idx", 0), c.get("text", "")))
    for e in d.values():
        # The extracted text the chunks were cut from, when it is on disk. Joining the
        # chunks repeats ~100 tokens at every boundary (build_index's overlap), so an
        # agent summing a listing from the joined text overcounts: on 2026-11-17 the
        # check register's joined text ran 1,506 lines against the file's 1,317.
        src = ROOT / "_text" / f"{e['_source']}.txt" if e.get("_source") else None
        if src is not None and src.exists():
            e["text"] = src.read_text(encoding="utf-8", errors="replace")[:TEXT_CAP]
        else:
            e["text"] = " ".join(t for _, t in sorted(e["_chunks"]))[:TEXT_CAP]
        del e["_chunks"], e["_source"]
    return d


def done_urls():
    """Return the set of already-summarized urls, retrying on transient D1 errors.

    A flaky wrangler call can return empty; treating that as "nothing done" would
    re-queue the whole corpus. Retry a few times before giving up.
    """
    for attempt in range(4):
        r = subprocess.run(["wrangler", "d1", "execute", DB, "--remote", "--yes", "--json",
                            "--command", "SELECT url FROM summaries;"], capture_output=True, text=True)
        try:
            res = {row["url"] for row in json.loads(r.stdout)[0]["results"]}
            if res:
                return res
        except Exception:
            pass
        if attempt < 3:
            time.sleep(2 * (attempt + 1))
    return set()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--next", type=int)
    ap.add_argument("--store")
    ap.add_argument("--store-dir", help="store every batch_*.json summary file in DIR to D1")
    ap.add_argument("--prep-batches", type=int, metavar="N", help="write next N pending docs into batch files for the workflow")
    ap.add_argument("--size", type=int, default=10, help="docs per batch file (legacy; --batch-chars packs better)")
    ap.add_argument("--batch-chars", type=int, default=96_000,
                    help="pack batches to about this many characters of source (default 96,000 "
                         "= ~24K tokens, matching the resummarize campaign's batch target)")
    ap.add_argument("--batch-dir", default="/tmp/tsd_batches")
    a = ap.parse_args()

    if a.store:
        sums = json.load(open(a.store))
        rows = [{"url": u, "paragraph": v.get("paragraph", ""), "page": v.get("page", ""),
                 "verbose": v.get("verbose", "")} for u, v in sums.items()]
        for i in range(0, len(rows), STORE_BATCH):
            _post(rows[i:i + STORE_BATCH])
        print(f"stored {len(rows)} summaries to D1")
        return 0

    if a.store_dir:
        # Storing nothing is always a mistake here — a typo'd path, an empty
        # directory, or unparseable files. Reporting "stored 0" and exiting 0
        # makes every one of those look like success, which is how a broken
        # pipeline stays broken. Each is a hard error instead.
        sdir = Path(a.store_dir)
        if not sdir.is_dir():
            print(f"ERROR: {sdir} is not a directory — nothing stored.", file=sys.stderr)
            return 2
        files = sorted(sdir.glob("batch_*.json"))
        if not files:
            print(f"ERROR: no batch_*.json in {sdir} — nothing stored.\n"
                  f"       Expected files named batch_000.json, batch_001.json, ...",
                  file=sys.stderr)
            return 2

        rows, skipped = [], []
        for f in files:
            try:
                data = json.loads(_clean_json(f.read_text(encoding="utf-8")))
            except Exception as e:
                print(f"  ! skip {f.name}: {e}", file=sys.stderr)
                skipped.append(f.name)
                continue
            items = data.items() if isinstance(data, dict) else ((v.get("url"), v) for v in data)
            for u, v in items:
                if u:
                    rows.append({"url": u, "paragraph": v.get("paragraph", ""),
                                 "page": v.get("page", ""), "verbose": v.get("verbose", "")})

        if not rows:
            print(f"ERROR: read {len(files)} file(s) in {sdir} but found no summaries "
                  f"({len(skipped)} unparseable) — nothing stored.", file=sys.stderr)
            return 2

        for i in range(0, len(rows), STORE_BATCH):
            _post(rows[i:i + STORE_BATCH])
        print(f"stored {len(rows)} summaries from {len(files) - len(skipped)}"
              f"/{len(files)} file(s) in {sdir} to D1")
        if skipped:
            print(f"WARNING: {len(skipped)} file(s) skipped as unparseable: "
                  f"{', '.join(skipped[:5])}{' ...' if len(skipped) > 5 else ''}",
                  file=sys.stderr)
            return 1
        return 0

    d = docs()
    done = done_urls()
    if not done and (a.prep_batches or a.next is not None):
        print("ABORT: D1 returned 0 summarized urls (transient error?) — refusing to re-queue "
              "the whole corpus. Wait a moment and retry.", file=sys.stderr)
        return 1
    pending = [e for u, e in d.items() if u not in done]
    pending.sort(key=lambda e: e.get("meeting_date") or "", reverse=True)  # recent first

    if a.prep_batches:
        bdir = Path(a.batch_dir)
        bdir.mkdir(parents=True, exist_ok=True)
        for f in bdir.glob("batch_*.json"):
            f.unlink()
        sel = pending[:a.prep_batches]
        # Pack by CHARACTERS, not by document count. A fixed --size mixes a
        # 153K-char budget book with nine one-page agendas into the same agent,
        # so the batch that most needs room is the one that gets least. A
        # document larger than the target gets a batch to itself rather than
        # being cut.
        nb = 0
        batch, used = [], 0
        def flush():
            nonlocal batch, used, nb
            if not batch:
                return
            (bdir / f"batch_{nb:03d}.json").write_text(
                json.dumps(batch, ensure_ascii=False, indent=1))
            nb += 1
            batch, used = [], 0
        for e in sel:
            n = len(e.get("text") or "")
            if batch and used + n > a.batch_chars:
                flush()
            batch.append(e)
            used += n
            if used >= a.batch_chars:
                flush()
        flush()
        chars = sum(len(e.get("text") or "") for e in sel)
        print(f"prepped {len(sel)} docs ({chars:,} chars) -> {nb} batch files in {bdir}  "
              f"({len(pending):,} pending total)")
        return 0

    if a.stats:
        print(f"docs: {len(d):,}  summarized: {len(done):,}  pending: {len(pending):,}")
        return 0

    n = a.next or 20
    batch = pending[:n]
    BATCH_JSON.write_text(json.dumps(batch, ensure_ascii=False, indent=1))
    print(f"wrote {len(batch)} pending docs -> {BATCH_JSON}  ({len(pending):,} pending total)")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
