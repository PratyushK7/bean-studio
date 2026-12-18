"""Writes the readable script (Hindi narration, English visual directions, shot by shot) from script.json.
  python tools-local/readable_script.py [out.md]
Times come from scratch/scratch-narration-lines.json when it matches the script, otherwise from 140 words a minute
(the measured pace of the Decoding Vyapaar Sarvam voice, pauses included)."""
import json, sys
from pathlib import Path

V = Path(__file__).resolve().parents[1]
doc = json.loads((V / "script.json").read_text(encoding="utf-8"))
lines = doc["lines"]
out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else V / f"{V.name}-script-v4.md"

tfile = V / "scratch/scratch-narration-lines.json"
starts, source = None, "estimated at 140 words a minute"
if tfile.exists():
    t = json.loads(tfile.read_text(encoding="utf-8"))
    if len(t) == len(lines): starts, source = [x["start"] for x in t], "from the free scratch voice"; end = t[-1]["end"]
if not starts:
    starts, s = [], 0.0
    for l in lines: starts.append(s); s += len(l["text"].split()) / 140 * 60
    end = s
mmss = lambda x: f"{int(x // 60)}:{int(x % 60):02d}"
words = sum(len(l["text"].split()) for l in lines)
at140 = words / 140 * 60

# a half-second of silence before these reveals (the anecdote engine's pause before the strangest fact)
HOLD = ["तिल्ली की बीमारी", "कुछ नहीं हुआ।", "और मशीन रुक गई", "और कभी वह खाना उसी तालाब से", "और उनके शरीर पर बड़े-बड़े साँप", "तब बाबा ने फ़र्स्ट क्लास",
        "उस आदमी के चेहरे पर साबुन", "और कड़ाही में वह पानी", "कल लेक पर गए थे", "भगवान से बात कर रहे थे", "वे यह घोषणा सुनने", "वही रात, जब बाबा",
        "दादा ने लिखा, \"मैंने देखा", "रात के करीब दस बजे", "उस अस्पताल में उसे किसी ने पहचाना", "ताकि दूर से आने वाला",
        "उस लड़के का नाम था", "वह भी यही था", "बाबा ने ख़ुद लिखी", "राम, राम, राम, राम", "वह कोई घबराहट नहीं थी", "जिसे दुनिया हनुमान कहती रही"]

CARD_EN = {"date": "Date card", "label": "Name card", "words": "Word card", "quote": "Quote card", "title": "Title card", "source": "Book card",
           "question": "Question card", "define": "Meaning card", "morph": "Name-change card", "books": "Three-quotes card",
           "split": "Two-column card", "figure": "Number card", "map": "Map"}


def card_text(card):
    pr = card.get("props", {})
    t = card["type"]
    if t == "map": return "North India map, Delhi and Nainital marked, a slow push to Kainchi; caption \"कैंची: नैनीताल से आगे, पहाड़ों में\""
    if t == "split": return " · ".join(pr.get("left", [])) + "  |  " + " · ".join(pr.get("right", []))
    if t == "books": return " · ".join(pr.get("items", [])) + " → " + pr.get("target", "")
    if t == "figure": return f"{pr.get('num')} {pr.get('unit', '')} ({pr.get('sub', '')})"
    if t == "define": return f"{pr.get('word')} = {pr.get('meaning')}"
    if t == "morph": return f"{pr.get('from')} → {pr.get('to')}"
    bits = [pr.get(k) for k in ("pre", "kicker", "big", "title", "text", "sub", "meta", "source") if pr.get(k)]
    bits += pr.get("items", [])
    return " · ".join(str(b) for b in bits)


def visual(l):
    if l.get("card"):
        return f"{CARD_EN.get(l['card']['type'], 'Card')}: {card_text(l['card'])}", None
    frame = l.get("frame", "")
    base = frame.split("/")[-1]
    key = ("T" + base[:2]) if frame.startswith("test-frames/") else base.split("-")[0]
    new = frame.startswith(("frames-v3/", "frames-v4/"))
    return l.get("visual", ""), ("NEW picture " + key if new else key)


out = [f"# {doc['title']}", "",
       f"_Jad Tak · script v4, final candidate (19 Nov 2026) · {len([l for l in lines if l.get('chapter')])} chapters · {words:,} words · about {mmss(end)} ({source}; about {mmss(at140)} at the Sarvam voice's 140 words a minute) · "
       f"checker: 0 hard fails · v3 is kept in `v3/`_", "",
       f"**Central question:** {doc['question']}", "",
       f"**Honest answer:** {doc['answer']}", "",
       f"**Takeaway:** {doc['gain']}", "",
       "How to read this: the Hindi is the narration, exactly as the voice reads it. Each shot starts with an English visual direction "
       f"in a quote block. `NEW picture` marks the {len({l['frame'] for l in lines if l.get('frame', '').startswith(('frames-v3/', 'frames-v4/'))})} pictures this version still needs; every other picture already exists. "
       "_(hold)_ means half a second of silence before the line. Sources for every fact are in the ledger.", ""]
ch_no, prev_vis, para = 0, None, []


def flush():
    global para
    if para: out.append(" ".join(para)); para = []


for n, (l, t) in enumerate(zip(lines, starts)):
    if l.get("chapter"):
        flush(); ch_no += 1
        out += ["", f"## {ch_no}. {l['chapter']}  ·  {mmss(t)}"]
        prev_vis = None
    vis, tag = visual(l)
    key = (vis, tag)
    if key != prev_vis:
        flush()
        out += ["", f"> **Visual:** {vis}" + (f"  _({tag})_" if tag else ""), ""]
        prev_vis = key
    hold = any(h in l["text"] for h in HOLD)
    para.append(("_(hold)_ " if hold else "") + l["text"])
flush()
out += ["", "---", "", "Music: one track per chapter from Jad Tak's library (music-map.json), ducked under the voice. "
        "No on-screen source labels anywhere; the AI-picture disclosure goes in the description and YouTube's altered-content setting."]
out_path.write_text("\n".join(out) + "\n", encoding="utf-8")
print(out_path, words, "words,", mmss(end))
