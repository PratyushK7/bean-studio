"""2x ESRGAN upscale of every picture the Remotion edit uses (free: WaveSpeed's local upscaler, tools/video/ws_upscale.js).
  stage   copy each source PNG to art/hd/in/NNN.png and write art/hd/map.json
  finish  turn art/hd/out/NNN.png into the edit's public/<slug>/frames/<name>.jpg (the old 1672px JPGs move to frames-sd/)"""
import json, shutil, sys
from pathlib import Path
from PIL import Image
V = Path(__file__).resolve().parents[1]; slug = V.name
PUB = V.parents[1] / "remotion/public" / slug
HD = V / "art/hd"
def src_of(name):
    if name.startswith(("frames-v2__", "frames-v3__", "frames-v4__", "frames-v5__", "frames__", "test-frames__")): return V / "art" / (name.replace("__", "/") + ".png")
    raise SystemExit(f"unknown frame {name}")
if sys.argv[1] == "stage":
    # numbers already given keep their picture (the upscaler skips finished numbers); new pictures get the next numbers
    names = sorted(p.stem for p in (PUB / "frames").glob("*.jpg") if not p.stem.endswith("-blur"))
    (HD / "in").mkdir(parents=True, exist_ok=True)
    m = json.loads((HD / "map.json").read_text(encoding="utf-8")) if (HD / "map.json").exists() else {}
    new = [n for n in names if n not in m.values()]
    for n in new:
        k = f"{len(m) + 1:03d}"; m[k] = n; shutil.copy(src_of(n), HD / "in" / f"{k}.png")
    (HD / "map.json").write_text(json.dumps(m, indent=1), encoding="utf-8"); print(len(new), "new staged,", len(m), "in all")
else:
    m = json.loads((HD / "map.json").read_text(encoding="utf-8")); sd = PUB / "frames-sd"; sd.mkdir(exist_ok=True); n = 0
    for k, name in m.items():
        out = HD / "out" / f"{k}.png"
        if not out.exists(): print("missing", k, name); continue
        dst = PUB / "frames" / f"{name}.jpg"
        if not (sd / dst.name).exists(): shutil.copy(dst, sd / dst.name)
        im = Image.open(out).convert("RGB"); im = im.resize((2880, round(2880 * im.height / im.width)), Image.LANCZOS)
        im.save(dst, quality=92); n += 1
    print(n, "HD frames written")
