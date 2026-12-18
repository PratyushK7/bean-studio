"""Transcribe the narration with Whisper (free, local) and save every word with its time, so the script can be checked
against what the voice actually said: dropped words, misread words, and pauses in the wrong places.
  python asr_check.py <slug> [audio] [model] [--vad]   -> videos/<slug>/voice/asr/words.json (words-vad.json with --vad)"""
import json, sys, time
from pathlib import Path
from faster_whisper import WhisperModel
args = [a for a in sys.argv[1:] if not a.startswith("--")]
V = Path(__file__).resolve().parents[1] / "videos" / args.pop(0)
audio = Path(args[0]) if args else V / "voice/narration-held.mp3"
model = args[1] if len(args) > 1 else "large-v3-turbo"
t = time.time()
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=8)   # leaves cores for the browser
# decode with ffmpeg (the installed PyAV is too new for faster-whisper's own decoder)
import subprocess, numpy as np
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
segs, info = m.transcribe(np.frombuffer(pcm, np.float32), language="hi", word_timestamps=True, beam_size=5, vad_filter="--vad" in sys.argv,
                          condition_on_previous_text=False)
out = []
for s in segs:
    out.append({"start": s.start, "end": s.end, "text": s.text,
                "words": [{"w": w.word, "s": w.start, "e": w.end, "p": w.probability} for w in s.words]})
    print(f"{s.end:7.1f}s  {time.time() - t:6.0f}s elapsed", flush=True)
(V / "voice/asr").mkdir(exist_ok=True)
(V / "voice/asr" / ("words-vad.json" if "--vad" in sys.argv else "words.json")).write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
print("done", len(out), "segments")
