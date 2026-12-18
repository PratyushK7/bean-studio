"""Makes Jad Tak's sound effects in channels/jadtak/sfx/ from code, so the channel owns them outright (no licence, no credit).
The mala-bead tick is the channel's recurring motif; the razor and the far train whistle are one-time placeholders that a
person must audition and may replace with a licensed recording. Deterministic: the same seed gives the same files.
Run: python make_sfx.py"""
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

OUT = Path(__file__).resolve().parent
SR = 44100
rng = np.random.default_rng(108)


def norm(x, peak_db=-1.0):
    return x / (np.abs(x).max() + 1e-12) * 10 ** (peak_db / 20)


def room(x, secs, level_db, seed):
    """a small dark room: an exponentially decaying noise tail, decorrelated per side"""
    r = np.random.default_rng(seed); n = int(secs * SR); t = np.arange(n) / SR
    out = []
    for _ in range(2):
        ir = r.standard_normal(n) * np.exp(-t / (secs / 6.9))
        ir = signal.sosfilt(signal.butter(2, 3500 / (SR / 2), output="sos"), ir)
        wet = np.pad(signal.fftconvolve(x, ir), (0, 1))[:len(x) + n]
        out.append(np.pad(x, (0, n)) + norm(wet, 0) * np.abs(x).max() * 10 ** (level_db / 20))
    return np.stack(out, 1)


def bead(seed, pitch=1.0, final=False):
    """two wooden beads meeting on a thread: a soft double click, short, dry"""
    r = np.random.default_rng(seed)
    n = int((0.5 if final else 0.12) * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for j, h in enumerate([0.0, r.uniform(0.007, 0.013)]):
        i0 = int(h * SR); m = n - i0
        exc = r.standard_normal(int(0.0025 * SR)) * np.hanning(int(0.0025 * SR))
        for f, tau, a in [(1700, 0.016, 1.0), (2900, 0.010, 0.55), (4300, 0.006, 0.25), (900, 0.022, 0.35)]:
            f *= pitch * (1 + r.uniform(-0.025, 0.025))
            ir = np.exp(-t[:m] / (tau * (1.6 if final else 1.0))) * np.sin(2 * np.pi * f * t[:m])
            out[i0:] += a * (0.55 if j else 1.0) * signal.fftconvolve(exc, ir)[:m]
    out = signal.sosfilt(signal.butter(2, 250 / (SR / 2), "highpass", output="sos"), out)
    return norm(out)


def razor():
    """two short strokes of a blade over stubble: band-limited noise with a dry crackle"""
    strokes = []
    for k, d in enumerate([0.32, 0.38]):
        n = int(d * SR)
        noise = signal.sosfilt(signal.butter(3, [2600 / (SR / 2), 7000 / (SR / 2)], "bandpass", output="sos"), rng.standard_normal(n))
        crackle = np.zeros(n); idx = rng.choice(n, int(d * 900), replace=False); crackle[idx] = rng.uniform(0.3, 1.0, len(idx))
        crackle = signal.sosfilt(signal.butter(2, [3000 / (SR / 2), 9000 / (SR / 2)], "bandpass", output="sos"), crackle)
        env = np.minimum(1, np.arange(n) / (0.05 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.09 * SR))
        strokes.append((0.6 * norm(noise, 0) + 0.8 * norm(crackle, 0)) * env)
        strokes.append(np.zeros(int(0.42 * SR)) if k == 0 else np.zeros(int(0.05 * SR)))
    return norm(np.concatenate(strokes))


def whistle():
    """a steam whistle heard from far away: a three-note chime with breath, darkened and set in a wide space"""
    d = 1.9; n = int(d * SR); t = np.arange(n) / SR
    glide = 0.9 + 0.1 * np.minimum(1, t / 0.18)
    x = np.zeros(n)
    for f0, a in [(370, 1.0), (466, 0.8), (554, 0.7)]:
        ph = 2 * np.pi * np.cumsum(f0 * glide) / SR
        for h, ah in [(1, 1.0), (2, 0.35), (3, 0.15)]:
            x += a * ah * np.sin(h * ph + rng.uniform(0, 6.28))
    breath = signal.sosfilt(signal.butter(2, [300 / (SR / 2), 1800 / (SR / 2)], "bandpass", output="sos"), rng.standard_normal(n))
    x = x / 3 + 0.25 * norm(breath, 0)
    env = np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.45)
    x = signal.sosfilt(signal.butter(2, 2200 / (SR / 2), output="sos"), x * env)
    return norm(room(norm(x), 2.2, -3, 7))


# ---- ambience beds (loop-friendly, 40 s, stereo) and stings, each with its own seed so the older files never change ----

def slow(r, n, rate_hz, lo, hi):
    """a smooth random curve between lo and hi, about rate_hz changes per second"""
    k = max(4, int(n / SR * rate_hz)); pts = r.uniform(lo, hi, k + 3)
    return np.interp(np.arange(n), np.linspace(0, n, k + 3), pts)


def seamless(x, secs=1.5):
    """fold the last secs over the start so the file loops without a click"""
    f = int(secs * SR); ramp = np.linspace(0, 1, f)[:, None] if x.ndim == 2 else np.linspace(0, 1, f)
    head = x[:f] * ramp + x[-f:] * (1 - ramp)
    return np.concatenate([head, x[f:-f]])


def band(x, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo / (SR / 2), hi / (SR / 2)], "bandpass", output="sos"), x)


def wind(seed, d=40, strength=1.0):
    """mountain wind: low rushing air whose pitch and level move in slow gusts, a little different on each side"""
    r = np.random.default_rng(seed); n = int(d * SR); out = []
    for side in range(2):
        noise = r.standard_normal(n); x = np.zeros(n)
        for lo, hi, w in [(120, 420, 1.0), (300, 900, 0.6), (900, 2200, 0.25 * strength)]:
            x += w * band(noise, lo, hi)
        gust = slow(r, n, 0.25, 0.25, 1.0) ** 1.6 * strength
        whistle = band(r.standard_normal(n), 600, 640, 2) * slow(r, n, 0.15, 0, 0.6) * strength
        out.append(x * gust + 0.6 * whistle)
    return norm(seamless(np.stack(out, 1)), -3)


def blizzard(seed, d=40):
    """a snowstorm: strong wind plus hissing driven snow in bursts"""
    r = np.random.default_rng(seed); n = int(d * SR)
    w = wind(seed + 1, d, 1.6)[:n]; hiss = []
    for side in range(2):
        h = band(r.standard_normal(n), 2500, 7000) * slow(r, n, 0.6, 0.1, 1.0) ** 2
        hiss.append(h)
    x = w + 0.5 * norm(seamless(np.stack(hiss, 1)), 0)[:len(w)]
    return norm(x, -3)


def fire(seed, d=40):
    """a small wood fire: a soft low roar with crackles and the odd pop"""
    r = np.random.default_rng(seed); n = int(d * SR); out = []
    for side in range(2):
        roar = signal.sosfilt(signal.butter(2, 400 / (SR / 2), output="sos"), r.standard_normal(n)) * slow(r, n, 0.5, 0.6, 1.0)
        cr = np.zeros(n)
        for t in np.sort(r.uniform(0, d, int(d * 9))):
            i = int(t * SR); L = int(r.uniform(0.002, 0.012) * SR)
            if i + L < n: cr[i:i + L] += r.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * r.uniform(0.2, 1.0) ** 2
        for t in r.uniform(0, d, int(d / 4)):
            i = int(t * SR); L = int(0.04 * SR)
            if i + L < n: cr[i:i + L] += 2.5 * r.standard_normal(L) * np.exp(-np.arange(L) / (L / 6))
        cr = signal.sosfilt(signal.butter(2, 1500 / (SR / 2), "highpass", output="sos"), cr)
        out.append(0.8 * norm(roar, 0) + norm(cr, 0))
    return norm(seamless(np.stack(out, 1)), -3)


def static(seed, d=20):
    """old radio static: band-limited hiss with flutter, crackle and a faint wandering whistle (no words, no signal)"""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR
    x = band(r.standard_normal(n), 300, 3200) * slow(r, n, 3, 0.5, 1.0)
    clicks = (r.random(n) < 0.0015) * r.standard_normal(n) * 6
    tone = 0.08 * np.sin(2 * np.pi * np.cumsum(slow(r, n, 0.3, 900, 1600)) / SR)
    x = x + band(clicks, 500, 4000) + tone
    return norm(seamless(np.stack([x, x * 0.97], 1)), -3)


def hit(seed):
    """a cinematic low hit for a reveal: a falling sub thump, a short noise body and a long dark tail"""
    r = np.random.default_rng(seed); d = 0.9; n = int(d * SR); t = np.arange(n) / SR
    f = 34 + 70 * np.exp(-t / 0.06)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.35)
    x += 0.35 * signal.sosfilt(signal.butter(2, 900 / (SR / 2), output="sos"), r.standard_normal(n)) * np.exp(-t / 0.05)
    return norm(room(norm(x), 3.5, -6, seed))


def riser(seed, d=3.0):
    """a riser into a re-hook: noise whose band and level climb, plus a rising tone, cut off at the top"""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; out = []
    for side in range(2):
        noise = r.standard_normal(n); x = np.zeros(n); steps = 24
        for k in range(steps):
            a, b = k * n // steps, (k + 1) * n // steps; c = 300 * (12000 / 300) ** (k / steps)
            x[a:b] = band(noise, c * 0.7, min(c * 1.4, 20000))[a:b]
        tone = np.sin(2 * np.pi * np.cumsum(110 * 4 ** (t / d)) / SR) * 0.3
        out.append((x + tone) * (t / d) ** 2.2)
    x = np.stack(out, 1); x[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
    return norm(x, -1)


def swell(seed, d=2.5):
    """a soft swell for a date stamp or a chapter turn: airy noise rising, then a quick fall"""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR
    env = np.where(t < d * 0.8, (t / (d * 0.8)) ** 3, np.exp(-(t - d * 0.8) / 0.12))
    out = [band(r.standard_normal(n), 2000, 9000) * env for _ in range(2)]
    return norm(room(norm(np.stack(out, 1).mean(1)), 1.5, -8, seed), -2)


def main():
    for k in range(6):
        wavfile.write(OUT / f"bead-tick-{k + 1}.wav", SR, bead(10 + k, pitch=1 + (k - 2.5) * 0.012).astype("float32"))
    wavfile.write(OUT / "bead-tick-final.wav", SR, norm(room(bead(99, pitch=0.94, final=True), 0.6, -16, 3)).astype("float32"))
    wavfile.write(OUT / "razor-strokes.wav", SR, razor().astype("float32"))
    wavfile.write(OUT / "train-whistle-far.wav", SR, whistle().astype("float32"))
    for name, x in [("amb-mountain-wind.wav", wind(201)), ("amb-blizzard.wav", blizzard(202)), ("amb-fire.wav", fire(203)),
                    ("amb-radio-static.wav", static(204)), ("hit-low.wav", hit(205)), ("riser-3s.wav", riser(206)), ("swell-soft.wav", swell(207))]:
        wavfile.write(OUT / name, SR, x.astype("float32"))
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.wav"))))


if __name__ == "__main__": main()
