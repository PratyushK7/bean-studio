"""The upload master: the rendered video at YouTube's loudness. The Remotion render comes out about 1 to 3 dB under
-14 LUFS (v4 -17, v5 -15.1), so the last step raises it with a gentle limiter and checks the result. The video stream is
copied untouched.
  python master.py <slug>      cut/final-vN.mp4 (newest) -> cut/final-vN-master.mp4; exits 1 if the result misses the target"""
import json, re, subprocess, sys
from pathlib import Path

TARGET, CEILING = -14.0, -1.0          # integrated LUFS, true peak dBTP
V = Path(__file__).resolve().parents[1] / "videos" / sys.argv[1]


def loudness(f):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    j = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    return float(j["input_i"]), float(j["input_tp"])


def version(p):
    return int(re.search(r"final-v(\d+)", p.name)[1])


src = max((p for p in (V / "cut").glob("final-v*.mp4") if "master" not in p.name), key=version)
dst = src.with_name(src.stem + "-master.mp4")
i, tp = loudness(src)
gain = TARGET - i
print(f"{src.name}: {i:.1f} LUFS, {tp:.1f} dBTP -> +{gain:.1f} dB")
for limit in (0.84, 0.80, 0.76):      # sample ceiling of the limiter; lower it if the true peak still passes -1 dBTP
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-c:v", "copy",
                    "-af", f"volume={gain:.2f}dB,alimiter=limit={limit}:level=false:attack=5:release=80",
                    "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(dst)], check=True)
    i2, tp2 = loudness(dst)
    print(f"{dst.name}: {i2:.1f} LUFS, {tp2:.1f} dBTP (limiter {limit})")
    if tp2 <= CEILING: break
ok = abs(i2 - TARGET) <= 0.5 and tp2 <= CEILING
print("ok" if ok else f"missed the target ({TARGET} LUFS, {CEILING} dBTP)")
sys.exit(0 if ok else 1)
