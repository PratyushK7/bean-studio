"""Copies finished runner pictures (art/runner/images/NNN.png) to art/frames/<key>.png and draws contact sheets of the people
(contact-people.jpg: the four reference sheets and every picture that attaches one) and of everything (contact-sheet-N.jpg),
for the same-face check before the timeline.
Run: python art/collect.py"""
import json, shutil
from pathlib import Path
from PIL import Image, ImageDraw

A = Path(__file__).resolve().parent; R = A / "runner"
slots = json.loads((A / "slots.json").read_text(encoding="utf-8"))
index = {e["n"]: e for e in json.loads((R / "images-index.json").read_text(encoding="utf-8"))}
(A / "frames").mkdir(exist_ok=True)
have = []
for key, n in slots.items():
    src = R / "images" / f"{n:03d}.png"
    if src.exists():
        shutil.copy(src, A / "frames" / f"{key}.png"); have.append((key, src))
print(f"{len(have)} of {len(slots)} pictures in art/frames")


def sheet(items, out, cols=6, w=320):
    h = w * 9 // 16 + 22
    img = Image.new("RGB", (cols * w, ((len(items) + cols - 1) // cols) * h), "white"); d = ImageDraw.Draw(img)
    for i, (label, src) in enumerate(items):
        x, y = (i % cols) * w, (i // cols) * h
        img.paste(Image.open(src).convert("RGB").resize((w - 4, w * 9 // 16 - 4)), (x + 2, y + 2))
        d.text((x + 6, y + w * 9 // 16 + 4), label, fill="black")
    img.save(out, quality=85); print(out.name, len(items))


people = [(index[n]["name"], R / "images" / f"{n:03d}.png") for n in (1, 2, 3, 4) if (R / "images" / f"{n:03d}.png").exists()]
people += [(f"{k} refs {index[slots[k]]['refs']}", s) for k, s in have if index[slots[k]]["refs"]]
if people: sheet(people, A / "contact-people.jpg")
for i in range(0, len(have), 48):
    sheet([(k, s) for k, s in have[i:i + 48]], A / f"contact-sheet-{i // 48 + 1}.jpg")
