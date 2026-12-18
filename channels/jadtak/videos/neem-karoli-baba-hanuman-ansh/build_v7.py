"""Builds script.json (v7, Hinglish) from two aligned sources:
  script-v7-hinglish-source.txt  what is shown: on-screen cards, subtitles, the script the owner reads (Hinglish, Latin script)
  script-v7-voice-source.txt     what the narrator says: the same lines in Devanagari, as Sarvam reads it most reliably
Both have the same lines in the same order; each line's TEXT becomes "text" (Hinglish) and "say" (Devanagari).
New v5 pictures (art/frames-v5/<key>.png) replace stills that did not fit their line.
Run: python build_v7.py"""
import json, re
from pathlib import Path
import build_v2 as v2
import build_v3 as v3
import build_v4 as v4

P = Path(__file__).resolve().parent
STYLE, NKB, OLD, NEW, NEW3, NEW4 = v2.STYLE, v2.NKB, v2.OLD, v2.NEW, v3.NEW3, v4.NEW4
ALPERT = "an American man in his thirties with short dark hair, Richard Alpert in the 1960s"
DADA = "an Indian professor in his fifties wearing glasses and a white kurta"

NEW5 = {  # key: (what is on screen, prompt body after the style line)
    "m26": ("An emptied 1960s professor's office, a packed cardboard box on the desk",
            "an empty 1960s university professor's office in late autumn, a cardboard box packed with papers and books on the wooden desk, a tweed jacket left over the chair, bare bookshelves, pale window light, nobody in the room, medium wide shot, quiet sense of an ending"),
    "m27": ("Alpert alone at night, looking at his reflection in a dark window",
            ALPERT + ", sitting alone on the edge of a narrow bed in a dim rented room at night, looking at his own faint reflection in a dark window pane, one small lamp, medium close shot, lonely and searching"),
    "m28": ("A 1960s computer console in the dark, one red lamp lit, the reels stopped",
            "a 1960s room-sized computer console in a dark room, rows of small indicator lamps all dark except one single red lamp lit, magnetic tape reels standing still, medium close shot, eerie stillness"),
    "m29": ("A small boy meditating alone under a big tree in a forest",
            "a small Indian boy of about eight in a plain white kurta sitting cross-legged alone under a huge old tree in a quiet forest clearing around 1908, eyes closed in meditation, a cloth school bag lying forgotten on the ground beside him, shafts of morning light, wide shot, serene"),
    "m30": ("A small boy left on a sun-baked village rooftop at midday, a rope tied to a post",
            "a small Indian boy of about ten sitting hunched against the low parapet of the flat sun-baked mud roof of a north Indian village house at midday around 1910, a coarse rope tied loosely around his waist to a wooden post, harsh white sunlight and heat haze, seen from a distance, wide shot, painful stillness"),
    "m31": ("The saint's hand on the forehead of a young man lying fainted outside a cave",
            "a young north Indian village man in a dhoti lying unconscious on the ground outside the dark mouth of an underground cave, a clay milk pot fallen and spilled beside him, a younger " + NKB + " kneeling beside him with one hand on his forehead, early morning light, medium shot, hushed"),
    "m32": ("An empty wooden takht on a veranda in the morning, an apple on the floor beside it",
            "an empty wooden takht covered with a checked woollen blanket on a hill temple veranda in the Kumaon hills in the morning, a single red apple lying on the wooden floor beside it, the long shadow of a young man falling across the floor, soft morning light, medium shot, quiet anticipation"),
    "m34": ("A misty village pond at dawn beside a small Hanuman shrine (a crop of n15 without the young man)",
            "a misty village pond at dawn in Gujarat around 1920, a small white Hanuman shrine with a painted image and a lamp on stone steps at the water's edge, an old tree, no people, wide shot, still"),
    "m35": ("Devotees sitting in rows for a meal at a hill ashram at dusk (a crop of L070 without the front faces)",
            "devotees sitting in long rows on a stone terrace eating from leaf plates beside a small stone hill temple in the Kumaon hills at dusk, the hills beyond, medium wide shot, warm"),
    "m33": ("Dada, a professor in glasses, unconvinced, a book on his knee",
            DADA + ", sitting on an ashram veranda in the 1960s with an open book on his knee, looking up with a doubtful, questioning expression, afternoon light, medium close shot, thoughtful and unconvinced"),
}


def frame_of(key):
    if key in NEW5: return f"frames-v5/{key}", NEW5[key][0], STYLE + NEW5[key][1]
    return v4.frame_of(key)


def rows(path):
    out, chapter = [], None
    for raw in (P / path).read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"): continue
        if raw.startswith("@CH|"): chapter = raw[4:].strip(); continue
        f = [x.strip() for x in raw.split("||")] + [""] * 6
        out.append((chapter, f[:6])); chapter = None
    return out


def split(text, latin):
    # one spoken sentence per line (quotes stay whole)
    if '"' in text: return [text]
    return re.split(r"(?<=[.?!])\s+(?=\S)" if latin else r"(?<=[।?!])\s+(?=\S)", text)


def main():
    show, say = rows("script-v7-hinglish-source.txt"), rows("script-v7-voice-source.txt")
    if len(show) != len(say): raise SystemExit(f"sources out of step: {len(show)} shown lines, {len(say)} spoken lines")
    lines = []
    for n, ((chapter, f), (_, g)) in enumerate(zip(show, say), 1):
        text, kind, asset, facts, beat, extra = f
        l = {"text": text, "kind": kind}
        if chapter: l["chapter"] = chapter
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
        a = split(text, True) if kind == "still" else [text]
        b = split(g[0], False) if kind == "still" else [g[0]]
        if len(a) != len(b): raise SystemExit(f"source line {n}: {len(a)} Hinglish sentences but {len(b)} Devanagari ones")
        for i, (pa, pb) in enumerate(zip(a, b)):
            x = dict(l, text=pa, say=pb)
            if i: x.pop("chapter", None); x.pop("opens", None)
            if i < len(a) - 1: x.pop("closes", None); x["cont"] = True   # the line goes on: a short pause, not the beat's
            lines.append(x)
    doc = json.loads((P / "script.json").read_text(encoding="utf-8")) if (P / "script.json").exists() else {}
    doc.update({"title": "Kya Neem Karoli Baba sach mein Hanuman ji the?", "language": "hi-Latn (Hinglish on screen, Devanagari to the voice)",
                "question": "Kya Neem Karoli Baba sach mein Hanuman ji the?", "end_screen": 20,
                "status": "v7 approved by the owner on 20 Nov 2026 (script-base rewrite; v5 kept in _script-v5-built.json)",
                "lines": lines})
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    new = sorted({l["frame"].split("/")[1] for l in lines if l.get("frame", "").startswith("frames-v5/")})
    (P / "art/frames-v5-prompts.json").write_text(json.dumps({k: STYLE + NEW5[k][1] for k in new}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["text"].split()) for l in lines), "words;", len(new), "new pictures:", ", ".join(new))


if __name__ == "__main__":
    main()
