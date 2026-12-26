"""Writes art/runner/images-index.json for tools/chatgpt_runner.py from script.json: one slot per picture key, no character
sheets. The prehistoric people are kept consistent by build.py's look lines (LUCY, TAUNG, ERECTUS, NEAN, DENNY, SAPIENS),
pasted word for word into every prompt that shows them; attaching sheets through the file picker hung ChatGPT in BrowserOS
(23 Dec 2026). Slot numbers are stable (slots.json): a picture keeps the slot it was made in, a new one takes the next free slot.
Run: python art/make_index.py"""
import json, re
from pathlib import Path

A = Path(__file__).resolve().parent; P = A.parent
lines = json.loads((P / "script.json").read_text(encoding="utf-8"))["lines"]
prompts = {}
for l in lines:
    if l.get("frame"): prompts.setdefault(l["frame"].split("/")[-1], l["prompt"])
    if l.get("frame2"): prompts.setdefault(l["frame2"].split("/")[-1], l["prompt2"])
old = json.loads((A / "slots.json").read_text(encoding="utf-8")) if (A / "slots.json").exists() else {}
nxt = max(list(old.values()) + [0]) + 1
index, slots = [], {}
for key, pr in sorted(prompts.items(), key=lambda kv: int(kv[0][1:])):
    if key in old: n = old[key]
    else: n, nxt = nxt, nxt + 1
    index.append({"n": n, "type": "scene", "name": key, "prompt": re.sub(r"^Create an image\.\s*", "", pr), "refs": []})
    slots[key] = n
index.sort(key=lambda e: e["n"])
(A / "runner").mkdir(exist_ok=True)
(A / "runner/images-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
(A / "slots.json").write_text(json.dumps(slots, indent=1), encoding="utf-8")
print(len(index), "scenes")
