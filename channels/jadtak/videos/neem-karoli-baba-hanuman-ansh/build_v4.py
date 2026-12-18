"""Builds script.json (v4, jadtak-documentary) from script-v4-source.txt. Reuses the v2 and v3 picture plans (build_v2.py,
build_v3.py) and adds the new v4 frames below, saved as art/frames-v4/<key>.png once made.
Run: python build_v4.py"""
import json, re
from pathlib import Path
import build_v2 as v2
import build_v3 as v3

P = Path(__file__).resolve().parent
STYLE, NKB, OLD, NEW, NEW3 = v2.STYLE, v2.NKB, v2.OLD, v2.NEW, v3.NEW3

NEW4 = {  # key: (what is on screen, prompt body after the style line)
    "m24": ("Close on the saint's hand resting on his blanket, fingertips moving against the thumb",
            NKB + ", seated on a wooden cot, extreme close-up of his right hand resting on the checked woollen blanket over his knee, the fingertips pressed one after another against the thumb as if counting, slight motion blur on the fingers, warm side light, shallow depth of field, intimate and still"),
    "m25": ("A closed wooden door of a small ashram room at dusk, lamp light under the door",
            "a closed old wooden door of a small whitewashed room in a hill ashram in the Kumaon hills at dusk, a thin line of warm lamp light showing under the door, a pair of worn rubber sandals left outside on the stone step, quiet veranda, medium shot, private and still"),
}


def frame_of(key):
    if key in OLD: return OLD[key][0], OLD[key][1], None
    if key in NEW: return f"frames-v2/{key}", NEW[key][0], STYLE + NEW[key][1]
    if key in NEW3: return f"frames-v3/{key}", NEW3[key][0], STYLE + NEW3[key][1]
    if key in NEW4: return f"frames-v4/{key}", NEW4[key][0], STYLE + NEW4[key][1]
    raise SystemExit(f"unknown frame key {key}")


def main():
    lines, chapter = [], None
    for raw in (P / "script-v4-source.txt").read_text(encoding="utf-8").splitlines():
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
           "answer": "जितना लिखा मिलता है, उसमें बाबा ने ख़ुद को कभी हनुमान नहीं कहा; वे लोगों को हनुमान जी की तरफ़ भेजते रहे, और उनकी अपनी डायरी में हर दिन बस राम का नाम था। यह मान्यता भक्तों के अनुभवों से बनी; किसी के दिव्य होने का फ़ैसला इतिहास नहीं, आस्था करती है।",
           "gain": "बाबा ने ख़ुद को कभी हनुमान नहीं कहा; उन्होंने वही किया जो हनुमान करते हैं, लोगों को राम और हनुमान की तरफ़ भेजा, और यही बात उन्हें इतने लोगों के लिए हनुमान बना गई।",
           "ledger": "neem-karoli-baba-hanuman-ansh-ledger.md", "references": ["RZ", "SM", "AG"],
           "status": "v4 final candidate (jadtak-documentary), 19 Nov 2026: refinement of v3 (in v3/); v2 in v2/, v1 in v1/",
           "sources": ["Langmuur, Becoming the Breath of Ram, PhD thesis, University of Kent, 2010", "Ram Dass, Be Here Now, 1971 (via the thesis)",
                       "Ram Dass comp., Miracle of Love, 1979/1995 (via the thesis and Patrika)", "Ram Dass, Paths to God, 2004 (via the thesis)",
                       "Ram Dass, Being Free Together (Breitenbush retreat tape), 1994 (via the thesis); Bhagavan Das, It's Here Now (Are You?), 1997 (via the thesis)",
                       "Dada Mukerjee, By His Grace, 1990 (via maharajji.love); The Near and the Dear, 1996 (via the thesis)",
                       "R. P. Pande, The Divine Reality, 2005 (via the thesis)", "Jaya Prasada, Sri Siddhi Ma, Penguin 2022 (excerpt)",
                       "The Brilliants, interview 2005 (via the thesis)", "Daniel Kottke, interview, Boing Boing, 2012",
                       "NPR / Business Insider / Reuters, Facebook town hall, 27 Sep 2015", "ThePrint, 7 Oct 2026",
                       "Reference documentaries: RAAAZ, Shyam Meera Singh, Anant Gatha"],
           "lines": lines}
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    new = sorted({l["frame"] for l in lines if l.get("frame", "").startswith(("frames-v3/", "frames-v4/"))})
    prompts = {k.split("/")[1]: STYLE + {**NEW3, **NEW4}[k.split("/")[1]][1] for k in new}
    (P / "art/frames-v4-prompts.json").write_text(json.dumps(prompts, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(l["text"].split()) for l in lines)
    print(len(lines), "lines;", words, "words;", len(new), "new pictures to make:", ", ".join(k.split("/")[1] for k in new))


if __name__ == "__main__":
    main()
