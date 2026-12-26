"""Builds public/<slug>/timeline.json for the Remotion edit from the approved script.json, the scratch-narration timings and the
frame map. Every on-screen word comes from the script (its narration or its visual note); nothing new is stated.
Also copies the frames and audio into public/ and makes the grain and paper textures once.
A script line can carry its own production fields (written by the jadtak-documentary skill):
  "frame": "frames/L005-hands"          a picture under the video's art/ folder (no extension), for kind "still" or "archive"
  "frame2": "frames/L005-hands-close"   optional second picture: the line's shot splits in half and cuts to it (long lines)
  "credit": "फ़ोटो: ..."                  for kind "archive": the on-screen credit shown instead of the illustration tag
  "card": {"type": "date", "props": {}}  a card from src/Cards.tsx, or {"type": "map", "props": {...}} for src/MapCard.tsx
  "chapter": "..."                       on a chapter's first line: the chapter's name (YouTube chapters; not shown in the Cinema look)
  "label": "Taung, Dakshin Africa · 1924"  on a still: the place (and year) shown bottom left as the line starts
  "pop": {"word": "चालीस", "text": "40,000", "sub": "saal"}   on a still: a key number shown as its spoken word is said
The hand-set tables below (FRAME, CARDS, MAPS, CHAPTER_HI) are only for the first video, which predates those fields.
Run: python make_timeline.py neem-karoli-baba-hanuman-ansh"""
import json, re, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

R = Path(__file__).resolve().parent
slug = sys.argv[1] if len(sys.argv) > 1 else "neem-karoli-baba-hanuman-ansh"
V = R.parent / "videos" / slug
PUB = R / "public" / slug
FPS = 30

FRAME = {1: "L001-cinema-dusk", 5: "L005-hands-prayer-shrine", 7: "L007-library-desk", 61: "L007-library-desk",
         15: "L015-kumaon-hills-dawn", 17: "L017-thesis-pages", 18: "L017-thesis-pages", 25: "L025-hill-road-temple",
         28: "L028-ashram-gate", 29: "L029-hillside-stream-temple", 37: "L037-hanuman-image-shrine", 142: "L037-hanuman-image-shrine",
         38: "L038-hanuman-niche-lamps", 41: "L041-three-books", 47: "L047-notebook-unreadable", 51: "L051-balance-scale",
         54: "L054-pen-on-diary", 57: "L057-library-shelf", 58: "L058-path-dusk-lamp", 67: "L067-man-thoughtful-face",
         70: "L070-community-feeding", 71: "L071-kitchen-pots", 73: "L073-temple-steps-sandals", 84: "L084-glasses-on-book",
         89: "L089-banyan-roots", 108: "L089-banyan-roots", 90: "L090-train-dusk", 102: "L102-terrace-readers",
         105: "L105-footbridge-mist", 115: "L115-hands-copper-water", 118: "L118-stone-carving", 121: "L121-lamps-corridor",
         124: "L124-courtyard-dawn", 134: "L134-road-traffic", 138: "L138-cinema-dark", 150: "L150-lamp-hills-dawn",
         139: "T04-hillside-temple-dawn", 151: "T04-hillside-temple-dawn", 148: "T05-oil-lamp-hall"}

# chapter bumpers: Hindi names of the outline's chapters (labels only)
CHAPTER_HI = {1: "अगस्त 2026", 16: "रिकॉर्ड में दर्ज आदमी", 38: "भक्तों को याद शब्द", 59: "कैंची का सुनहरा बंदर",
              90: "मान्यता का सफ़र", 109: "अवतार, अंश, कृपा", 125: "आधुनिक विरासत: फ़िल्म", 139: "इतिहास क्या कहता है, आस्था क्या"}

STEPS = ["एक आदमी का दर्ज जीवन", "उसके नाम से याद किए गए शब्द", "एक भक्त की याद", "बात पश्चिम तक कैसे पहुँची", "तीन शब्दों के अर्थ"]
BOOKS = ["प्रेमावतार", "मिरेकल ऑफ़ लव", "श्री सिद्धि माँ"]
ADVICE = ["सांसारिकता न आए", "कुछ भी अनुचित न दिखे", "जो पढ़ा-सुना गया है, उसी के अनुरूप", "लोकप्रियता के लिए कुछ न जोड़ा जाए"]
T = "अनुवाद"

# card specs, line number -> (type, props); "Q" in a quote text means: take the quoted words from the narration
CARDS = {
    2: ("title", {"kicker": "फ़िल्म", "title": "हनुमान अंश", "sub": "7 अगस्त 2026"}),
    3: ("title", {"kicker": "", "title": "नीम करोली बाबा", "sub": "1973"}),
    4: ("title", {"kicker": "फ़िल्म", "title": "हनुमान अंश", "highlight": "अंश"}),
    6: ("question", {"text": "क्या नीम करोली बाबा सच में हनुमान जी थे?"}),
    8: ("columns", {"items": ["", "", ""]}),
    9: ("columns", {"items": ["रिकॉर्ड", "", ""], "fresh": 0}),
    10: ("columns", {"items": ["रिकॉर्ड", "याद", ""], "fresh": 1}),
    11: ("columns", {"items": ["रिकॉर्ड", "याद", "आस्था"], "fresh": 2}),
    12: ("columns", {"items": ["रिकॉर्ड", "याद", "आस्था"], "lit": 2}),
    13: ("steps", {"items": STEPS, "show": 3}),
    14: ("steps", {"items": STEPS, "show": 5, "words": ["अवतार", "अंश", "कृपा"]}),
    16: ("date", {"pre": "करीब", "big": "1900"}),
    20: ("label", {"kicker": "जगह", "text": "आगरा के पास", "sub": "शोध-ग्रंथ के मुताबिक़"}),
    21: ("words", {"items": ["लक्ष्मी नारायण शर्मा", "लक्ष्मण नारायण"], "vertical": True}),
    22: ("source", {"title": "श्री सिद्धि माँ", "meta": "पेंगुइन पर छपा अंश, 2022"}),
    23: ("words", {"items": ["लक्ष्मण दास", "नीब करोरी बाबा"], "vertical": True}),
    24: ("morph", {"from": "नीब करोरी", "to": "नीम करोली"}),
    30: ("date", {"big": "जून 1964", "sub": "पहला मंदिर", "note": "वेबसाइट का दावा"}),
    31: ("date", {"big": "15 जून", "sub": "प्रतिष्ठा दिवस"}),
    32: ("date", {"big": "11 सितंबर 1973", "sub": "वृंदावन"}),
    33: ("date", {"big": "11 सितंबर 1973", "sub": "वृंदावन"}),
    34: ("label", {"kicker": "दादा", "text": "सुधीर मुखर्जी"}),
    35: ("label", {"kicker": "", "text": "इलाहाबाद विश्वविद्यालय", "sub": "अर्थशास्त्र"}),
    36: ("words", {"items": ["जन्म का साल", "गाँव", "नाम"], "blur": True}),
    39: ("source", {"title": "गिरिजा ब्रिलियंट", "meta": "2005 का इंटरव्यू, शोध-ग्रंथ के हवाले से"}),
    40: ("label", {"text": "बाबा के नाम से याद किए गए शब्द"}),
    42: ("source", {"title": "प्रेमावतार", "meta": "2006"}),
    43: ("quote", {"text": "Q", "label": T, "source": "प्रेमावतार, 2006 (शोध-ग्रंथ में उद्धृत)"}),
    44: ("source", {"title": "मिरेकल ऑफ़ लव", "meta": "1995 संस्करण"}),
    45: ("quote", {"text": "Q2", "label": "प्रकाशक का छपा अंश", "source": "श्री सिद्धि माँ, 2022"}),
    46: ("books", {"items": BOOKS, "target": "हनुमान जी"}),
    48: ("source", {"title": "द नियर एंड द डियर", "meta": "1996, शोध-ग्रंथ में उद्धृत"}),
    49: ("quote", {"text": "Q", "label": T, "source": "द नियर एंड द डियर, 1996"}),
    50: ("source", {"title": "रवि प्रकाश पांडे", "meta": "2005, शोध-ग्रंथ के हवाले से"}),
    52: ("date", {"big": "9 नवंबर 1971", "sub": "डायरी की प्रविष्टि", "note": "शोध-ग्रंथ में उद्धृत; डायरी हमने नहीं देखी"}),
    53: ("quote", {"text": "QALL", "label": T, "source": "गिरिजा ब्रिलियंट की डायरी, शोध-ग्रंथ में उद्धृत"}),
    55: ("stamp", {"kicker": "ख़ुद के शब्दों में", "text": "कोई नहीं मिला"}),
    56: ("blanks", {"items": ["मैं हनुमान हूँ", "मैं हनुमान नहीं हूँ"], "note": "नहीं मिला"}),
    59: ("label", {"kicker": "स्रोत", "text": "दादा मुखर्जी की याद"}),
    60: ("source", {"title": "बाय हिज़ ग्रेस", "meta": "1990"}),
    62: ("label", {"kicker": "शोध-ग्रंथ का आकलन", "text": "संतुलित स्वर"}),
    63: ("quote", {"text": "Q", "label": T, "source": "वेबसाइट का पाठ"}),
    64: ("flow", {"items": ["भक्तों ने पहले कहा", "दादा ने सुना"]}),
    65: ("date", {"big": "साठ के दशक की शुरुआत", "sub": "दादा की याद"}),
    66: ("quote", {"text": "Q", "label": T}),
    68: ("date", {"big": "1968"}),
    69: ("date", {"big": "1968", "sub": "कैंची"}),
    72: ("quote", {"text": "Q", "label": T}),
    74: ("quote", {"text": "Q", "label": T}),
    75: ("label", {"text": "सुनहरे बाल, पूरे शरीर पर"}),
    76: ("quote", {"text": "Q", "label": T}),
    77: ("label", {"kicker": "उसी रात", "text": "दादा की याद"}),
    78: ("quote", {"text": "अच्छा, ठीक है।"}),
    79: ("label", {"kicker": "अगला दिन", "text": "दूसरों के बताए अनुसार"}),
    80: ("quote", {"text": "Q", "label": T}),
    81: ("date", {"big": "तीसरा दिन"}),
    82: ("layers", {"items": ["जो दादा ने उस दिन महसूस किया", "जो उन्होंने बाईस साल बाद लिखा", "जो हम आज पढ़ रहे हैं"], "show": 2}),
    83: ("layers", {"items": ["जो दादा ने उस दिन महसूस किया", "जो उन्होंने बाईस साल बाद लिखा", "जो हम आज पढ़ रहे हैं"], "show": 3}),
    85: ("label", {"text": "एक व्यक्ति का अनुभव"}),
    86: ("label", {"kicker": "दादा की याद", "text": "1968 से पहले"}),
    87: ("stamp", {"text": "याद, रिकॉर्ड नहीं"}),
    88: ("words", {"items": ["किसने?", "कब?", "कहाँ?"]}),
    91: ("label", {"text": "लॉरी", "sub": "शायद 1964"}),
    92: ("label", {"text": "लॉरी", "sub": "शायद 1964", "faded": True}),
    93: ("date", {"big": "1967"}),
    94: ("source", {"title": "बी हियर नाउ", "meta": "1971"}),
    95: ("source", {"title": "राम दास की पंक्तियाँ", "meta": "शोध-ग्रंथ में उद्धृत"}),
    96: ("quote", {"text": "Q", "label": T, "source": "इनसाइड आउट, 1976"}),
    97: ("quote", {"text": "Q", "label": T, "source": "इनसाइड आउट, 1976"}),
    98: ("quote", {"text": "Q", "label": T, "source": "1987 की किताब"}),
    99: ("flow", {"items": ["मान्यता बताई", "अपनी बात"], "vertical": True}),
    100: ("label", {"kicker": "पश्चिमी भक्त", "text": "अलग-अलग बातें"}),
    101: ("label", {"kicker": "शोध-ग्रंथ के हवाले से", "text": "पश्चिमी भक्त"}),
    103: ("source", {"title": "2005 का इंटरव्यू", "meta": "शोध-ग्रंथ में उद्धृत"}),
    104: ("words", {"items": ["हनुमान", "गुरु", "और भी कुछ"]}),
    106: ("label", {"text": "दादा की याद और पश्चिमी विवरण", "sub": "दोनों साठ के दशक के"}),
    107: ("stamp", {"text": "सटीक तारीख़ तय नहीं"}),
    109: ("words", {"items": ["अवतार", "अंश", "कृपा"]}),
    110: ("define", {"word": "अवतार", "meaning": "उतरना"}),
    111: ("source", {"title": "डेविड किंसली", "meta": "Encyclopedia of Religion"}),
    112: ("define", {"word": "अंश", "meaning": "हिस्सा"}),
    113: ("define", {"word": "कृपा", "meaning": "अनुग्रह"}),
    114: ("words", {"items": ["सादगी", "सेवा", "आत्म-विलोपन"]}),
    116: ("list", {"items": "QLIST"}),
    117: ("list", {"items": "QLIST116", "lit": -1}),
    119: ("source", {"title": "फ़िलिप लुटगेनडॉर्फ़", "meta": "2007"}),
    120: ("label", {"text": "मुरारी गुप्त"}),
    123: ("quote", {"text": "Q", "label": T, "source": "केंट का शोध-ग्रंथ"}),
    125: ("date", {"big": "2026"}),
    126: ("date", {"big": "7 अगस्त 2026", "sub": "विशाल चतुर्वेदी"}),
    127: ("date", {"big": "27 नवंबर", "sub": "सोनी लिव", "note": "रिपोर्ट"}),
    128: ("source", {"title": "द प्रिंट", "meta": "7 अक्टूबर 2026"}),
    129: ("figure", {"num": 24.34, "unit": "लाख", "sub": "पहले छह महीने, 2026"}),
    130: ("flow", {"items": ["24.34 लाख", "फ़िल्म: अगस्त"]}),
    131: ("label", {"text": "एक वजह, कई वजहों में"}),
    132: ("label", {"text": "एक वजह, अकेली नहीं"}),
    133: ("label", {"text": "भीड़ की क़ीमत", "sub": "रिपोर्ट के अनुसार"}),
    135: ("source", {"title": "प्रेमानंद महाराज का सत्संग", "meta": "5 अप्रैल 2026"}),
    136: ("list", {"items": ADVICE[:3], "note": "कैप्शन-आधारित सार"}),
    137: ("list", {"items": ADVICE, "lit": 3, "note": "कैप्शन-आधारित सार, ऑडियो हमने नहीं सुना"}),
    140: ("label", {"text": "इतिहास क्या कहता है"}),
    141: ("words", {"items": ["नाम", "गाँव", "जन्म का साल"], "blur": True}),
    143: ("books", {"items": BOOKS, "target": "हनुमान जी"}),
    144: ("label", {"text": "दादा की याद"}),
    145: ("label", {"text": "क्या नहीं मिला"}),
    146: ("list", {"items": ["किसने शुरू की?", "कब शुरू हुई?", "बाबा ने माना या नहीं?"], "open": True}),
    147: ("title", {"kicker": "आस्था का प्रश्न", "title": "क्या थे?"}),
    149: ("split", {"left": ["इतिहास", "फ़ैसला नहीं कर सकता"], "right": ["आस्था", "हर भक्त का अपना उत्तर"]}),
}
MAPS = {19: "agra", 26: "nainital", 27: "temples"}
QRE = re.compile(r'"([^"]+)"')


def quotes(text): return QRE.findall(text)


def main():
    doc = json.loads((V / "script.json").read_text(encoding="utf-8"))
    lines = doc["lines"]
    END = float(doc.get("end_screen", 1.5))   # seconds the last card holds after the voice: room for YouTube's end-screen elements
    global LEGACY
    LEGACY = slug == "neem-karoli-baba-hanuman-ansh" and not any(l.get("frame") or l.get("card") for l in lines)
    # the narration with the audio plan's silences opened (make_music.py holds) when it exists, else the scratch take
    # the paid voice must have passed its own listen check (make_voice.py writes it); --accept-voice overrides, for the owner
    if (V / "voice/sarvam-lines.json").exists() and "--accept-voice" not in sys.argv:
        vc = V / "voice/voice-check.json"
        c = json.loads(vc.read_text(encoding="utf-8")) if vc.exists() else None
        if not c or not c.get("checked") or c.get("failed"):
            sys.exit("the voice take has not passed its check (voice/voice-check.md): dropped or garbled words, or no check at all. "
                     "Fix and re-run make_voice.py, or pass --accept-voice if the owner has listened and accepts it.")
    held = V / "voice/narration-held-lines.json"
    times = json.loads((held if held.exists() else V / "scratch/scratch-narration-lines.json").read_text(encoding="utf-8"))
    (PUB / "frames").mkdir(parents=True, exist_ok=True)
    frames = {n: l["frame"].replace("/", "__") for n, l in enumerate(lines, 1) if l.get("frame")} or (FRAME if LEGACY else {})
    frames2 = {n: l["frame2"].replace("/", "__") for n, l in enumerate(lines, 1) if l.get("frame2") and n in frames}

    def src_of(name):
        if "__" in name: return V / "art" / (name.replace("__", "/") + ".png")
        return (V / "art/test-frames" / f"{name[1:]}.png") if name.startswith("T0") else (V / "art/frames" / f"{name}.png")
    for name in set(frames.values()) | set(frames2.values()):
        src = src_of(name)
        dst = PUB / "frames" / f"{name}.jpg"
        if not dst.exists():
            Image.open(src).convert("RGB").save(dst, quality=93)
            Image.open(src).convert("RGB").resize((480, 270)).filter(ImageFilter.GaussianBlur(10)).save(PUB / "frames" / f"{name}-blur.jpg", quality=85)
    shutil.copy(V / "voice/narration-held.mp3" if held.exists() else V / "scratch/scratch-narration.mp3", PUB / "narration.mp3")
    fonts = R / "public/fonts"; fonts.mkdir(exist_ok=True)
    for f in (R.parent / "brand/fonts").glob("*.ttf"): shutil.copy(f, fonts / f.name)
    textures()

    still_lines = sorted(frames)
    chapter_starts = [n for n, l in enumerate(lines, 1) if (n in CHAPTER_HI if LEGACY else "chapter" in l)]
    shots, missing = [], []
    for n, (l, t) in enumerate(zip(lines, times), 1):
        start = t["start"]; end = times[n]["start"] if n < len(times) else t["end"] + END
        shot = {"i": n, "from": round(start * FPS), "dur": max(1, round((end - start) * FPS)), "kind": l["kind"], "text": l["text"]}
        if n in chapter_starts:
            shot["chapter"] = {"n": chapter_starts.index(n), "title": CHAPTER_HI[n] if LEGACY else l["chapter"]}
        card = l.get("card") or {}
        if l["kind"] in ("still", "archive") and n in frames:
            # an illustration gets the illustration tag; a real photograph shows its credit instead
            shot["type"], shot["props"] = "still", {"src": frames[n], "dir": n % 4}
            if l["kind"] == "archive": shot["props"]["tag"] = l.get("credit") or "फ़ोटो"
        elif card.get("type") == "map" or (LEGACY and n in MAPS):
            shot["type"], shot["props"] = "map", dict(card.get("props") or {"kind": MAPS[n]})
        elif card or (LEGACY and n in CARDS):
            typ, props = (card["type"], dict(card.get("props", {}))) if card else (CARDS[n][0], dict(CARDS[n][1]))
            if props.get("text") == "Q": props["text"] = quotes(l["text"])[-1]
            elif props.get("text") == "Q2": props["text"] = quotes(l["text"])[-1]
            elif props.get("text") == "QALL": props["text"] = " ".join(quotes(l["text"]))
            if props.get("items") == "QLIST": props["items"] = quotes(l["text"])
            if props.get("items") == "QLIST116": props["items"] = quotes(lines[115]["text"])
            # a before/after wipe names two picture keys of this video: copy them next to the frames and point at the copies
            for side in ("before", "after"):
                if side in props:
                    name = "frames__" + props[side]; dst = PUB / "frames" / f"{name}.jpg"
                    if not dst.exists(): Image.open(src_of(name)).convert("RGB").save(dst, quality=93)
                    props[side] = name
            shot["type"], shot["props"] = typ, props
        else:
            shot["type"], shot["props"] = "statement", {"text": l["text"]}
            missing.append(n)
        # the backdrop for graphics: the nearest illustration before (or after) this line
        prev = [s for s in still_lines if s <= n] or still_lines
        shot["bg"] = frames[prev[-1]] if prev else ""
        # overlays on a picture (25 Dec 2026): "label" names the place, "pop" = {"word", "text", "sub"} shows a key number as
        # its (spoken, Devanagari) word is said; frames are absolute, so they survive the merging of shots below
        if shot["type"] == "still" and (l.get("label") or l.get("pop")):
            window = round(end * FPS) - shot["from"]; ov = []
            if l.get("label"): ov.append({"f": shot["from"] + 12, "dur": max(30, min(round(3.5 * FPS), window - 6)), "kind": "label", "text": l["label"]})
            if l.get("pop"):
                said = l.get("say", l["text"]); k = said.find(l["pop"]["word"])
                at = shot["from"] + round((max(0, k) / max(1, len(said))) * (t["end"] - start) * FPS) - 4
                ov.append({"f": at, "dur": max(30, min(round(2.6 * FPS), shot["from"] + window - at - 4)), "kind": "pop",
                           "text": l["pop"]["text"], **({"sub": l["pop"]["sub"]} if l["pop"].get("sub") else {})})
            shot["overlays"] = ov
        shots.append(shot)
        if shot["type"] == "still" and n in frames2 and shot["dur"] >= 2 * FPS:
            # a long line cuts halfway to its second picture; the half-step id keeps Remotion's keys unique
            half = shot["dur"] // 2
            second = dict(shot, i=n + 0.5, props=dict(shot["props"], src=frames2[n], dir=(n + 1) % 4))
            second["from"], second["dur"] = shot["from"] + half, shot["dur"] - half
            second.pop("chapter", None); second.pop("overlays", None)   # the label or pop is placed once, on the first half
            shot["dur"] = half
            shots.append(second)
    # consecutive lines on the same picture are one continuous shot (one camera move, no restart)
    merged = []
    for sh in shots:
        prev = merged[-1] if merged else None
        if prev and sh["type"] == "still" and prev["type"] == "still" and sh["props"]["src"] == prev["props"]["src"] and "chapter" not in sh:
            prev["dur"] = sh["from"] + sh["dur"] - prev["from"]
            if sh.get("overlays"): prev["overlays"] = prev.get("overlays", []) + sh["overlays"]
        else:
            merged.append(sh)
    shots = merged
    total = round((times[-1]["end"] + END) * FPS)
    (PUB / "timeline.json").write_text(json.dumps({"fps": FPS, "total": total, "shots": shots, "latin": doc.get("language", "").startswith("hi-Latn")}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(shots), "shots,", total, "frames,", round(total / FPS / 60, 1), "min; plain statements on lines:", missing)
    if (V / "audio-cues.json").exists():   # this file has the voice only; a render now would have no music or sfx
        print("NEXT: run make_music.py", slug, "before rendering; it adds the music, sfx and mixed narration to this timeline")


def textures():
    rng = np.random.default_rng(7)
    g = R / "public/grain.png"
    if not g.exists():
        n = rng.normal(128, 40, (512, 512)).clip(0, 255).astype("uint8")
        Image.fromarray(n, "L").save(g)
    p = R / "public/paper.jpg"
    if not p.exists():
        h, w = 1000, 1600
        base = np.zeros((h, w))
        for s, a in ((4, 0.5), (16, 0.3), (64, 0.2)):
            small = rng.normal(0, 1, (h // s + 1, w // s + 1))
            base += a * np.array(Image.fromarray(small.astype("float32")).resize((w, h), Image.BICUBIC))
        fib = rng.normal(0, 1, (h, w)); fib = (fib + np.roll(fib, 1, 1) + np.roll(fib, 1, 0)) / 3
        lum = 0.06 * base + 0.03 * fib
        yy, xx = np.mgrid[0:h, 0:w]; edge = ((xx / w - .5) ** 2 + (yy / h - .5) ** 2) ** .5
        lum -= 0.22 * np.clip(edge - 0.35, 0, 1)
        col = np.stack([238 + 120 * lum, 226 + 120 * lum, 198 + 110 * lum], -1).clip(0, 255).astype("uint8")
        Image.fromarray(col, "RGB").save(p, quality=92)


if __name__ == "__main__":
    main()
