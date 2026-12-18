"""Measures new tracks for Jad Tak's music library and adds them to _analysis.json (make_music.py levels every track by its LUFS).

    python channels/jadtak/music/analyse.py            every .mp3 here that _analysis.json does not list yet
    python channels/jadtak/music/analyse.py --all      re-measure everything

Writes lufs (EBU R128 integrated), minutes and centroid_hz (brightness, from a 30 s excerpt). Existing entries keep their other fields."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

LIB = Path(__file__).resolve().parent; OUT = LIB / "_analysis.json"; SR = 22050


def lufs(p):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True).stderr.decode("utf-8", "replace")
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", err[err.rfind("Summary:"):]).group(1))


def excerpt(p, start=30, dur=30):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="float32")


def minutes(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout
    return round(float(out) / 60, 1)


def main():
    data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    for p in sorted(LIB.glob("*.mp3")):
        if p.name in data and "--all" not in sys.argv: continue
        x = excerpt(p); x = x if len(x) > SR else excerpt(p, 0)
        spec = np.abs(np.fft.rfft(x * np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1 / SR)
        e = {"lufs": round(lufs(p), 2), "minutes": minutes(p), "centroid_hz": int((spec * f).sum() / (spec.sum() + 1e-12))}
        data[p.name] = {**data.get(p.name, {}), **e}; print(p.name, e, flush=True)
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
