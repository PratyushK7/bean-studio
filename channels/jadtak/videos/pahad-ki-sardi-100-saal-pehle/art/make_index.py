"""Writes art/runner/images-index.json for tools/chatgpt_runner.py from script.json: three character sheets first (the old man,
the family, the Bhotia trader), then one slot per picture key. A scene that shows one of them attaches that sheet, so the same
person looks the same in every picture. Slot numbers are in slots.json; art/collect.py copies finished pictures to art/frames/<key>.png.
Run: python art/make_index.py"""
import json, re, sys
from pathlib import Path

A = Path(__file__).resolve().parent; P = A.parent
sys.path.insert(0, str(P)); import build   # the look lines

SHEET = ("Create a 16:9 character reference sheet in a realistic photographic film style (35mm, natural light, muted earthy colours), "
         "plain light grey background, no text, no letters, no labels: {who}. Show the same person{s} from the front, in three-quarter view "
         "and from the side, full length, plus one close-up of {face}, all clearly the same {person}.")
sheets = [
    (1, "old man", SHEET.format(who=build.OLDMAN, s="", face="the face", person="man"), build.OLDMAN),
    (2, "family", SHEET.format(who=build.FAMILY, s="s", face="each face", person="people"), build.FATHER),
    (3, "bhotia trader", SHEET.format(who=build.BHOTIA, s="", face="the face", person="man"), build.BHOTIA),
]
lines = json.loads((P / "script.json").read_text(encoding="utf-8"))["lines"]
prompts = {}
for l in lines:
    for f, p in (("frame", "prompt"), ("frame2", "prompt2")):
        if l.get(f): prompts.setdefault(l[f].split("/")[-1], l[p])
index = [{"n": n, "type": "character", "name": name, "prompt": pr} for n, name, pr, _ in sheets]
slots = {}
for n, (key, pr) in enumerate(sorted(prompts.items(), key=lambda kv: int(kv[0][1:])), 10):
    pr = re.sub(r"^Create an image\.\s*", "", pr)
    refs = [sn for sn, _, _, look in sheets if look in pr]
    index.append({"n": n, "type": "scene", "name": key, "prompt": pr, "refs": refs})
    slots[key] = n
(A / "runner").mkdir(exist_ok=True)
(A / "runner/images-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
(A / "slots.json").write_text(json.dumps(slots, indent=1), encoding="utf-8")
print(len(index) - len(sheets), "scenes;", {name: sum(sn in e.get("refs", []) for e in index) for sn, name, _, _ in sheets})
