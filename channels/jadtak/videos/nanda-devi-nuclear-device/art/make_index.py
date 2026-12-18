"""Writes art/runner/images-index.json for tools/chatgpt_runner.py from script.json: four reference sheets first (Kohli, McCarthy
and Wangyal, always from behind or masked, since they are recently living people whose faces are never generated, and the
plutonium generator), then one slot per picture key. A scene whose prompt carries a sheet's look line attaches that sheet, so
the same person or object looks the same in every picture. Slot numbers are in slots.json; art/collect.py copies finished
pictures to art/frames/<key>.png.
Run: python art/make_index.py"""
import json, re, sys
from pathlib import Path

A = Path(__file__).resolve().parent; P = A.parent
sys.path.insert(0, str(P)); import build   # the look lines

BACK = ("Create a 16:9 character reference sheet in a realistic photographic film style (35mm, natural light, muted earthy colours), "
        "plain light grey background, no text, no letters, no labels: {who}. Show the same person only from behind, from the back "
        "three-quarter and in silhouette, full length, plus one close-up of the {detail}; the face is never visible.")
OBJECT = ("Create a 16:9 reference sheet in a realistic photographic film style (35mm, natural light, muted earthy colours), plain light "
          "grey background, no text, no letters, no labels: {what}. Show the same object from the front, from the side and from above, "
          "plus one close-up of its cooling fins.")
sheets = [
    (1, "kohli", BACK.format(who=build.KOHLI, detail="turban and parka from behind"), build.KOHLI),
    (2, "mccarthy", BACK.format(who=build.MCCARTHY, detail="red jacket and wool cap from behind"), build.MCCARTHY),
    (3, "wangyal", BACK.format(who=build.WANGYAL, detail="balaclava and goggles").replace("the face is never visible", "the face is always hidden by the balaclava and goggles"), build.WANGYAL),
    (4, "device", OBJECT.format(what=build.DEVICE), build.DEVICE),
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
    # Kohli's look line is also used with replace() (k21 uniform, k42 without "seen from behind"): match on its first clause
    refs = [sn for sn, _, _, look in sheets if look.split(",")[0] in pr]
    index.append({"n": n, "type": "scene", "name": key, "prompt": pr, "refs": refs})
    slots[key] = n
(A / "runner").mkdir(exist_ok=True)
(A / "runner/images-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
(A / "slots.json").write_text(json.dumps(slots, indent=1), encoding="utf-8")
print(len(index) - len(sheets), "scenes;", {name: sum(sn in e.get("refs", []) for e in index) for sn, name, _, _ in sheets})
