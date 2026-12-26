"""Checks the sound of a Jad Tak edit for the places a viewer drifts off, the way asr_check checks the words (added 25 Dec 2026,
the owner: "check music and sfxs at every point required to keep the viewers engaged throughout"). Reads the stems and
resolved cues that `make_music.py <slug> preview` writes to videos/<slug>/audio-preview/.
  dead air      the whole mix near-silent for more than 1.2 s (a planned silence still has the voice or a heartbeat)
  no music      the bed inaudible for more than 2 s outside the plan's silences (a track ending early, a quiet intro)
  flat stretch  more than 35 s with nothing new in the sound: no music change, effect, ambience, music moment or silence
  long cue      one tune for more than 100 s
  bare beat     a twist, turn, payoff, hook, rehook or callback line, or a chapter start, with no sound event within 1.5 s
  buried hit    an effect less than 3 dB above the music around it (nobody hears it); a bed more than 10 dB under it
  loud hit      an effect peaking more than 2 dB above the voice's peaks around it (it startles)
  clipping      the mix's sample peak within 1 dB of full scale
  masked words  a 10-second window where the music sits less than 14 dB under the voice in the 1-4 kHz band
  python check_sound.py <slug>        exits 1 if anything is found; writes audio-preview/sound-check.md"""
import json, sys
from pathlib import Path
import numpy as np
from scipy import signal
from make_music import SR, decode

R = Path(__file__).resolve().parent; slug = sys.argv[1]; V = R.parent / "videos" / slug; A = V / "audio-preview"
lines = json.loads((V / "script.json").read_text(encoding="utf-8"))["lines"]
rows = json.loads((A / "lines-held.json").read_text(encoding="utf-8"))
res = json.loads((A / "cues-resolved.json").read_text(encoding="utf-8"))
plan = json.loads((V / "audio-cues.json").read_text(encoding="utf-8"))
voice, bed, fx = (decode(A / f, 1)[:, 0] for f in ("voice.mp3", "music.mp3", "sfx.mp3"))
n = min(map(len, (voice, bed, fx))); voice, bed, fx = voice[:n], bed[:n], fx[:n]; total = n / SR
HOP = int(0.05 * SR)
db = lambda x: 10 * np.log10(np.add.reduceat(x[: len(x) // HOP * HOP] ** 2, np.arange(0, len(x) // HOP * HOP, HOP)) / HOP + 1e-12)
vdb, bdb, fdb, mdb = db(voice), db(bed), db(fx), db(voice + bed + fx)
at = lambda t: min(len(mdb) - 1, int(t / 0.05))
mm = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
found = []


def runs(mask, min_s):
    """[(start s, end s)] of runs of True at least min_s long"""
    out, k = [], 0
    while k < len(mask):
        if mask[k]:
            j = k
            while j < len(mask) and mask[j]: j += 1
            if (j - k) * 0.05 >= min_s: out.append((k * 0.05, j * 0.05))
            k = j
        else: k += 1
    return out


cues = {c["label"]: c["t"] for c in res["cues"]}
sil = [(cues[f"{s['id']} music out"] - s["out_fade"], cues[f"{s['id']} music back"] + s["back_fade"]) for s in plan.get("silences", [])]
in_sil = lambda a, b: any(a >= s0 - 0.5 and b <= s1 + 0.5 for s0, s1 in sil)

for a, b in runs(mdb < -55, 1.2):
    if a > 1.0 and b < total - 1.0: found.append(("dead air", a, f"{b - a:.1f} s of near silence"))
for a, b in runs(bdb < -50, 2.0):
    if a > 1.0 and b < total - 3.0 and not in_sil(a, b): found.append(("no music", a, f"the bed is gone for {b - a:.1f} s"))

# every moment the sound changes
ev = [(c["t"], c["label"]) for c in res["cues"] if c["label"].startswith("bed ") and ":" in c["label"]]
ev += [(h["t"], h["id"]) for h in res["hits"]]
ev += [(cues[f"{s['id']} music out"], s["id"]) for s in plan.get("silences", [])]
for h in plan.get("holds", []):
    r = rows[h["line"] - 1]; ev.append((r["end"], f"music moment after line {h['line']}"))
ev.sort()
times = [0.0] + [t for t, _ in ev] + [total]
for a, b in zip(times, times[1:]):
    if b - a > 35: found.append(("flat stretch", a, f"{b - a:.0f} s with nothing new in the sound (to {mm(b)})"))
beds = sorted((c["t"], c["label"]) for c in res["cues"] if c["label"].startswith("bed ") and ":" in c["label"])
for (a, lab), (b, _) in zip(beds, beds[1:] + [(total, "")]):
    if b - a > 100: found.append(("long cue", a, f"{lab.split(': ', 1)[1]} plays {b - a:.0f} s"))

STRONG = {"twist", "turn", "payoff", "hook", "rehook", "callback"}
strong = lambda k: lines[k].get("beat") in STRONG or bool(lines[k].get("chapter"))
k = 0
while k < len(lines):
    if not strong(k): k += 1; continue
    j = k                                    # back-to-back lines of one beat (a question and its answer) are one moment
    while j + 1 < len(lines) and strong(j + 1) and lines[j + 1].get("beat") == lines[k].get("beat") and not lines[j + 1].get("chapter"): j += 1
    s, e = rows[k]["start"], rows[j]["end"]
    if not any(s - 1.5 <= t <= e + 1.5 for t, _ in ev):
        found.append(("bare beat", s, f"line {k + 1}{f'-{j + 1}' if j > k else ''} ({lines[k].get('beat') or 'chapter'}): {lines[k]['text'][:60]}"))
    k = j + 1

SFX = {c["id"]: c for c in plan.get("sfx", [])}; AMB = {c["id"]: c for c in plan.get("ambience", [])}
for h in res["hits"]:
    if "every" in SFX.get(h["id"], {}): continue
    k = at(h["t"])
    if h["id"] in AMB:                       # a bed: its whole stretch against the music under it (texture, so 10 dB under is fine)
        e = at(cues[f"{h['id']} to"]); f_lv = 10 * np.log10(np.mean(10 ** (fdb[k:e] / 10))); b_lv = 10 * np.log10(np.mean(10 ** (bdb[k:e] / 10)))
        if f_lv < b_lv - 10: found.append(("buried bed", h["t"], f"{h['id']}: {f_lv - b_lv:+.1f} dB against the music"))
        continue
    # a hit: its loudest point over its own length (a riser peaks at its end), up to 3 s
    ln = min(3.0, len(decode(R.parent / "sfx" / SFX[h["id"]]["files"][0], 1)) / SR)
    w = slice(k, min(len(fdb), k + max(4, int(ln / 0.05))))
    f_pk, b_lv = fdb[w].max(), np.percentile(bdb[w], 75)
    v_pk = np.percentile(vdb[max(0, k - 100): k + 100], 98)
    if f_pk < b_lv + 3: found.append(("buried hit", h["t"], f"{h['id']}: {f_pk - b_lv:+.1f} dB over the music"))
    if f_pk > v_pk + 2: found.append(("loud hit", h["t"], f"{h['id']}: {f_pk - v_pk:+.1f} dB over the voice's peaks"))

# sample peaks: the mix never within 1 dB of full scale (a sharp effect can be quiet on average and still clip)
mix_pk = np.abs(voice + bed + fx)
for a, b in runs(np.maximum.reduceat(mix_pk[: len(mix_pk) // HOP * HOP], np.arange(0, len(mix_pk) // HOP * HOP, HOP)) > 10 ** (-1 / 20), 0.0):
    near = [h["id"] for h in res["hits"] if h["t"] - 0.2 <= a <= h["t"] + 8]
    found.append(("clipping", a, f"the mix peaks within 1 dB of full scale ({', '.join(near) or 'no effect near'})"))

sos = signal.butter(2, [1000 / (SR / 2), 4000 / (SR / 2)], "bandpass", output="sos")
vb, bb = db(signal.sosfilt(sos, voice)), db(signal.sosfilt(sos, bed))
speech = vdb > max(np.percentile(vdb, 97) - 32, -55)
for k in range(0, len(vb) - 200, 100):
    s = speech[k:k + 200]
    if s.sum() < 40: continue
    m = 10 * np.log10(np.mean(10 ** (vb[k:k + 200][s] / 10))) - 10 * np.log10(np.mean(10 ** (bb[k:k + 200][s] / 10)))
    # the approved Nanda Devi and shaadi mixes never went under 14.8 dB here (25 Dec 2026)
    if m < 14: found.append(("masked words", k * 0.05, f"music only {m:.1f} dB under the voice"))

found.sort(key=lambda f: f[1])
gaps = [b - a for a, b in zip(times, times[1:])]
md = [f"# Sound check: {slug} ({mm(total)})", "", f"{len(ev)} sound events, one every {total / max(1, len(ev)):.0f} s on average; "
      f"longest gap {max(gaps):.0f} s.", "", "| Time | Problem | Detail |", "|---|---|---|"]
md += [f"| {mm(t)} | {kind} | {d} |" for kind, t, d in found] or ["| | none | |"]
(A / "sound-check.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md[2:3]))
for kind, t, d in found: print(f"  {mm(t):>7}  {kind:13s} {d}")
print(f"{len(found)} found -> {A / 'sound-check.md'}")
sys.exit(1 if found else 0)
