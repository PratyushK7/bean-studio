"""Prints the YouTube chapter list for the description, timed from the edit's current timeline, so it stays right after the
voice is re-recorded. Chapters are anchored on the start of a spoken line (matched by its opening words, not its number).
Run after make_timeline.py: python chapters.py"""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
CHAPTERS = [  # (opening words of the line, chapter title in Hindi); insaan v7 (26 Dec 2026): the seven steps
    ("Yeh kadam saintees lakh", "37 लाख साल पुराने क़दम"),
    ("Sabse pehle wahi baat", "पहला क़दम: क्या इंसान बंदर से बना?"),
    ("Toh sabse pehle badla kya", "दूसरा क़दम: पैर, दिमाग़ नहीं"),
    ("Itna khatra uthaakar", "तीसरा क़दम: ख़ाली हाथ"),
    ("Toh kya zyada khaane se hi", "चौथा क़दम: महँगा दिमाग़"),
    ("Toh kya hum unhi pandrah lakh", "पाँचवाँ क़दम: अफ़्रीका से भारत"),
    ("Aur jab hum unse mile", "छठा क़दम: जब हम दूसरे इंसानों से मिले"),
    ("Toh baaki sab gaye kahan", "सातवाँ क़दम: संगम"),
    ("Toh insaan bana kaise", "जो आज भी आपके अंदर है"),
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
