"""Builds script.json (v3, jadtak-documentary) from script-v3-source.txt. Reuses the v2 picture plan (build_v2.py: the older
frames and the frames-v2 prompts) and adds the new v3 frames below, saved as art/frames-v3/<key>.png once made.
Run: python build_v3.py"""
import json, re
from pathlib import Path
import build_v2 as v2

P = Path(__file__).resolve().parent
STYLE, NKB, OLD, NEW = v2.STYLE, v2.NKB, v2.OLD, v2.NEW

NEW3 = {  # key: (what is on screen, prompt body after the style line)
    "m01": ("A small boy slipping down from a village rooftop at night, a loosened rope left behind",
            "a small Indian boy of about ten climbing down a wooden ladder from the flat mud roof of a village house at night, a loosened rope left coiled on the roof edge, moonlight over a sleeping north Indian village around 1910, seen from a distance, wide shot, tense and quiet"),
    "m02": ("A thin teenage ascetic with a gourd water pot on a dusty Gujarat road at dawn",
            "a thin teenage Indian ascetic in a loincloth carrying a dried gourd water pot, walking alone along a dusty road through dry Gujarat countryside at dawn in the early twentieth century, seen from behind, long shadows, wide shot"),
    "m06": ("A tired young man arriving back at a village barber shop at evening",
            "a tired young north Indian man in dusty travel-worn clothes arriving at the open front of a small village barber shop at evening, his father rising to meet him, a straight razor set down on the shelf, warm low light, medium shot, relief"),
    "m09": ("An old stone fire pit and a small rock cave on a forested hillside by a stream",
            "an old stone fire pit for havan rituals and a small dark rock cave opening on a thickly forested Kumaon hillside beside a mountain stream, no buildings, morning mist between the pines, wide shot, silent and ancient"),
    "m11": ("A young bearded American sitting alone at the edge of Nainital lake, head bowed",
            "a young American man with long hair and a beard sitting alone on the stone edge of Nainital lake in the early 1970s, head bowed and hands clasped, still water and wooded hills behind, overcast light, wide shot, lonely"),
    "m12": ("The saint on his cot leaning down to a young bearded American who is weeping",
            NKB + ", seated on a wooden cot on a hill temple veranda in the morning, leaning down close to a young bearded American man who kneels before him weeping openly, an apple on the wooden floor, warm light, medium shot, tender"),
    "m14": ("A professor in glasses standing alone at night at the edge of fields below a hill ashram",
            "an Indian professor in his fifties with glasses and a white kurta standing alone at night at the edge of terraced fields below a hill ashram, a single lantern glowing at a small tea stall far behind him, dark blue night, wide shot, dazed and still"),
    "m15": ("Two small figures walking along a misty ridge top above an ashram at dusk",
            "two small distant figures walking together along a misty forested ridge top above a hill ashram in the Kumaon hills at dusk, one wrapped in a woollen blanket, seen from far below, wide shot, mysterious"),
    "m17": ("A small 1970s hospital emergency room with green-tiled walls, an empty bed",
            "a small 1970s Indian hospital emergency room with green-tiled walls, an empty iron hospital bed under a single bare bulb, a steel tray with syringes on a side table, night, wide shot, hushed and cold"),
    "m18": ("An old taxi at night outside a small temple gate, two men at its open door",
            "an old black and yellow Ambassador taxi parked at night outside the gate of a small temple in Vrindavan in 1973, headlights on, two men standing at its open rear door, seen from a distance, sombre"),
    "m19": ("A sandalwood pyre burning at night in a temple courtyard, mourners in silhouette",
            "a funeral pyre of sandalwood logs burning at night in a temple courtyard in Vrindavan, mourners standing as dark silhouettes, sparks rising into the dark, wide shot, sombre and respectful, no body visible"),
    "m21": ("A young American traveller in 1974 reading a thick paperback in a cheap Indian hotel room",
            "a nineteen-year-old American with long hair in 1974 sitting on a bed in a cheap Indian hotel room reading a thick paperback book with a plain blank cover, a backpack on the floor, afternoon light through wooden shutters, medium shot"),
    "m23": ("An old diary open on a table, both pages filled with one handwritten word repeated",
            "close-up of an old diary open on a plain wooden table, both pages filled edge to edge with lines of the same short handwritten word repeated over and over in blue ballpoint ink, the handwriting soft and unreadable, warm window light, shallow depth of field"),
}


def frame_of(key):
    if key in OLD: return OLD[key][0], OLD[key][1], None
    if key in NEW: return f"frames-v2/{key}", NEW[key][0], STYLE + NEW[key][1]
    if key in NEW3: return f"frames-v3/{key}", NEW3[key][0], STYLE + NEW3[key][1]
    raise SystemExit(f"unknown frame key {key}")


def main():
    lines, chapter = [], None
    for raw in (P / "script-v3-source.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"): continue
        if raw.startswith("@CH|"): chapter = raw[4:].strip(); continue
        f = [x.strip() for x in raw.split("||")] + [""] * 6
        text, kind, asset, facts, beat, extra = f[:6]
        l = {"text": text, "kind": kind}
        if chapter: l["chapter"] = chapter; chapter = None
        if kind == "still":
            l["frame"], l["visual"], prompt = frame_of(asset)
            if prompt: l["prompt"] = prompt
        else:
            card = json.loads(asset); l["card"] = card
            pr = card.get("props", {})
            words = pr.get("text") or pr.get("title") or pr.get("big") or pr.get("word") or " · ".join(pr.get("items", [])) or "map"
            l["visual"] = f"{card['type']} card: {words}"
        if facts: l["facts"] = [x.strip() for x in facts.split(",") if x.strip()]
        if beat: l["beat"] = beat
        for kv in extra.split():
            k, v = kv.split("="); l.setdefault(k, []).append(v)
        # one spoken sentence per line: a still line with several sentences becomes several lines on the same picture
        parts = re.split(r"(?<=[।?])\s+(?=\S)", text) if kind == "still" and '"' not in text else [text]
        for i, part in enumerate(parts):
            x = dict(l, text=part)
            if i: x.pop("chapter", None); x.pop("opens", None)
            if i < len(parts) - 1: x.pop("closes", None)
            lines.append(x)
    doc = {"title": "क्या नीम करोली बाबा सच में हनुमान जी थे?", "alt_titles": ["नीम करोली बाबा: हनुमान जी का अंश?", "जिसने ख़ुद को कभी हनुमान नहीं कहा"],
           "channel": "jadtak", "language": "hi", "band": "standard", "target_minutes": 20,
           "question": "क्या नीम करोली बाबा सच में हनुमान जी थे?",
           "answer": "जितना लिखा मिलता है, उसमें बाबा ने ख़ुद को कभी हनुमान नहीं कहा; वे लोगों को हनुमान जी की तरफ़ भेजते रहे, और उनकी डायरी में हर दिन बस राम का नाम था। यह मान्यता भक्तों के अनुभवों और उनकी अपनी भक्ति से बनी; किसी के दिव्य होने का फ़ैसला इतिहास नहीं, आस्था करती है।",
           "gain": "बाबा ने ख़ुद को कभी हनुमान नहीं कहा; उन्होंने वही किया जो हनुमान करते हैं, लोगों को राम और हनुमान की तरफ़ भेजा, और यही बात उन्हें इतने लोगों के लिए हनुमान बना गई।",
           "ledger": "neem-karoli-baba-hanuman-ansh-ledger.md", "references": ["RZ", "SM", "AG"],
           "status": "v3 draft (jadtak-documentary), 19 Nov 2026: targeted rewrite after the owner's section review; v2 is in v2/, v1 in v1/",
           "sources": ["Langmuur, Becoming the Breath of Ram, PhD thesis, University of Kent, 2010", "Ram Dass, Be Here Now, 1971 (via the thesis)",
                       "Ram Dass comp., Miracle of Love, 1979/1995 (via the thesis and Patrika)", "Ram Dass, Paths to God, 2004 (via the thesis)",
                       "Dada Mukerjee, By His Grace, 1990 (via maharajji.love); The Near and the Dear, 1996 (via the thesis)",
                       "R. P. Pande, The Divine Reality, 2005 (via the thesis)", "Jaya Prasada, Sri Siddhi Ma, Penguin 2022 (excerpt)",
                       "The Brilliants, interview 2005 (via the thesis)", "Daniel Kottke, interview, Boing Boing, 2012",
                       "NPR / Business Insider / Reuters, Facebook town hall, 27 Sep 2015", "ThePrint, 7 Oct 2026",
                       "Reference documentaries: RAAAZ, Shyam Meera Singh, Anant Gatha"],
           "lines": lines}
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    new = sorted({l["frame"] for l in lines if l.get("frame", "").startswith("frames-v3/")})
    (P / "art/frames-v3-prompts.json").write_text(json.dumps({k.split("/")[1]: STYLE + NEW3[k.split("/")[1]][1] for k in new}, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(l["text"].split()) for l in lines)
    print(len(lines), "lines;", words, "words;", len(new), "new pictures to make:", ", ".join(k.split("/")[1] for k in new))


if __name__ == "__main__":
    main()
