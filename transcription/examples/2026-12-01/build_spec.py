"""Build transcription/examples/2026-12-01/speakers.json from reattrib.py's rows plus the
decisions below (the owner's confidence rule: a line is named only when voice and context agree).

    scratch/venv-voice/bin/python transcription/examples/2026-12-01/reattrib.py \
        --json scratch/tsd-transcripts/reattrib_rows_2026-12-01.json
    python3 transcription/examples/2026-12-01/build_spec.py
"""
import collections, json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
rows = json.load(open(R / "scratch/tsd-transcripts/reattrib_rows_2026-12-01.json"))
U = "Unidentified speaker"


def ms(h):
    a, b, c = map(int, h.split(":")); return (a * 3600 + b * 60 + c) * 1000


MAPPING = {"A": "Nicole Gervais", "B": "Vital Anne", "C": "Christine DiPilato", "D": "David Recker",
           "E": "Emina Alic", "F": "Richard Machesky", "G": "Jordan Dennis", "H": "Dan Trudel",
           "I": "Kyle Anderson"}
MIXED = {"C", "D", "E", "F", "G", "H"}          # clusters known to hold more than one voice
ABSENT = {"Stephanie Zendler", "Audra Melton"}
# Presenters' windows: outside them the cluster's lines are not that person.
SPLITS = [
    {"cluster": "A", "at_ms": ms("0:27:55"), "before": "Nicole Gervais", "after": U,
     "note": "Gervais presented the lunch item and left with Anderson at 0:27:53 ('thank you both' / 'Have a good night'); A's later lines are short interjections from the table"},
    {"cluster": "I", "at_ms": ms("0:27:55"), "before": "Kyle Anderson", "after": U,
     "note": "Anderson ('pass it over to Kyle', 0:19:17) left with Gervais at 0:27:53; I's later lines are one- and two-word interjections ('I think I'm good' at 2:34:18 answers the MASB question)"},
    {"cluster": "G", "at_ms": ms("0:28:45"), "before": U, "after": "Jordan Dennis",
     "note": "Dr. Jordan Dennis (Supervisor, Data and Research) presents eduCLIMBER from the chair's hand-off at 0:28:45; G's earlier lines (the lunch item) are not his; after 1:14:22 see reassign"},
    {"cluster": "D", "at_ms": ms("2:18:30"), "before": "David Recker", "after": U,
     "note": "Recker ('Dr. Recker' 0:38:15; 'David' 1:31:53, 1:37:57) is thanked at 2:18:19 ('Thank you, Dr. Ricker'); D's later lines are fragments"},
]
MOVES = {  # voice >= bar, context agrees (read line by line; frames for Potts)
    "Matt Haupt": ["0:55:49", "1:02:26", "1:02:34", "1:02:46", "1:02:55", "1:03:03", "1:04:00"],
    "Ayesha Potts": ["1:05:41", "1:11:16", "1:11:57", "1:12:02", "1:37:59", "2:16:54", "2:29:32"],
    "Nicole Gervais": ["0:04:07"],
    "Jordan Dennis": ["1:03:43"],
    "Emina Alic": ["1:42:13", "2:41:18", "2:46:20"],
}
REJECT_MOVES = {"2:29:06", "2:43:34"}   # voice disagrees with context, no frame settles it -> Unidentified
KEEP_DEFAULT = {"1:49:40", "2:18:19"}   # top voice is an absent trustee; the cluster's own voice is a close second

by_t = {}
for r in rows:
    by_t.setdefault(r["t"], []).append(r)
reassign = collections.defaultdict(list)
moved = set()
for name, ts in MOVES.items():
    for t in ts:
        (r,) = [x for x in by_t[t] if x.get("best") == name or x["cls"] == "MOVE"][:1]
        reassign[name].append(r["st"]); moved.add(r["st"])

def default_after_splits(r):
    for s in SPLITS:
        if s["cluster"] == r["cl"]:
            return s["before"] if r["st"] < s["at_ms"] else s["after"]
    return MAPPING[r["cl"]]

for r in rows:
    if r["st"] in moved:
        continue
    d = default_after_splits(r)
    if d == U:
        continue
    unid = False
    if r["t"] in REJECT_MOVES:
        unid = True
    elif r["cl"] == "G" and r["st"] >= ms("1:14:22"):
        unid = True                                  # after Dennis's item
    elif r["cl"] in MIXED:
        if r["cls"] == "SHORT":
            unid = True                              # sub-1.5 s line in a mixed cluster
        elif r["cls"] == "UNSURE" and r.get("best") != MAPPING[r["cl"]] and r["t"] not in KEEP_DEFAULT:
            unid = True                              # voice and cluster disagree
        elif r["cls"] == "MOVE":
            unid = True                              # a move not accepted above
    if unid:
        reassign[U].append(r["st"])

starts = collections.Counter(r["st"] for r in rows)
dup = [s for s, n in starts.items() if n > 1]
for n in list(reassign):
    reassign[n] = sorted(s for s in reassign[n] if s not in dup)

spec = {
    "_comment": ("2026-12-01 Workshop (Troy High). Transcript 6d288863-1995-44af-94ec-1ced6345107c, TelVue 1071158 "
                 "(the room camera's Teams-style recording: two speaker-tracking close-ups over a wide strip), 2:47:03, "
                 "nine diarized clusters. Resolved from the names the room says (the chair's hand-offs, 'Matt, any questions?', "
                 "'David', 'to Christine's point', 'like Mina is saying', 'pass it over to Kyle'), the June 1, 2026 packet "
                 "(Nicole Gervais), the January 20, 2026 minutes (Dr. Jordan Dennis), name plates and close-ups, and ECAPA "
                 "voiceprints scored line by line against the cross-meeting library (with the settled 2026-11-10 spec) blended "
                 "with this meeting's anchored turns (reattrib.py). Lines where voice and context do not agree are "
                 "'Unidentified speaker'."),
    "speakers": [
        {"name": "Vital Anne", "description": "Board President 2026; chairs: announces agenda items, asks most questions"},
        {"name": "Emina Alic", "description": "Trustee, addressed as Mina"},
        {"name": "Matt Haupt", "description": "Trustee"},
        {"name": "Ayesha Potts", "description": "Trustee"},
        {"name": "Richard Machesky", "description": "Superintendent"},
        {"name": "Dan Trudel", "description": "Assistant Superintendent for Business Services; presents the Athens bids"},
        {"name": "Christine DiPilato", "description": "Assistant Superintendent for Secondary Instruction; presents middle school math"},
        {"name": "David Recker", "description": "Teaching and Learning; presents PA 146 and PA 26 professional learning"},
        {"name": "Jordan Dennis", "description": "Supervisor, Data and Research; presents eduCLIMBER"},
        {"name": "Nicole Gervais", "description": "Food Service Director, Chartwells; presents the lunch update"},
    ],
    "mapping": MAPPING,
    "splits": SPLITS,
    "reassign": [{"name": n, "start_ms": v} for n, v in sorted(reassign.items()) if v],
    "notes": [
        "Attendance: Zendler and Melton absent (the chair at 1:48:22: 'we'll have Stephanie and Audra watch this'; at 0:29:18 Anne says Zendler would likely not join). Anne, Alic, Haupt and Potts speak. Philippart is not heard; nothing in the meeting says whether she attended, so the spec claims neither.",
        "Potts: seven lines filed under E (Alic) and C score her library voice 0.57-0.83 (library alone, without this meeting's seeds: 0.64-0.83) against 0.14-0.30 for Alic; the close-ups at 1:11:25, 1:12:05, 1:38:01 and 2:16:57 show her (black hair with bangs, glasses, denim jacket; the AYESHA POTTS plate on 11-17).",
        "Haupt: D holds Recker's presentation and Haupt's questions; the chair's 'Matt, any questions?' (1:02:21) is answered by D, the close-up at 1:02:30 shows the Matt Haupt plate, and the library alone scores his lines 0.68-0.74. One question runs across D and H (1:02:46-1:03:03).",
        "Alic: E is hers (library alone 0.73-0.87 on every long turn); the chair's 'like Mina is saying' (2:05:57) names the 2:01:36 question.",
        "Guests: Nicole Gervais, Food Service Director, Chartwells (June 1, 2026 workshop presenters); Kyle Anderson, finance director; Dr. Jordan Dennis, Supervisor, Data and Research (contract approved January 20, 2026; the chair's 'Thank you, Dennis', DiPilato's 'Dr. Dennis'); Dr. David Recker. Kate Hannibal and Colleen Chick are mentioned, not heard.",
        "Rejected moves: 2:29:06 (Machesky 0.53 vs Trudel 0.43 while Trudel answers the phase question) and 2:43:34 (Anne 0.56 on 'So I got her set up') stay Unidentified.",
        "Unidentified also: every sub-1.5 s line in the mixed clusters C, D, E, F, G, H; lines whose best voice disagrees with the cluster; A and I after 0:27:55; G before 0:28:45 and after 1:14:22; D after 2:18:30.",
    ],
}
out = R / "transcription/examples/2026-12-01/speakers.json"
out.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")
print({x["name"]: len(x["start_ms"]) for x in spec["reassign"]}, "dup starts skipped:", len(dup))
