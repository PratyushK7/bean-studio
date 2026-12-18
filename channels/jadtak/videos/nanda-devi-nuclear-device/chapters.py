"""Prints the YouTube chapter list for the description, timed from the edit's current timeline, so it stays right after the
voice is re-recorded. Chapters are anchored on the start of a spoken line (matched by its opening words, not its number).
Run after make_timeline.py: python chapters.py"""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
CHAPTERS = [  # (opening words of the line, chapter title in Hindi)
    ("Barf ke toofan ke beech", "1965: तूफ़ान और एक हुक्म"),
    ("October 1964 mein", "CIA का प्लान: हिमालय पर एंटीना"),
    ("September 1965 mein", "नंदा देवी की चढ़ाई, गरम कैप्सूल"),
    ("Phir aaya 16 October", "16 अक्टूबर का तूफ़ान"),
    ("May 1966 mein", "मई 1966: मशीन ग़ायब"),
    ("Phir ek ishaara mila", "नंदा कोट की दूसरी मशीन"),
    ("12 April 1978 ko", "1978: राज़ खुला"),
    ("7 February 2021", "रैणी, 2021"),
    ("Toh woh machine aaj kahan hai", "मशीन आज कहाँ है?"),
]
lines = json.loads((P / "script.json").read_text(encoding="utf-8"))["lines"]
tl = json.loads((P.parents[1] / "remotion/public" / P.name / "timeline.json").read_text(encoding="utf-8"))
start = {}
for s in tl["shots"]:   # a shot can cover several lines (merged stills): every line inside it starts at the shot's start or later
    start.setdefault(int(s["i"]), s["from"] / tl["fps"])
held = json.loads((P / "voice/narration-held-lines.json").read_text(encoding="utf-8"))
out = []
for words, title in CHAPTERS:
    n = next(k for k, l in enumerate(lines, 1) if l["text"].startswith(words))
    t = 0 if not out else start.get(n, held[n - 1]["start"])
    out.append(f"{int(t // 60)}:{int(t % 60):02d} {title}")
print("\n".join(out))
