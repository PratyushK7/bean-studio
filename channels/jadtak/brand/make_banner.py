"""Jad Tak banner 2560x1440 from the ChatGPT original, rearranged so the wordmark, roots and tagline sit inside YouTube's
phone-safe band (the middle 1546x423: x 507-2053, y 508-932). Background art is kept; the foreground is cut out, re-placed smaller.
    python make_banner.py   -> banner/jadtak-banner-2560x1440.png"""
import cv2, numpy as np
from pathlib import Path
H = Path(__file__).parent
src = cv2.imread(str(H / "source/jadtak-banner-gpt-original.png"))            # 1672x941, BGR
h0, w0 = src.shape[:2]
lum = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY).astype(np.float32)
cream = np.clip((lum - 95) / 60, 0, 1)                                         # soft cream mask (soil ~45, sky ~70, cream ~235)
fg = np.zeros_like(cream); fg[300:850, 470:1260] = cream[300:850, 470:1260]
horizon0 = 487                                                                  # the wordmark's bar sits on the horizon
# 1. clean background: remove all cream, fill from the surroundings
m = (fg > 0.05).astype(np.uint8) * 255; m = cv2.dilate(m, np.ones((9, 9), np.uint8))
bg = cv2.inpaint(src, m, 7, cv2.INPAINT_TELEA)
bg[430:horizon0, 460:1270] = bg[428, 460:1270][None]                             # clean sky and a crisp horizon where the old bar was
bg[horizon0:horizon0 + 3, 460:1270] = bg[horizon0 + 3, 460:1270][None]
# 2. cutouts (BGR colour kept as flat cream, alpha from the mask)
def cut(y0, y1, x0, x1):
    a = fg[y0:y1, x0:x1]; ys, xs = np.where(a > 0.05); y0, y1, x0, x1 = y0 + ys.min(), y0 + ys.max() + 1, x0 + xs.min(), x0 + xs.max() + 1
    return fg[y0:y1, x0:x1], (y0, x0)
tag, _ = cut(300, 400, 470, 1260)
blk, (by, bx) = cut(440, 850, 470, 1260)
# 3. canvas: the background scaled to the canvas width, its horizon moved to HZ
W, Hh, HZ = 2560, 1440, 598
s = (Hh - HZ) / (h0 - horizon0) * 1.0                                            # big enough that the soil reaches the bottom edge
big = cv2.resize(bg, (int(w0 * s), int(h0 * s)), interpolation=cv2.INTER_CUBIC)
top, left = int(round(horizon0 * s)) - HZ, (big.shape[1] - W) // 2
canvas = big[top:top + Hh, left:left + W].astype(np.float32)
s_fg = W / w0                                                                    # the cutouts keep the scale of a full-width banner
# faint roots through the middle soil, where the old wordmark's roots were cleaned away (same family as the ChatGPT ones)
rng = np.random.default_rng(11); ov = np.zeros((Hh, W), np.float32)
def root(x, y, ang, ln, w, d=0):
    n = max(6, int(ln / 26)); pts = [(x, y)]
    for _ in range(n):
        ang += (rng.random() - .5) * .5; x += np.sin(ang) * ln / n; y += np.cos(ang) * ln / n; pts.append((x, y))
    for i in range(len(pts) - 1):
        cv2.line(ov, (int(pts[i][0]), int(pts[i][1])), (int(pts[i + 1][0]), int(pts[i + 1][1])), 1.0, max(1, int(w * (1 - i / n))), cv2.LINE_AA)
        if d < 3 and ln > 60 and i % 2 == 1 and rng.random() < .5: root(pts[i][0], pts[i][1], ang + rng.choice([-1, 1]) * (.6 + rng.random() * .5), ln * (.3 + rng.random() * .25), w * .5, d + 1)
for x0 in np.linspace(760, 1800, 9): root(x0, HZ + 6, (rng.random() - .5) * .8, 260 + rng.random() * 380, 9)
ov = cv2.GaussianBlur(ov, (0, 0), 1.1) * 0.55
canvas = canvas * (1 - ov[..., None]) + np.array([35, 52, 78], np.float32) * ov[..., None]
def put(a, cx, ytop, k):
    a = cv2.resize(a, (int(a.shape[1] * s_fg * k), int(a.shape[0] * s_fg * k)), interpolation=cv2.INTER_AREA)
    x = int(cx - a.shape[1] / 2); y = int(ytop)
    reg = canvas[y:y + a.shape[0], x:x + a.shape[1]]
    reg[:] = reg * (1 - a[..., None]) + np.array([221, 235, 243], np.float32) * a[..., None]   # cream #F3EBDD in BGR
    return x, y, a.shape[1], a.shape[0]
K = 0.62
r = put(blk, W / 2, HZ, K)                                                       # bar top on the horizon
t = put(tag, W / 2 + 120, HZ - 12 - int(tag.shape[0] * s_fg * 0.5) - 14, 0.5)       # tagline just above the horizon
print("wordmark+roots", r, "tagline", t, "safe band x 507-2053 y 508-932")
out = H / "banner/jadtak-banner-2560x1440.png"; cv2.imwrite(str(out), canvas.clip(0, 255).astype(np.uint8)); print(out)
