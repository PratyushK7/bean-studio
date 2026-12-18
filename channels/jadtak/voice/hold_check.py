"""Checks the silences make_music.py opened inside lines (holds before a fragment that follows a comma). Those are placed
from the waveform, so one could land inside a word. For each one: find the longest quiet stretch in the line in
voice/narration-held.mp3, and have Whisper (free, local) say which word comes right after it. It must be the fragment's
first word. Holds between lines need no check: per-line takes have exact line times.
  python hold_check.py <slug>      run after `make_music.py <slug> holds`; exits 1 if a hold is misplaced"""
import difflib, json, re, subprocess, sys, unicodedata
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parents[1] / "videos" / sys.argv[1]
SR = 16000
lines = json.loads((V / "script.json").read_text(encoding="utf-8"))["lines"]
said = {n: l.get("say", l["text"]) for n, l in enumerate(lines, 1)}
rows = {r["i"]: r for r in json.loads((V / "voice/narration-held-lines.json").read_text(encoding="utf-8"))}
plan = json.loads((V / "audio-cues.json").read_text(encoding="utf-8"))


def skeleton(w):
    w = unicodedata.normalize("NFC", w).replace("़", "")
    w = re.sub(r"[^\wऀ-ॿ]", "", w)
    return re.sub(r"[ा-्ँंःॅॉ]", "", w)


def inner(h):
    """the line and the fragment's first word, for a hold that sits after a comma inside its line; else None"""
    n, frag = h["line"], h.get("text", "")
    if frag and frag not in said[n]:
        hits = [k for k, t in said.items() if frag in t]
        n = hits[0] if len(hits) == 1 else n
    i = said[n].find(frag) if frag else -1
    if h["where"] != "before" or i <= 0 or "," not in said[n][:i]: return None
    return n, frag.split()[0]


todo = [(h, *x) for h in plan.get("holds", []) if (x := inner(h))]
if not todo: print("no holds inside lines"); sys.exit(0)
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=8)
bad = []
for h, n, first in todo:
    a, b = rows[n]["start"] - 0.1, rows[n]["end"] + 0.1
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", str(V / "voice/narration-held.mp3"),
                          "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(pcm, np.float32); hop = SR // 100
    db = 20 * np.log10(np.sqrt(np.mean(x[:len(x) // hop * hop].reshape(-1, hop) ** 2, 1)) + 1e-9)
    quiet = db < max(np.percentile(db, 95) - 30, -55); best, s = (0, 0), None
    for k, q in enumerate(list(quiet) + [False]):
        if q and s is None: s = k
        if not q and s is not None:
            if 10 < s and k < len(quiet) - 10 and k - s > best[1] - best[0]: best = (s, k)   # ignore the line's lead and tail
            s = None
    q0, q1 = best[0] / 100, best[1] / 100
    segs, _ = m.transcribe(x, language="hi", word_timestamps=True, condition_on_previous_text=False)
    words = [w for sg in segs for w in sg.words]
    after = next((w.word.strip() for w in words if w.end > q1 + 0.05), "")
    before = " ".join(w.word.strip() for w in words if w.end <= q1 + 0.05)
    ok = difflib.SequenceMatcher(None, skeleton(after), skeleton(first)).ratio() >= 0.5
    print(f"line {n}: {q1 - q0:.2f} s of silence, then \"{after}\" (expected \"{first}\") {'ok' if ok else 'MISPLACED'}")
    print(f"   heard before it: ...{before[-40:]}")
    if not ok: bad.append(n)
print(f"{len(todo) - len(bad)}/{len(todo)} holds inside lines are where they belong" + (f"; misplaced: {bad}" if bad else ""))
sys.exit(1 if bad else 0)
