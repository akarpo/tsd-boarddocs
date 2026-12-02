"""Line-level attribution for 2026-12-01 (the 2026-11-10 / 11-17 method).

One reference voice per person: the cross-meeting library (settled specs, lines >= 5 s, via
backtest_voice, plus the settled 2026-11-10 spec that discover() still skips) blended with THIS
meeting's evidence-anchored turns -- a name the room says, a hand-off, a self-introduction. Every
line is scored and classified KEEP / MOVE / UNSURE / SHORT; 0.60 is the voice-alone bar.

Only nine diarized clusters for eleven-plus voices: D holds Recker's presentation and Haupt's
questions, and trustees are spread over C/E/F/H. Zendler and Melton were absent (chair, 1:48:22).

    scratch/venv-voice/bin/python transcription/examples/2026-12-01/reattrib.py [--json OUT]
"""
import collections, json, sys
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "transcription"))
import backtest_voice as bv  # noqa: E402

W = R / "scratch/tsd-transcripts/Troy School Board Meeting - 2026-12-01"
U = json.load(open(f"{W}.transcript.json"))["utterances"]
E = json.load(open(f"{W}.ecapa.json"))["utts"]

DEFAULT = {"A": "Nicole Gervais", "B": "Vital Anne", "C": "Christine DiPilato", "D": "David Recker",
           "E": "Emina Alic", "F": "Richard Machesky", "G": "Jordan Dennis", "H": "Dan Trudel",
           "I": "Kyle Anderson"}
ABSENT = {"Stephanie Zendler", "Audra Melton"}   # chair: "we'll have Stephanie and Audra watch this" (1:48:22)

SEEDS = {
    "Vital Anne": [("B", "0:28:45", "chairs: 'we go back to our agenda now'"), ("B", "2:30:53", "chairs: 'for the 15th'")],
    "Emina Alic": [("E", "2:01:36", "chair 2:05:57: 'like Mina is saying' about this question"), ("E", "2:02:47", "same question")],
    "Matt Haupt": [("D", "1:02:26", "chair: 'Matt, any questions?'"), ("D", "1:02:46", "continues his question")],
    "David Recker": [("D", "1:14:29", "opens the PA 146/26 item; addressed 'David' 1:31:53, 1:37:57"), ("D", "1:15:10", "same presentation")],
    "Christine DiPilato": [("C", "1:34:39", "Recker: 'to Christine's point' (1:35:17)"), ("C", "2:17:01", "answers 'So, Christine, right now...'")],
    "Jordan Dennis": [("G", "0:31:44", "presents eduCLIMBER after the intro"), ("G", "0:44:01", "'Jordan, who sets those thresholds up?' 'You're looking at him'")],
    "Nicole Gervais": [("A", "0:00:28", "presents the food service slides"), ("A", "0:06:32", "same")],
    "Kyle Anderson": [("I", "0:19:27", "Gervais: 'pass it over to Kyle'"), ("I", "0:19:44", "fund balance slide")],
    "Dan Trudel": [("H", "2:19:07", "chair: 'Sorry, Dan' then the Athens bids"), ("H", "2:20:09", "same")],
    "Richard Machesky": [("F", "2:37:09", "chair: 'Rich, were we gonna ... tech committee?'")],
}
EXTRA = {"Nancy Philippart", "Ayesha Potts", "Audra Melton", "Stephanie Zendler", "Kristine Griffor"}

key = {(u["speaker"], bv.hms(u["start"])): u for u in U}
cur = collections.defaultdict(list)
for n, rows in SEEDS.items():
    for cl, t, _why in rows:
        u = key[(cl, t)]
        v = E.get(str(u["start"]))
        assert v is not None, (n, t)
        cur[n].append(bv.nv(v))

SRC = bv.discover()
s10 = R / "transcription/examples/2026-11-10/speakers.json"
t10 = R / "scratch/tsd-transcripts/Troy School Board Meeting - 2026-11-10.transcript.json"
SRC.setdefault("2026-11-10", (t10, t10.with_name(t10.name.replace(".transcript.json", ".ecapa.json")), s10, "settled"))
prior = collections.defaultdict(list)
for d, src in SRC.items():
    if src[3] != "settled" or d == "2026-12-01":
        continue
    for ln in bv.load(d, src):
        if ln["v"] is not None and ln["d"] >= 5:
            prior[ln["gt"]].append(ln["v"])

REF = {}
for n in set(cur) | EXTRA:
    parts = []
    if cur.get(n):
        m = np.mean(cur[n], 0); parts.append(m / np.linalg.norm(m))
    if len(prior.get(n, [])) >= 6:
        parts.append(bv.centroid(prior[n]))
    if parts:
        m = np.mean(parts, 0); REF[n] = m / np.linalg.norm(m)
names = sorted(REF)

rows = []
seed_starts = {key[(cl, t)]["start"] for rs in SEEDS.values() for cl, t, _ in rs}
for u in U:
    d = (u["end"] - u["start"]) / 1000
    lab = DEFAULT[u["speaker"]]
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
    elif n1 in ABSENT:
        cls = "UNSURE"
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
by = collections.defaultdict(collections.Counter)
for r in rows:
    if r["cls"] != "SHORT" and r["d"] >= 3:
        by[r["cl"]][r["best"]] += 1
for cl in sorted(by):
    print(cl, DEFAULT[cl], dict(by[cl].most_common(6)))
