"""Builds the sound for a Jad Tak edit: the music bed, the sound effects and a levelled narration, as three separate stems.

With videos/<slug>/audio-cues.json (the audio plan) every cue is anchored to a script line (number plus a fragment of its
text) and timed from the narration's own waveform, so the same plan fits the scratch voice and the final voice:
  python make_music.py <slug> holds   [--voice X --lines Y]   narration with the plan's silences opened up, written to
                                                                videos/<slug>/voice/ (make_timeline.py uses it when present)
  python make_music.py <slug> preview [--voice X --lines Y]   a listening mix plus stems, resolved cues and measurements in
                                                                videos/<slug>/audio-preview/ (does not touch public/)
  python make_music.py <slug>                                  the edit: public/<slug>/music.mp3, sfx.mp3 and
                                                                narration-mix.mp3 from timeline.json, and marks the timeline
Music cues: "chapters" is the list of tracks. When every entry after the first has a "from" anchor, the music changes at
those lines (any number of cues); otherwise one track per script chapter. "ambience" loops a file from sfx/ between two
anchors ({"id", "file", "from", "to", "level_db", "under_speech_db", "fade_in", "fade_out"}) on the effects stem.
Without audio-cues.json the old behaviour stays: music-map.json, one track per chapter, levelled, crossfaded and ducked.
--voice and --lines default to the scratch narration (videos/<slug>/scratch/)."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from scipy import signal

R = Path(__file__).resolve().parent; LIB = R.parent / "music"; SFX = R.parent / "sfx"
SR, XF = 44100, 3.0                       # sample rate, chapter crossfade (s) of the old behaviour
TRACK_LUFS, GAP_DB, SPEECH_DB = -20, -6, -12   # each track levelled to -20 LUFS, then -6 dB in pauses, -12 dB under speech


def decode(p, ch):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="float32").reshape(-1, ch).copy()


def encode(x, path, rate="192k"):
    x = np.ascontiguousarray(x.astype("float32")); ch = 1 if x.ndim == 1 else x.shape[1]
    args = ["-c:a", "pcm_s16le"] if str(path).endswith(".wav") else ["-b:a", rate]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-i", "-", *args, str(path)],
                   input=x.tobytes(), check=True)


def loudness(x):
    """integrated loudness (LUFS), loudness range (LU) and true peak (dBTP), measured by ffmpeg's EBU R128 meter"""
    x = np.ascontiguousarray(x.astype("float32")); ch = 1 if x.ndim == 1 else x.shape[1]
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-i", "-",
                          "-af", "ebur128=peak=true", "-f", "null", "-"], input=x.tobytes(), capture_output=True).stderr.decode()
    s = err[err.rfind("Summary:"):]
    num = lambda key: float(re.search(key + r":\s+(-?[\d.]+|-inf)", s).group(1).replace("-inf", "-120"))
    return num("I"), num("LRA"), num("Peak")


def looped(a, n):
    """a, repeated with a 2 s crossfade until it is n samples long"""
    x = int(2 * SR); out = a.copy()
    while len(out) < n:
        ramp = np.linspace(0, 1, x, dtype="float32")[:, None]
        out = np.concatenate([out[:-x], out[-x:] * (1 - ramp) + a[:x] * ramp, a[x:]])
    return out[:n]


def main_v1(slug):
    V = R.parent / "videos" / slug; PUB = R / "public" / slug
    tl = json.loads((PUB / "timeline.json").read_text(encoding="utf-8"))
    tracks = json.loads((V / "music-map.json").read_text(encoding="utf-8"))["chapters"]
    lufs = json.loads((LIB / "_analysis.json").read_text(encoding="utf-8"))
    total = tl["total"] / tl["fps"]; n = int(total * SR)
    starts = [s["from"] / tl["fps"] for s in tl["shots"] if s.get("chapter")]
    assert len(starts) == len(tracks), f"{len(starts)} chapters, {len(tracks)} tracks in music-map.json"
    bed = np.zeros((n, 2), dtype="float32"); x = int(XF * SR)
    for k, (t0, name) in enumerate(zip(starts, tracks)):
        a = max(0, int(t0 * SR) - x // 2); b = n if k == len(starts) - 1 else min(n, int(starts[k + 1] * SR) + x // 2)
        seg = looped(decode(LIB / f"{name}.mp3", 2), b - a) * 10 ** ((TRACK_LUFS - lufs[f"{name}.mp3"]["lufs"]) / 20)
        env = np.ones(b - a, dtype="float32")
        if k: env[:x] = np.linspace(0, 1, x)
        else: env[:int(1.5 * SR)] = np.linspace(0, 1, int(1.5 * SR))
        tail = x if k < len(starts) - 1 else int(5 * SR)
        env[-tail:] *= np.linspace(1, 0, tail)
        bed[a:b] += seg * env[:, None]
    # ducking: speech detected from the narration's 50 ms loudness, smoothed (fast down, slow back up)
    voice = decode(PUB / "narration.mp3", 1)[:, 0]
    hop = int(0.05 * SR); m = len(voice) // hop
    rms = np.sqrt((voice[:m * hop].reshape(m, hop) ** 2).mean(1) + 1e-12)
    speech = (20 * np.log10(rms) > -45).astype("float32")
    g = np.empty(m, dtype="float32"); cur = 0.0
    for i, s in enumerate(speech):                    # attack about 0.15 s, release about 0.8 s
        cur += (s - cur) * (0.33 if s > cur else 0.06); g[i] = cur
    db = GAP_DB + (SPEECH_DB - GAP_DB) * g
    gain = np.interp(np.arange(n) / hop, np.arange(m), 10 ** (db / 20), right=10 ** (GAP_DB / 20)).astype("float32")
    bed *= gain[:, None]
    peak = np.abs(bed).max(); bed /= max(1.0, peak / 0.9)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-b:a", "160k",
                    str(PUB / "music.mp3")], input=bed.tobytes(), check=True)
    tl["music"] = True; (PUB / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"music.mp3: {total / 60:.1f} min, {len(tracks)} tracks:", ", ".join(tracks))


# ---------------------------------------------------------------------------------------------------------------------
# The audio plan (audio-cues.json)

HOP = 0.01                                           # analysis frame (s)


def frames_db(voice):
    h = int(HOP * SR); m = len(voice) // h
    return 10 * np.log10((voice[:m * h].reshape(m, h) ** 2).mean(1) + 1e-12)


class Lines:
    """where each script line is actually spoken: onset, offset and the voiced stretches between its commas"""

    def __init__(self, voice, rows, texts):
        self.texts = texts; db = frames_db(voice)
        self.thr = max(np.percentile(db, 97) - 32, -55)
        # quiet runs of at least 0.1 s, for snapping line boundaries to the real pause
        q = np.concatenate([[False], db <= self.thr, [False]]).astype(int); d = np.diff(q)
        runs = [(s * HOP, e * HOP) for s, e in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)) if e - s >= int(0.1 / HOP)]
        mids = np.array([(s + e) / 2 for s, e in runs]) if runs else np.zeros(0)
        rows = [dict(r) for r in rows]
        for k in range(1, len(rows)):
            # stamps that touch (a voice timed by matching pauses, like Sarvam's) may sit a little off the pause: use the nearest real one
            if abs(rows[k - 1]["end"] - rows[k]["start"]) < 0.05 and len(mids):
                j = int(np.argmin(np.abs(mids - rows[k]["start"])))
                if abs(mids[j] - rows[k]["start"]) < 0.6 and runs[j][0] > rows[k - 1]["start"]:
                    rows[k - 1]["end"], rows[k]["start"] = runs[j]
        self.rows = rows; self.db = db; self.info = {}
        for k, r in enumerate(rows):
            n = r["i"]; nxt = rows[k + 1]["start"] if k + 1 < len(rows) else len(voice) / SR
            prev = rows[k - 1]["end"] if k else 0.0                     # never reach back into the previous line's words
            a = max(0, int(max(r["start"] - 0.15, prev) / HOP)); b = min(len(db), int(min(r["end"] + 0.3, nxt) / HOP))
            on = np.flatnonzero(db[a:b] > self.thr)
            if not len(on): self.info[n] = {"on": r["start"], "off": r["end"], "segs": [(r["start"], r["end"])]}; continue
            v = a + on; segs = []; s0 = v[0]
            for p, q in zip(v, v[1:]):
                if q - p > int(0.12 / HOP): segs.append((s0 * HOP, (p + 1) * HOP)); s0 = q
            segs.append((s0 * HOP, (v[-1] + 1) * HOP))
            self.info[n] = {"on": v[0] * HOP, "off": (v[-1] + 1) * HOP, "segs": segs}

    def find(self, a):
        n, frag = a["line"], a.get("text")
        if frag and frag not in self.texts[n]:
            hits = [k for k, t in self.texts.items() if frag in t]
            if len(hits) != 1: raise SystemExit(f"anchor not found: line {n} '{frag}' (matches {hits})")
            n = hits[0]
        return n

    def parts(self, n):
        """voiced stretches split at the commas of the line: the detected stretches when they match the commas, else for each
        comma the quiet moment nearest where its share of the text would put it, else that estimate itself"""
        info, text = self.info[n], self.texts[n]
        pieces = [p for p in re.split(r"[,،]", text) if p.strip()]
        if len(info["segs"]) == len(pieces): return info["segs"], "waveform"
        w = np.cumsum([0] + [len(p) for p in pieces]) / sum(len(p) for p in pieces)
        on, off = info["on"], info["off"]; a, b = int(on / HOP), int(off / HOP)
        quiet = self.db[a:b] < self.thr; gaps, i = [], 0
        while i < len(quiet):
            if quiet[i]:
                j = i
                while j < len(quiet) and quiet[j]: j += 1
                if j - i >= int(0.05 / HOP): gaps.append(((a + i) * HOP, (a + j) * HOP))
                i = j
            else: i += 1
        cuts, how, prev = [], "waveform (nearest pause)", on
        sm = np.convolve(self.db, np.ones(5) / 5, "same")
        for k in range(1, len(pieces)):
            est = on + (off - on) * w[k]; lo, hi = max(prev + 0.08, est - 1.0), min(off - 0.05, est + 1.0)
            near = [g for g in gaps if g[0] >= prev and lo <= (g[0] + g[1]) / 2 <= hi]   # a long opened pause can sit well off the estimate
            if near: cut = min(near, key=lambda g: abs((g[0] + g[1]) / 2 - est))
            else:                                   # no clear pause: the quietest moment near the estimate (between words)
                i0, i1 = int(max(prev + 0.08, est - 0.3) / HOP), int(min(off - 0.05, est + 0.3) / HOP)
                t = (i0 + int(np.argmin(sm[i0:i1]))) * HOP if i1 > i0 else est
                cut = (t, t); how = "waveform (energy dip)"
            cuts.append(cut); prev = cut[1]
        edges = [on] + [x for c in cuts for x in c] + [off]
        return [(edges[2 * k], edges[2 * k + 1]) for k in range(len(pieces))], how

    def time(self, a):
        n = self.find(a); info = self.info[n]; at = a.get("at", "start"); how = "waveform"
        if at == "start": t = info["on"]
        elif at == "end": t = info["off"]
        else:
            kind, k = at.split(":"); segs, how = self.parts(n); k = int(k)
            if k >= len(segs): raise SystemExit(f"line {n} has {len(segs)} parts, cue asks for {at}")
            t = segs[k][0] if kind == "part" else segs[k][1]
        return t + a.get("offset", 0.0), n, how


def part_of(text, frag):
    """which comma-separated part of the line a fragment starts in"""
    i = text.find(frag)
    return len([p for p in re.split(r"[,،]", text[:i]) if p.strip()]) if i > 0 else 0


def starts_part(text, frag):
    """True when the fragment begins the line or follows a comma: the only places a hold can open a silence"""
    i = text.find(frag)
    return i <= 0 or not re.split(r"[,،]", text[:i])[-1].strip()


def apply_holds(voice, rows, texts, plan):
    """open each silence the plan asks for to at least its minimum, inside the existing pause; returns the new voice and
    line rows plus a report"""
    L = Lines(voice, rows, texts); order = [r["i"] for r in rows]; inserts = []; report = []
    for h in plan.get("holds", []):
        n = L.find(h); text = texts[n]; k = part_of(text, h["text"]) if h.get("text") else 0
        if h["where"] == "before" and h.get("text") and not starts_part(text, h["text"]):   # it would open the pause at the next comma instead
            raise SystemExit(f"hold on line {n}: '{h['text']}' starts mid-clause; anchor it on the line's start or on the words right after a comma")
        if h["where"] == "before" and k > 0:
            segs, how = L.parts(n); a, b = segs[k - 1][1], segs[k][0]
        elif h["where"] == "before":
            prev = order[order.index(n) - 1]; a, b, how = L.info[prev]["off"], L.info[n]["on"], "waveform"
        else:
            nxt = order[order.index(n) + 1]; a, b, how = L.info[n]["off"], L.info[nxt]["on"], "waveform"
        extra = max(0.0, h["min_gap"] - (b - a))
        if k > 0 and b - a < 0.04:                    # only a loudness dip, not a real pause: never cut a word open
            report.append((h, n, b - a, 0.0, "skipped: comma pause not found in the waveform")); continue
        if extra > 0: inserts.append(((a + b) / 2, extra))
        report.append((h, n, b - a, extra, how))
    inserts.sort(); pieces, last = [], 0
    for pos, extra in inserts:
        i = int(pos * SR); pieces += [voice[last:i], np.zeros(int(extra * SR), dtype="float32")]; last = i
    pieces.append(voice[last:]); new = np.concatenate(pieces)
    shift = lambda t: t + sum(e for p, e in inserts if p <= t)
    rows2 = [dict(r, start=round(shift(r["start"]), 3), end=round(shift(r["end"]), 3)) for r in rows]
    return new, rows2, report, sum(e for _, e in inserts), shift


def limit(x, ceiling_db):
    """a gentle peak limiter (mono or stereo, linked): 5 ms look-ahead, 80 ms release, only touches the loudest peaks"""
    from scipy.ndimage import maximum_filter1d
    c = 10 ** (ceiling_db / 20); la = int(0.005 * SR)
    pk = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    need = np.minimum(1.0, c / (maximum_filter1d(pk, 2 * la + 1) + 1e-9))
    h = int(0.001 * SR); m = len(need) // h
    g = smoothed(need[:m * h].reshape(m, h).min(1), 1.0, 1.0)   # per-ms minimum
    rel = 1 - np.exp(-1 / 80.0); cur = 1.0; out = np.empty(m)
    for i, v in enumerate(g):
        cur = v if v < cur else cur + (v - cur) * rel; out[i] = cur
    gain = np.interp(np.arange(len(x)) / h, np.arange(m), out).astype("float32")
    return (x * (gain[:, None] if x.ndim == 2 else gain)).astype("float32")


def smoothed(target, up, down):
    """one-pole smoothing per frame, separate coefficients when rising and falling"""
    out = np.empty_like(target); cur = target[0]
    for i, s in enumerate(target):
        cur += (s - cur) * (up if s > cur else down); out[i] = cur
    return out


def fit_track(name, offset, need):
    """the track from offset, long enough for the chapter: when it is too short, loop from a point before its ending back to
    the most similar moment after its opening (1.5 s crossfade), so the loop never plays the track's ending"""
    a = decode(LIB / f"{name}.mp3", 2)[int(offset * SR):]
    if len(a) >= need: return a[:need], None
    mono = a.mean(1); h = int(0.25 * SR); m = len(mono) // h
    fr = mono[:m * h].reshape(m, h)
    spec = np.log1p(np.abs(np.fft.rfft(fr * np.hanning(h), axis=1))[:, :int(5000 / (SR / h))])
    bands = np.stack([b.mean(1) for b in np.array_split(spec, 24, axis=1)], 1)
    lev = 10 * np.log10((fr ** 2).mean(1) + 1e-12); body = np.median(lev[lev > lev.max() - 40])
    ends = [i for i in range(int(m * 0.55), int(m * 0.9)) if lev[i] > body - 6]
    starts = [i for i in range(max(4, int(m * 0.08)), int(m * 0.45)) if lev[i] > body - 6]
    best = min(((np.abs(bands[i - 3:i + 1] - bands[j - 3:j + 1]).mean() + 0.05 * abs(lev[i] - lev[j]), i, j)
                for i in ends for j in starts), default=None)
    if best is None: return looped(a, need), "plain loop"
    _, e, s = best; e, s = e * h, s * h; x = int(1.5 * SR); out = a[:e]
    while len(out) < need:
        ramp = np.sin(np.linspace(0, np.pi / 2, x, dtype="float32"))[:, None]
        out = np.concatenate([out[:-x], out[-x:] * np.cos(np.linspace(0, np.pi / 2, x, dtype="float32"))[:, None] + a[s - x:s] * ramp, a[s:e]])
    return out[:need], f"loops {e / SR:.1f} s -> {s / SR:.1f} s"


def leveller(seg, above_db, ratio):
    """tames the track's own swells: above its median + above_db the level is pulled down by the ratio, slowly"""
    h = int(0.05 * SR); m = len(seg) // h
    if m < 4: return seg
    db = 10 * np.log10((seg[:m * h].mean(1).reshape(m, h) ** 2).mean(1) + 1e-12)
    env = smoothed(db, 0.08, 0.02)
    over = np.maximum(0, env - (np.median(env[env > env.max() - 40]) + above_db))
    gdb = smoothed(-over * (1 - 1 / ratio), 0.02, 0.05)
    g = np.interp(np.arange(len(seg)) / h, np.arange(m), 10 ** (gdb / 20)).astype("float32")
    return seg * g[:, None]


def zero_phase(sos, x):
    """a filter run forwards and backwards (no phase shift, so the filtered part can be subtracted cleanly), channel by channel"""
    return np.stack([signal.sosfiltfilt(sos, x[:, c]).astype("float32") for c in range(x.shape[1])], 1)


def ramp_curve(n, segments):
    """a gain curve in dB from (t0, t1, db0, db1) pieces applied in order; each piece holds its end value afterwards"""
    g = np.zeros(n, dtype="float32")
    for t0, t1, d0, d1 in segments:
        a, b = int(t0 * SR), max(int(t0 * SR) + 1, int(t1 * SR))
        a, b = max(0, min(n, a)), max(0, min(n, b))
        if b > a: g[a:b] += np.linspace(d0, d1, b - a)
        g[b:] += d1
    return g


def build(slug, voice, rows, plan, tail):
    """voice (mono, at its own level) and line rows -> levelled voice, music bed, sfx stem, resolved cues"""
    V = R.parent / "videos" / slug
    lines = json.loads((V / "script.json").read_text(encoding="utf-8"))["lines"]
    texts = {n: l.get("say", l["text"]) for n, l in enumerate(lines, 1)}   # anchors are written in the spoken (Devanagari) text
    mix = plan["mix"]; lufs = json.loads((LIB / "_analysis.json").read_text(encoding="utf-8"))
    vi, _, vtp = loudness(np.stack([voice, voice], 1)); vg = mix["voice_lufs"] - vi   # mono voice plays in both speakers
    voice = limit(voice * 10 ** (vg / 20), mix["voice_true_peak"] - 0.5)   # sample ceiling under the true-peak target
    L = Lines(voice, rows, texts)
    n = len(voice) + int(tail * SR); total = n / SR; voice = np.pad(voice, (0, n - len(voice)))
    resolved = []

    def T(a, label):
        t, line, how = L.time(a); resolved.append((label, line, a.get("at", "start"), t, how)); return t

    # music bed: one track per cue. When every cue after the first has a "from" anchor, the music changes at those lines (any
    # number of cues: a new tune for each turn of the story); otherwise one track per chapter, from its chapter card to the next
    if len(plan["chapters"]) > 1 and all("from" in ch for ch in plan["chapters"][1:]):
        ch_lines = [1] + [L.find(ch["from"]) for ch in plan["chapters"][1:]]
        t_ch = [0.0] + [T(ch["from"], f"bed {k + 2} from") for k, ch in enumerate(plan["chapters"][1:])] + [total]
        assert all(a < b for a, b in zip(t_ch, t_ch[1:])), "music cues must be in script order"
    else:
        ch_lines = [k for k, l in enumerate(lines, 1) if "chapter" in l]
        assert len(ch_lines) == len(plan["chapters"]), f"{len(ch_lines)} chapters in the script, {len(plan['chapters'])} in the plan"
        t_ch = [L.info[k]["on"] for k in ch_lines] + [total]
    bed = np.zeros((n, 2), dtype="float32"); loops = {}
    xin, xout, lead = mix["xfade_in"], mix["xfade_out"], mix["in_lead"]
    for k, ch in enumerate(plan["chapters"]):
        t0 = 0.0 if k == 0 else t_ch[k] - lead
        t1 = total if k == len(plan["chapters"]) - 1 else t_ch[k + 1] + mix["out_overrun"]
        a, b = int(t0 * SR), min(n, int(t1 * SR))
        seg, how = fit_track(ch["track"], ch.get("offset", 0.0), b - a)
        if how: loops[ch["track"]] = how
        seg = seg * 10 ** ((mix["track_lufs"] + ch.get("trim_db", 0.0) - lufs[f"{ch['track']}.mp3"]["lufs"]) / 20)
        seg = leveller(seg, mix["leveller_above_db"], mix["leveller_ratio"])
        env = np.ones(b - a, dtype="float32"); fi = int((mix["open_fade"] if k == 0 else xin) * SR)
        env[:fi] = np.sin(np.linspace(0, np.pi / 2, fi)) ** 2
        fo = int((mix["end_fade"] if k == len(plan["chapters"]) - 1 else xout) * SR)
        env[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2
        bed[a:b] += seg * env[:, None]
        resolved.append((f"bed {k + 1}: {ch['track']}", ch_lines[k], "cue" if "from" in ch else "chapter card", t0, how or "fits"))

    # sections and silences (gain automation on the bed, over the track's continuous playback)
    autom, lp = [], np.zeros(n, dtype="float32")
    for c in plan.get("reduce", []):
        a0, b0 = T(c["from"], c["id"] + " from"), T(c["to"], c["id"] + " to")
        autom += [(a0, a0 + c["fade_in"], 0, c["db"]), (b0, b0 + c["fade_out"], 0, -c["db"])]
        if c.get("lowpass"):
            w = ramp_curve(n, [(a0, a0 + c["fade_in"], 0, 1), (b0, b0 + c["fade_out"], 0, -1)])
            lp = np.maximum(lp, np.clip(w, 0, 1)); lp_hz = c["lowpass"]
    mute = np.ones(n, dtype="float32")
    for c in plan.get("silences", []):
        out = T(c["out"], c["id"] + " music out"); back = T(c["back"], c["id"] + " music back")
        a, b = max(0, int((out - c["out_fade"]) * SR)), int(out * SR)
        assert back > out, f"{c['id']}: music comes back before it goes out"
        mute[a:b] = np.minimum(mute[a:b], np.cos(np.linspace(0, np.pi / 2, b - a)) ** 2)
        c0, c1 = int(back * SR), int((back + c["back_fade"]) * SR)
        mute[b:c0] = 0
        mute[c0:c1] = np.minimum(mute[c0:c1], np.sin(np.linspace(0, np.pi / 2, c1 - c0)) ** 2)
    if lp.any():
        low = zero_phase(signal.butter(2, lp_hz / (SR / 2), output="sos"), bed)
        bed = bed * (1 - lp[:, None]) + low * lp[:, None]
    bed *= (10 ** (ramp_curve(n, autom) / 20) * mute)[:, None]

    # ducking from the levelled voice, then a presence dip (1-4 kHz) under speech so words stay clear
    db = frames_db(voice); m = len(db)
    speech = (db > L.thr).astype("float32")
    g = smoothed(speech, HOP / mix["duck_attack"], HOP / mix["duck_release"])
    duck = mix["gap_db"] + (mix["speech_db"] - mix["gap_db"]) * g
    t = np.arange(n) / SR / HOP
    bed *= np.interp(t, np.arange(m), 10 ** (duck / 20), right=10 ** (mix["gap_db"] / 20)).astype("float32")[:, None]
    band = zero_phase(signal.butter(2, [1000 / (SR / 2), 4000 / (SR / 2)], "bandpass", output="sos"), bed)
    dip = (1 - 10 ** (mix["presence_dip_db"] / 20)) * np.interp(t, np.arange(m), g, right=0).astype("float32")
    bed = limit((bed - band * dip[:, None]).astype("float32"), mix["music_ceiling"])   # the bed never peaks into the voice
    if mix.get("min_margin_db"):
        # a guard (25 Dec 2026, from check_sound.py): over any 2 s of speech the bed stays min_margin_db under the voice in the
        # 1-4 kHz band, so a busy stretch of one track is pulled down there and the music keeps its level everywhere else
        sos = signal.butter(2, [1000 / (SR / 2), 4000 / (SR / 2)], "bandpass", output="sos")
        ve, be = (10 ** (frames_db(signal.sosfilt(sos, x).astype("float32")) / 10) for x in (voice, bed.mean(1)))   # as measure() and check_sound.py hear it
        k = min(len(ve), len(speech)); ve, be, sp = ve[:k], be[:k], speech[:k]
        box = np.ones(int(2.0 / HOP)) / int(2.0 / HOP); dens = np.convolve(sp, box, "same")
        margin = 10 * np.log10(np.convolve(ve * sp, box, "same") + 1e-12) - 10 * np.log10(np.convolve(be * sp, box, "same") + 1e-12)
        extra = np.where(dens > 0.2, np.minimum(0.0, margin - mix["min_margin_db"]), 0.0)
        extra = smoothed(extra, HOP / 0.8, HOP / 0.3)                 # in over 0.3 s, back over 0.8 s
        bed *= np.interp(np.arange(n) / SR / HOP, np.arange(k), 10 ** (extra / 20), right=1.0).astype("float32")[:, None]

    # sound effects: their own stem, never ducked
    fx = np.zeros((n, 2), dtype="float32"); hits_log = []
    sp_at = lambda tt: float(np.interp(tt / HOP, np.arange(m), g))
    for c in plan.get("sfx", []):
        if not c.get("enabled", True): continue
        times = [T(a, f"{c['id']} hit") for a in c.get("hits", [])]
        if "every" in c:
            e = c["every"]; t0, t1 = T(e["from"], c["id"] + " from"), T(e["to"], c["id"] + " to")
            r = np.random.default_rng(len(c["id"])); tt = t0
            while tt <= t1: times.append(tt); tt += e["interval"] + r.uniform(-e["jitter"], e["jitter"])
        files = c["files"]; times.sort()
        times = [tt for k, tt in enumerate(times) if k == 0 or tt - times[k - 1] > 0.15]   # two hits never closer than 0.15 s
        for j, tt in enumerate(times):
            smp = decode(SFX / files[j % len(files)], 2)
            lev = c["level_db"] + c.get("under_speech_db", 0.0) * sp_at(tt)
            if c.get("fade_last") and j >= len(times) - c["fade_last"]: lev -= 2.0 * (j - (len(times) - c["fade_last"]) + 1)
            pan = c.get("pan", 0.0); lr = np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * np.sqrt(2)
            a = int(tt * SR); b = min(n, a + len(smp))
            if c.get("fade_out"):
                fo = min(len(smp), int(c["fade_out"] * SR)); smp[-fo:] *= np.linspace(1, 0, fo)[:, None]   # a file shorter than its fade fades whole
            fx[a:b] += smp[:b - a] * 10 ** (lev / 20) * lr
            hits_log.append((c["id"], round(tt, 2), round(lev, 1)))
    # ambience: a looped sound under a stretch of the story (wind, snowstorm, fire, a crowd), on the effects stem, dipped under speech
    for c in plan.get("ambience", []):
        if not c.get("enabled", True): continue
        t0, t1 = T(c["from"], c["id"] + " from"), T(c["to"], c["id"] + " to")
        a, b = int(t0 * SR), min(n, int(t1 * SR))
        if b - a < int(1.0 * SR): continue
        seg = looped(decode(SFX / c["file"], 2), b - a); env = np.ones(b - a, dtype="float32")
        fi, fo = min(int(c.get("fade_in", 2.0) * SR), (b - a) // 2), min(int(c.get("fade_out", 3.0) * SR), (b - a) // 2)
        env[:fi] = np.sin(np.linspace(0, np.pi / 2, fi)) ** 2; env[len(env) - fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2
        sp = np.interp(np.arange(a, b) / SR / HOP, np.arange(m), g).astype("float32")
        lev = c["level_db"] + c.get("under_speech_db", -6.0) * sp
        fx[a:b] += seg * (env * 10 ** (lev / 20))[:, None]
        hits_log.append((c["id"], round(t0, 2), c["level_db"]))
    return voice, bed, fx, resolved, loops, hits_log, (vi, vg)


def measure(voice, bed, fx, chapters_t):
    """loudness of the stems and the mix, and per chapter how far the bed sits under the voice in the 1-4 kHz band"""
    mixd = voice[:, None] + bed + fx
    q = {"mix": dict(zip(["lufs", "lra", "true_peak"], loudness(mixd))),
         "voice": dict(zip(["lufs", "lra", "true_peak"], loudness(np.stack([voice, voice], 1)))),
         "music": dict(zip(["lufs", "lra", "true_peak"], loudness(bed)))}
    sos = signal.butter(2, [1000 / (SR / 2), 4000 / (SR / 2)], "bandpass", output="sos")
    vb, bb = signal.sosfilt(sos, voice), signal.sosfilt(sos, bed.mean(1))
    db = frames_db(voice); thr = max(np.percentile(db, 97) - 32, -55); h = int(HOP * SR)
    sp = np.repeat(db > thr, h); sp = np.pad(sp, (0, len(voice) - len(sp)))
    rows = []
    for k in range(len(chapters_t) - 1):
        a, b = int(chapters_t[k] * SR), int(chapters_t[k + 1] * SR); s = sp[a:b]
        ev = 10 * np.log10(np.mean(vb[a:b][s] ** 2) + 1e-12); eb = 10 * np.log10(np.mean(bb[a:b][s] ** 2) + 1e-12)
        eg = 10 * np.log10(np.mean(bed[a:b][~s] ** 2) + 1e-12); evv = 10 * np.log10(np.mean(voice[a:b][s] ** 2) + 1e-12)
        rows.append({"chapter": k + 1, "speech_band_margin_db": round(float(ev - eb), 1), "bed_in_pauses_below_voice_db": round(float(evv - eg), 1)})
    q["chapters"] = rows
    return mixd, q


def args_of(argv):
    out = {}
    for k in ("--voice", "--lines"):
        if k in argv: out[k[2:]] = Path(argv[argv.index(k) + 1])
    return out


def cues_main(slug, mode, argv):
    V = R.parent / "videos" / slug; PUB = R / "public" / slug
    plan = json.loads((V / "audio-cues.json").read_text(encoding="utf-8"))
    lines = json.loads((V / "script.json").read_text(encoding="utf-8"))["lines"]
    texts = {n: l.get("say", l["text"]) for n, l in enumerate(lines, 1)}   # anchors are written in the spoken (Devanagari) text
    a = args_of(argv)
    alt = [int(k) for k in argv[argv.index("--alt") + 1].split(",")] if "--alt" in argv else []
    for k in alt: plan["chapters"][k - 1].update(plan["chapters"][k - 1]["alt"])   # audition a chapter's alternate track
    if mode in ("holds", "preview"):
        voice = decode(a.get("voice", V / "scratch/scratch-narration.mp3"), 1)[:, 0]
        rows = json.loads(a.get("lines", V / "scratch/scratch-narration-lines.json").read_text(encoding="utf-8"))
        assert len(rows) == len(lines), f"{len(rows)} timed lines, {len(lines)} script lines"
        voice, rows, report, added, shift = apply_holds(voice, rows, texts, plan)
        hold_md = ["| Line | Where | Fragment | Pause found | Added | Found by |", "|---|---|---|---|---|---|"]
        for h, n, gap, extra, how in report:
            hold_md.append(f"| {n} | {h['where']} | {h.get('text', '')} | {gap:.2f} s | {extra:.2f} s | {how} |")
        if mode == "holds":
            (V / "voice").mkdir(exist_ok=True)
            encode(voice, V / "voice/narration-held.mp3")
            (V / "voice/narration-held-lines.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
            (V / "voice/holds.md").write_text("\n".join(hold_md) + "\n", encoding="utf-8")
            srt = a["lines"].parent / f"{slug}.srt" if "lines" in a else None   # the voice's subtitles, moved by the same silences
            if srt and srt.exists():
                def moved(m):
                    t = shift(int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) + int(m[4]) / 1000)
                    return "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, int(t % 60), round(t % 1 * 1000) % 1000)
                (V / f"voice/{slug}-held.srt").write_text(re.sub(r"(\d\d):(\d\d):(\d\d),(\d\d\d)", moved, srt.read_text(encoding="utf-8")), encoding="utf-8")
            print(f"voice/narration-held.mp3: {len(voice) / SR / 60:.2f} min (+{added:.1f} s of silence)"); return
        out = V / ("audio-preview" + ("-alt-" + "-".join(map(str, alt)) if alt else "")); out.mkdir(exist_ok=True)
        tail = plan["mix"]["tail"]
    else:
        tl = json.loads((PUB / "timeline.json").read_text(encoding="utf-8")); fps = tl["fps"]
        voice = decode(PUB / "narration.mp3", 1)[:, 0]
        # per-line times of the narration make_timeline.py copied (a shot can cover several lines, so not the shots)
        held = V / "voice/narration-held-lines.json"
        rows = json.loads((held if held.exists() else V / "scratch/scratch-narration-lines.json").read_text(encoding="utf-8"))
        assert len(rows) == len(lines), f"{len(rows)} timed lines, {len(lines)} script lines"
        tail = max(0.0, tl["total"] / fps - len(voice) / SR); hold_md = []
    voice, bed, fx, resolved, loops, hits, (vi, vg) = build(slug, voice, rows, plan, tail)
    if mode == "preview":
        L = Lines(voice, rows, texts)
        ch_t = [L.info[k]["on"] for k, l in enumerate(lines, 1) if "chapter" in l] + [len(voice) / SR]
        mixd, q = measure(voice, bed, fx, ch_t)
        q["voice_in"] = {"lufs": round(vi, 1), "gain_db": round(vg, 1)}; q["loops"] = loops
        encode(mixd, out / "preview-mix.mp3"); encode(voice, out / "voice.mp3"); encode(bed, out / "music.mp3"); encode(fx, out / "sfx.mp3")
        (out / "qc.json").write_text(json.dumps(q, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
        (out / "lines-held.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        md = [f"# Resolved cues ({len(voice) / SR / 60:.2f} min)", "", "## Holds (silence opened in the narration)", "", *hold_md,
              "", "## Cues", "", "| Cue | Line | Anchor | Time | Found by |", "|---|---|---|---|---|"]
        for label, line, at, tt, how in sorted(resolved, key=lambda r: r[3]):
            md.append(f"| {label} | {line} | {at} | {int(tt // 60)}:{tt % 60:05.2f} | {how} |")
        md += ["", "## Effect hits", "", "| Cue | Time | Level (dBFS peak) |", "|---|---|---|"]
        md += [f"| {c} | {int(tt // 60)}:{tt % 60:05.2f} | {lv} |" for c, tt, lv in hits]
        (out / "cues-resolved.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        (out / "cues-resolved.json").write_text(json.dumps({"cues": [dict(zip(["label", "line", "at", "t", "how"], r)) for r in resolved],
                                                           "hits": [dict(zip(["id", "t", "level_db"], h)) for h in hits]},
                                                          ensure_ascii=False, indent=1, default=float), encoding="utf-8")   # for check_sound.py
        # 14-second listening clips around every silence, reduction, effect and chapter change, for the human audition
        clips = out / "clips"; clips.mkdir(exist_ok=True); seen = set()
        for label, line, at, tt, how in resolved:
            if not (label.startswith("bed") or label.endswith((" music out", " from", " hit"))) or label.startswith("X1 to"): continue
            name = re.sub(r"[^A-Za-z0-9]+", "-", f"{int(tt // 60):02d}m{int(tt % 60):02d}s {label}").strip("-")[:48]
            if name.split("-", 1)[1] in seen: continue
            seen.add(name.split("-", 1)[1]); a0 = max(0, int((tt - 7) * SR))
            encode(mixd[a0:a0 + 14 * SR], clips / f"{name}.mp3", "160k")
        print(json.dumps(q, ensure_ascii=False, indent=1, default=float)); return
    encode(bed, PUB / "music.mp3"); encode(fx, PUB / "sfx.mp3"); encode(np.stack([voice, voice], 1)[:len(voice) - int(tail * SR)], PUB / "narration-mix.mp3")   # stereo: Remotion plays a mono file 3 dB lower
    tl["music"] = True; tl["sfx"] = True; tl["voice"] = "narration-mix.mp3"
    (PUB / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"music.mp3, sfx.mp3, narration-mix.mp3: {len(voice) / SR / 60:.1f} min; loops: {loops or 'none'}")


def main():
    slug = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "edit"
    if (R.parent / "videos" / slug / "audio-cues.json").exists(): cues_main(slug, mode, sys.argv)
    else: main_v1(slug)


if __name__ == "__main__": main()
