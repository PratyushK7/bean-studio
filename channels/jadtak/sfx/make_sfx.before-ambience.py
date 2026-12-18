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


def main():
    for k in range(6):
        wavfile.write(OUT / f"bead-tick-{k + 1}.wav", SR, bead(10 + k, pitch=1 + (k - 2.5) * 0.012).astype("float32"))
    wavfile.write(OUT / "bead-tick-final.wav", SR, norm(room(bead(99, pitch=0.94, final=True), 0.6, -16, 3)).astype("float32"))
    wavfile.write(OUT / "razor-strokes.wav", SR, razor().astype("float32"))
    wavfile.write(OUT / "train-whistle-far.wav", SR, whistle().astype("float32"))
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.wav"))))


if __name__ == "__main__": main()
