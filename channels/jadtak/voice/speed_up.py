"""Speeds up a finished narration without changing its pitch (ffmpeg atempo), and moves its line times and subtitles with it.
Added 18 Dec 2026 from the channel's retention data: the pahad video ran at about 126 words a minute and lost half its viewers
by 0:50. Sarvam's pace stays at 0.92 in voice.json so the paid takes stay reusable from the cache; this makes them faster.
  python speed_up.py <slug> [factor]     voice/sarvam-narration.mp3 + sarvam-lines.json + <slug>.srt
                                          -> voice/sarvam-fast.mp3 + sarvam-fast-lines.json + <slug>-fast.srt (factor 1.08)
Then: make_music.py <slug> holds --voice voice/sarvam-fast.mp3 --lines voice/sarvam-fast-lines.json"""
import json, re, subprocess, sys
from pathlib import Path

V = Path(__file__).resolve().parents[1] / "videos" / sys.argv[1] / "voice"
k = float(sys.argv[2]) if len(sys.argv) > 2 else 1.08

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(V / "sarvam-narration.mp3"), "-af", f"atempo={k}", "-b:a", "192k",
                str(V / "sarvam-fast.mp3")], check=True)
rows = json.loads((V / "sarvam-lines.json").read_text(encoding="utf-8"))
for r in rows:
    for f in ("start", "end", "pause"):
        if isinstance(r.get(f), (int, float)): r[f] = round(r[f] / k, 3)
(V / "sarvam-fast-lines.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


def scaled(m):
    t = (int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) + int(m[4]) / 1000) / k
    return "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, int(t % 60), round(t % 1 * 1000) % 1000)


srt = V / f"{V.parent.name}.srt"
if srt.exists():
    (V / f"{V.parent.name}-fast.srt").write_text(re.sub(r"(\d\d):(\d\d):(\d\d),(\d\d\d)", scaled, srt.read_text(encoding="utf-8")), encoding="utf-8")
print(f"sarvam-fast.mp3: x{k}, {rows[-1]['end'] / 60:.2f} min of narration")
