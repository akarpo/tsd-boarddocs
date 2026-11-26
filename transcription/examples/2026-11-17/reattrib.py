"""Line-level attribution for 2026-11-17 (the 2026-11-10 method).

One reference voice per person: the cross-meeting library (settled specs, lines >= 5 s, via
backtest_voice) blended with THIS meeting's evidence-anchored turns -- a motion or support the
chair names, a named hand-off, a camera close-up, a self-introduction. Every line is scored and
classified KEEP / MOVE / UNSURE / SHORT; the 0.60 voice-alone bar is the 2026-11-13 back-test's.

    scratch/venv-voice/bin/python transcription/examples/2026-11-17/reattrib.py [--json OUT]
"""
import collections, json, sys
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "transcription"))
import backtest_voice as bv  # noqa: E402

W = R / "scratch/tsd-transcripts/Troy School Board Meeting - 2026-11-17"
U = json.load(open(f"{W}.transcript.json"))["utterances"]
E = json.load(open(f"{W}.ecapa.json"))["utts"]

# Cluster defaults (camera, hand-offs and motions; see speakers.json notes).
DEFAULT = {"A": "Vital Anne", "B": "Richard Machesky", "C": "Ayesha Potts", "D": "Emina Alic",
           "E": "Unidentified speaker", "F": "Matt Haupt", "G": "Dan Trudel", "H": "Quinton Trudell",
           "I": "Unidentified speaker", "J": "Audra Melton", "K": "Ayesha Potts", "L": "Stephanie Zendler",
           "M": "Landon Ibrahim", "N": "Sahibajit Singh", "O": "Shyanne Kurzynski", "P": "Ahyoung Song"}
COACH_END = 8 * 60 * 1000        # C holds the Girl Botz coach until she leaves the podium (0:07:46)
MIXED = {"C", "D", "E", "I", "K"}

# Evidence-anchored seed turns: (cluster, H:MM:SS start, why).
SEEDS = {
    "Vital Anne": [("A", "0:00:04", "opens the meeting as chair"), ("A", "0:12:28", "calls the consent vote")],
    "Emina Alic": [("D", "0:51:45", "chair: 'Ms. Alic.'; close-up at 0:51:53")],
    "Matt Haupt": [("F", "0:12:20", "chair: 'moved by Mr. Haupt'"), ("F", "0:51:07", "close-up at 0:51:15")],
    "Audra Melton": [("J", "0:30:33", "chair: 'moved by Dr. Melton'"), ("J", "0:48:25", "chair: 'Dr. Melton?'; close-up 0:48:33")],
    "Ayesha Potts": [("C", "0:29:06", "chair: 'moved by Ms. Potts'"), ("C", "0:47:20", "chair: 'All right, Ms. Potts.'")],
    "Stephanie Zendler": [("L", "0:36:52", "chair: 'moved by Ms. Zendler'"), ("L", "0:46:20", "chair: 'Ms. Zandler, would you like to kick us off?'")],
    "Richard Machesky": [("B", "0:53:12", "chair: 'All right, Dr. Machesky.'"), ("B", "0:07:46", "photo hand-off as superintendent")],
    "Dan Trudel": [("G", "0:13:23", "chair hands the audit item to Mr. Trudel; he introduces Plante Moran")],
    "Quinton Trudell": [("H", "0:14:38", "podium, camera 0:14:46; introduced by Trudel")],
    "Judy Bunao": [("C", "0:03:03", "self-introduction at the podium, camera 0:04:50")],
    "Landon Ibrahim": [("M", "0:37:54", "name plate, camera 0:38:35")],
    "Sahibajit Singh": [("N", "0:40:48", "chair: 'Sahib Ajit, how are things at Athens'")],
    "Shyanne Kurzynski": [("O", "0:42:54", "name plate, camera 0:43:34")],
    "Ahyoung Song": [("P", "0:44:08", "name plate, camera 0:44:16")],
}


def default(u):
    if u["speaker"] == "C" and u["start"] < COACH_END:
        return "Judy Bunao"
    return DEFAULT[u["speaker"]]


key = {(u["speaker"], bv.hms(u["start"])): u for u in U}
cur = collections.defaultdict(list)
for n, rows in SEEDS.items():
    for cl, t, _why in rows:
        u = key[(cl, t)]
        v = E.get(str(u["start"]))
        assert v is not None, (n, t)
        cur[n].append(bv.nv(v))

SRC = bv.discover()
prior = collections.defaultdict(list)
for d, src in SRC.items():
    if src[3] != "settled":
        continue
    for ln in bv.load(d, src):
        if ln["v"] is not None and ln["d"] >= 5:
            prior[ln["gt"]].append(ln["v"])

REF = {}
for n in set(cur) | {"Christine DiPilato"}:
    parts = []
    if cur.get(n):
        m = np.mean(cur[n], 0); parts.append(m / np.linalg.norm(m))
    if len(prior.get(n, [])) >= 6:
        m = bv.centroid(prior[n]); parts.append(m)
    if parts:
        m = np.mean(parts, 0); REF[n] = m / np.linalg.norm(m)
names = sorted(REF)

rows = []
seed_starts = {key[(cl, t)]["start"] for rs in SEEDS.values() for cl, t, _ in rs}
for u in U:
    d = (u["end"] - u["start"]) / 1000
    lab = default(u)
    v = E.get(str(u["start"]))
    r = dict(t=bv.hms(u["start"]), st=u["start"], cl=u["speaker"], lab=lab, d=round(d, 1),
             seed=u["start"] in seed_starts, text=u["text"])
    if v is None or d < 1.5:
        r.update(cls="SHORT"); rows.append(r); continue
    v = bv.nv(v)
    sc = sorted(((float(REF[n] @ v), n) for n in names), reverse=True)
    (s1, n1), (s2, n2) = sc[0], sc[1]
    own = next((s for s, n in sc if n == lab), None)
    need_abs, need_m = (0.50, 0.10) if d >= 3 else (0.55, 0.15)
    if n1 == lab:
        cls = "KEEP" if (s1 >= 0.40 and s1 - s2 >= 0.05) else "UNSURE"
    elif s1 >= need_abs and s1 - (own if own is not None else -1) >= need_m and s1 - s2 >= 0.05:
        cls = "MOVE"
    else:
        cls = "UNSURE"
    r.update(cls=cls, best=n1, s1=round(s1, 2), n2=n2, s2=round(s2, 2), own=None if own is None else round(own, 2))
    rows.append(r)

if "--json" in sys.argv:
    json.dump(rows, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
print("refs (this meeting, library):", {n: (len(cur.get(n, [])), len(prior.get(n, []))) for n in names})
print("classes:", dict(collections.Counter(r["cls"] for r in rows)))
for r in rows:
    if r["cls"] == "KEEP" and r["cl"] not in MIXED:
        continue
    extra = f"{r.get('best','')[:14]:14} {r.get('s1','')!s:5} (own {r.get('own')}, 2nd {str(r.get('n2','')).split()[-1] if r.get('n2') else ''} {r.get('s2','')})" if r["cls"] != "SHORT" else ""
    print(f"{r['t']} {r['cl']} {r['d']:5.1f}s {r['cls']:6} {r['lab'][:16]:16} {extra} | {r['text'][:60]}")
