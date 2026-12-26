"""Finds visual glitches in a rendered Jad Tak video before the owner sees them (added 18 Dec 2026 after the owner found three
at 0:47, 1:27 and 1:33: a paper card flashing empty, and titles re-wrapping mid-animation).
  flicker: a frame that differs sharply from both neighbours while they match each other (something vanished for a frame)
  jump:    a sudden change inside a shot, away from its start and its dissolve (text re-wrapping, a layout snap)
  python check_glitches.py <slug> [video.mp4]      default: the newest cut/final-vN.mp4; exits 1 if anything is found"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parent; slug = sys.argv[1]; V = R.parent / "videos" / slug
src = Path(sys.argv[2]) if len(sys.argv) > 2 else max((p for p in (V / "cut").glob("final-v*.mp4") if "master" not in p.name),
                                                      key=lambda p: int(re.search(r"final-v(\d+)", p.name)[1]))
W, H, OVERLAP, EXIT = 192, 108, 16, 10   # small frames are enough; a shot dissolves in over OVERLAP and a card fades out over EXIT
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                     capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
d1 = np.abs(fr[1:] - fr[:-1]).mean(axis=(1, 2))          # frame i -> i+1
d2 = np.abs(fr[2:] - fr[:-2]).mean(axis=(1, 2))          # frame i -> i+2
tl = json.loads((R / "public" / slug / "timeline.json").read_text(encoding="utf-8"))
shots = [(s["from"], s["from"] + s["dur"], s["i"], s["type"]) for s in tl["shots"]]
med = float(np.median(d1)); found = []
for i in range(1, len(d1) - 1):
    a, b = d1[i - 1], d1[i]          # into frame i, out of frame i
    if min(a, b) > max(6 * med, 3) and d2[i - 1] < 0.35 * min(a, b):
        found.append((i, "flicker", round(float(min(a, b)), 1)))
for i in range(len(d1)):
    sh = next((s for s in shots if s[0] <= i + 1 < s[1]), None)
    if not sh or sh[3] in ("wipe",): continue                     # a wipe is meant to sweep
    # a figure's number counts up over its frames 4 to 46 (Cinema's Count), changing every frame by design; after shaadi v5
    # measured 84 to 94% of those changes inside the number, the count's frames are skipped (the digits sit in fixed cells)
    if sh[3] == "figure" and sh[0] + 4 <= i + 1 <= sh[0] + 48: continue
    if sh[0] + OVERLAP + 2 < i + 1 < sh[1] - EXIT - 3 and d1[i] > max(8 * med, 4):
        found.append((i + 1, f"jump in L{sh[2]} {sh[3]}", round(float(d1[i]), 1)))
seen = set(); out = []
for f, kind, v in sorted(found):
    if any(abs(f - g) < 15 for g in seen): continue
    seen.add(f); out.append(f"{int(f / 30 // 60)}:{f / 30 % 60:05.2f}  frame {f}  {kind}  ({v})")
print(f"{src.name}: {len(fr)} frames, median change {med:.2f}; {len(out)} glitch(es)")
print("\n".join(out))
sys.exit(1 if out else 0)
