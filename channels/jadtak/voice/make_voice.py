"""Jad Tak's narration in Sarvam (PAID, billed per character: Rs 20 per 10,000 characters on bulbul:v4-flash, the voice since
25 Dec 2026, Rs 30 on bulbul:v3, so a 12,000-character script costs about Rs 24 a take). The channel's own voice tool: it shares no voice, settings or files with Decoding Vyapaar.

    python make_voice.py <slug>                 the whole script, one request per line, with the pause after each line set by
                                                its beat (voice.json "pauses") -> videos/<slug>/voice/sarvam-narration.mp3,
                                                sarvam-lines.json (the scratch format: one row per script line) and <slug>.srt
    python make_voice.py <slug> --chunks        the older way: a few lines per request, line ends guessed from the pauses
                                                (it put pauses inside sentences and missed line ends; kept only for comparison)
A line's "say" (Devanagari, what the narrator reads) is used when present; "text" (what is shown) goes to the subtitles.
After a take, check it: videos/<slug>/tools-local/asr_check.py then asr_compare.py (free, local) list every dropped or
misread word and every pause in the wrong place, before any music or render.
    python make_voice.py <slug> --sample        the first lines of the script in each candidate speaker (a few rupees),
                                                -> videos/<slug>/voice/samples/, to choose the channel voice by ear

The voice is set in voice.json next to this file. The script is read in chunks of a few lines (a sentence keeps the tone of
the one before it); a chunk never crosses a chapter. Every chunk is cached in voice/chunks/ under a hash of its text and
voice, so a rerun after a failure, or after editing a few lines, only pays for the chunks that changed. Sarvam returns no
word times, so each line's end is found by matching the line lengths to the pauses in its chunk. The planned silences
(audio-cues.json) are opened afterwards by `remotion/make_music.py <slug> holds`.
Needs ffmpeg and the standard library. The key is read from tools/.secrets/sarvam_key.txt and sent only to api.sarvam.ai."""
import base64, difflib, hashlib, itertools, json, re, subprocess, sys, unicodedata, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
CHUNK_CHARS = 800                     # characters per request; shorter keeps the line matching reliable
GAP, CHAPTER_GAP = 0.6, 1.2           # seconds between chunks (a chunk ends on a sentence); before a chapter
POLISH = "highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-21dB:ratio=2.5:attack=8:release=120:makeup=2"


def ff(*args, **kw):
    return subprocess.run(["ffmpeg", "-hide_banner", "-y", *args], capture_output=True, **kw)


def duration(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


def speak(text, cfg):
    key = (ROOT / "tools/.secrets/sarvam_key.txt").read_text(encoding="utf-8").strip()
    payload = {"text": text, "target_language_code": "hi-IN", "language_code": "hi-IN", **cfg}   # v3 reads the first, v4-flash the second
    req = urllib.request.Request("https://api.sarvam.ai/text-to-speech", json.dumps(payload).encode(),
                                 {"Content-Type": "application/json", "api-subscription-key": key})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=240).read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Sarvam refused the request ({e.code}): {e.read()[:300].decode('utf-8', 'replace')}")
    return b"".join(base64.b64decode(a) for a in r["audios"])


def level(wav, target=-21.0):
    """one chunk to a fixed mean volume (in place), so every chunk sits at the same loudness"""
    err = ff("-i", str(wav), "-af", "volumedetect", "-f", "null", "-", text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+) dB", err)
    if not m: return
    out = wav.with_suffix(".lv.wav")
    ff("-i", str(wav), "-af", f"volume={max(-12.0, min(12.0, target - float(m.group(1)))):.1f}dB", "-ar", "24000", "-ac", "1", str(out))
    if out.exists() and out.stat().st_size > 1000: out.replace(wav)


def silences(wav):
    """[(start, end)] of pauses of at least 0.15 s"""
    err = ff("-i", str(wav), "-af", "silencedetect=noise=-35dB:d=0.15", "-f", "null", "-", text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(s, e))


def boundaries(lines, total, sil):
    """where each line ends inside one chunk: the pauses that best fit the lines' relative lengths (dynamic programming)"""
    n = len(lines)
    if n == 1: return [total]
    w = [max(1, len(re.sub(r"\s", "", l))) for l in lines]
    want = [sum(w[:i + 1]) / sum(w) * total for i in range(n - 1)]
    cand = [(a + b) / 2 for a, b in sil if a > 0.3 and b < total - 0.1]
    if len(cand) < n - 1: return want + [total]
    INF = 1e9
    best = [[INF] * len(cand) for _ in range(n - 1)]; prev = [[-1] * len(cand) for _ in range(n - 1)]
    for j, c in enumerate(cand): best[0][j] = abs(c - want[0])
    for i in range(1, n - 1):
        for j, c in enumerate(cand):
            for k in range(j):
                v = best[i - 1][k] + abs(c - want[i])
                if v < best[i][j]: best[i][j], prev[i][j] = v, k
    j = min(range(len(cand)), key=lambda j: best[n - 2][j]); out = []
    for i in range(n - 2, -1, -1): out.append(cand[j]); j = prev[i][j]
    out = out[::-1]
    tol = max(0.8, 0.08 * total)                  # a pause far from where the lengths say is a comma or a breath, not a line end
    out = [c if abs(c - w_) <= tol else w_ for c, w_ in zip(out, want)]
    for i in range(1, len(out)): out[i] = max(out[i], out[i - 1] + 0.3)
    return out + [total]


def srt_time(x):
    return "%02d:%02d:%02d,%03d" % (int(x // 3600), int(x % 3600 // 60), int(x % 60), round((x % 1) * 1000) % 1000)


def chunk_wav(cache, text, cfg, take=0):
    """the chunk's audio, from the cache when this exact text and voice were already paid for (take > 0: a fresh re-read)"""
    h = hashlib.sha1(json.dumps([text, cfg] + ([take] if take else []), ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]
    wav = cache / f"{h}.wav"
    if not wav.exists():
        raw = cache / f"{h}.raw.wav"; raw.write_bytes(speak(text, cfg)); level(raw); raw.replace(wav)
    return wav


def sample(V, lines, conf):
    out = V / "voice/samples"; out.mkdir(parents=True, exist_ok=True)
    text = " ".join(l.get("say", l["text"]) for l in lines[:7])
    print(f"{len(text)} characters x {len(conf['candidates'])} speakers (about Rs {len(text) * len(conf['candidates']) * 30 / 10000:.0f})")
    for sp in conf["candidates"]:
        cfg = {**conf["voice"], "speaker": sp}
        wav = chunk_wav(out, text, cfg)
        ff("-i", str(wav), "-c:a", "libmp3lame", "-q:a", "2", str(out / f"{sp}.mp3")); print(" ", out / f"{sp}.mp3")


def trimmed(wav):
    """the line's audio with Sarvam's own lead-in and tail silence cut to 40 ms, so the pause after it is exactly the one planned"""
    out = wav.with_suffix(".trim.wav")
    if not out.exists():
        cut = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04"
        ff("-i", str(wav), "-af", f"{cut},areverse,{cut},areverse", "-ar", "24000", "-ac", "1", str(out))
    return out


def pause_after(lines, i, P):
    """seconds of silence after line i, from its beat: tension runs on, reveals and payoffs get room to land"""
    l = lines[i]; said = l.get("say", l["text"]).rstrip()
    if l.get("cont"):                                          # a sentence inside a longer line: a breath, longer after a question
        p = P["inner_question"] if said.endswith("?") else P["inner_escalation"] if l.get("beat") == "escalation" else P["inner"]
    elif said.endswith(","): p = P["comma"]
    else:
        p = P["beat"].get(l.get("beat", ""), P["default"])
        if said.endswith("?"): p = max(p, P["question_min"])
    if i + 1 < len(lines) and lines[i + 1].get("chapter"): p += P["before_chapter"]
    for o in P.get("overrides", []):
        if o["line"] == i + 1: p = o["after"]
    return p


_WHISPER = []


def heard(wav):
    """what Whisper (free, local) hears in one line's audio; cached next to the audio"""
    txt = wav.with_suffix(".heard.txt")
    if txt.exists(): return txt.read_text(encoding="utf-8")
    if not _WHISPER:
        from faster_whisper import WhisperModel
        _WHISPER.append(WhisperModel("large-v3-turbo", device="cpu", compute_type="int8"))
    import numpy as np
    # half a second of silence on both sides: Whisper mishears a clip that starts and ends on a word
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-af", "adelay=500,apad=pad_dur=0.5", "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    segs, _ = _WHISPER[0].transcribe(np.frombuffer(pcm, np.float32), language="hi", beam_size=5, condition_on_previous_text=False)
    out = " ".join(x.text.strip() for x in segs); txt.write_text(out, encoding="utf-8")
    return out


def skeleton(w):
    w = unicodedata.normalize("NFC", w).replace("़", "")    # nukta: ज़ = ज
    w = re.sub(r"[^\wऀ-ॿ]", "", w)
    w = re.sub(r"[ािीुूृेैोौंँः्ॉॅ]", "", w).lower()          # consonants only: Whisper's vowel spellings vary
    # and so does aspiration: it writes डेढ़ as डेड़, लाख as लाक, सात as साथ (25 Dec 2026)
    return w.translate(str.maketrans("खघछझठढथधफभ", "कगचजटडतदपब"))


NUMBER_WORDS = {skeleton(w) for w in """एक दो तीन चार पाँच छह छः सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस
छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस
चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ
तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी
इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे
निन्यानवे सौ हज़ार लाख करोड़ डेढ़ ढाई साढ़े सवा पौने""".split()}   # Hindi number words, 1-99 and the multipliers


def missing_words(said, got):
    """script words with no match in what was heard; a line fails on 2+ missing in a row or under 85% heard"""
    # numbers are left out: Whisper writes "1967" as words or digits as it likes, so they can't be compared
    # number words ("अठारह सौ तिरसठ") are left out too when Whisper wrote digits ("1863"): a year is three or four words
    nums = re.search(r"\d", got)
    keep = [w for w in said.split() if skeleton(w) and not re.search(r"\d", w) and not (nums and skeleton(w) in NUMBER_WORDS)]
    a = [skeleton(w) for w in keep]; b = [skeleton(w) for w in got.split() if skeleton(w) and not re.search(r"\d", w)]
    words = keep; hit = set()
    for tag, a0, a1, b0, b1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal": hit.update(range(a0, a1))
        elif tag == "replace":
            hit.update(k for k in range(a0, a1) if max(difflib.SequenceMatcher(None, a[k], b[j]).ratio() for j in range(b0, b1)) >= 0.6)
    miss = [k for k in range(len(a)) if k not in hit]
    run = max((len(list(g)) for _, g in itertools.groupby(enumerate(miss), lambda x: x[1] - x[0])), default=0)
    ok = run < 2 and (len(miss) < 2 or len(hit) >= 0.85 * len(a))      # one misheard word (often a name) is not a fail
    # English names ("Be Here Now") come back in Latin letters: as many missing words as Latin words heard are covered
    latin = len(re.findall(r"[A-Za-z]+", got))
    # numbers said as words ("चालीस हज़ार") come back as digits ("40,000"): each number heard covers up to two words
    latin += 2 * len(re.findall(r"\d[\d,]*", got))
    if not ok and latin and len(miss) <= latin + 1: ok = True       # plus one misheard word next to it
    return ok, [words[k] for k in miss]


def by_line(V, slug, lines, conf):
    """every line read on its own (no guessing where a line ends), with a planned pause after it"""
    P, base = conf["pauses"], conf["voice"]
    chars = sum(len(l.get("say", l["text"])) for l in lines)
    rate = 20 if "v4" in base.get("model", "") else 30              # rupees per 10,000 characters (v4-flash is cheaper)
    print(f"{len(lines)} lines, {chars} characters (about Rs {chars * rate / 10000:.0f} a take); voice {base}", flush=True)
    vd = V / "voice"; cache = vd / "chunks"; cache.mkdir(parents=True, exist_ok=True)
    check = "--no-check" not in sys.argv; failed = []
    parts, rows, t = [], [], 0.0
    for i, l in enumerate(lines):
        cfg = {**base, "pace": P["pace"].get(l.get("beat", ""), base["pace"])}; said = l.get("say", l["text"])
        # read the line, listen to it, and re-read it (up to twice more) if words were dropped or garbled
        best = None
        for take in range(3 if check else 1):
            wav = trimmed(chunk_wav(cache, said, cfg, take))
            ok, miss = missing_words(said, heard(wav)) if check else (True, [])
            if best is None or len(miss) < len(best[2]): best = (wav, ok, miss)
            if ok: break
            print(f"  line {i + 1}: missing {' '.join(miss)} (take {take + 1})" + (", re-reading" if take < 2 else ", giving up"), flush=True)
        wav, ok, miss = best; d = duration(wav)
        if not ok: failed.append({"line": i + 1, "say": said, "missing": miss, "heard": heard(wav)})
        gap = round(pause_after(lines, i, P), 2) if i + 1 < len(lines) else 0.6
        rows.append({"i": i + 1, "start": round(t, 3), "end": round(t + d, 3), "pause": gap, "chapter": l.get("chapter", "")})
        sil = cache / f"gap-{gap}.wav"
        if not sil.exists(): ff("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(gap), str(sil))
        parts += [wav, sil]; t += d + gap
        if (i + 1) % 20 == 0: print(f"  {i + 1}/{len(lines)} lines, {t / 60:.1f} min", flush=True)
    # the gate make_timeline.py reads: no edit is built from a take with unchecked or failed lines
    (vd / "voice-check.json").write_text(json.dumps({"checked": check, "lines": len(lines), "failed": failed}, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Voice check", "", f"{len(lines)} lines read one by one; Whisper listened to each." if check else "NOT CHECKED (--no-check).", ""]
    md += [f"- line {f['line']}: missing **{' '.join(f['missing'])}**. Script: {f['say']} / heard: {f['heard']}" for f in failed] or ["Every line passed."]
    (vd / "voice-check.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"voice check: {len(failed)} lines still failing" + (" (see voice/voice-check.md; reword them and re-run)" if failed else ""), flush=True)
    return parts, rows


def main():
    slug = sys.argv[1]; V = ROOT / "channels/jadtak/videos" / slug
    conf = json.loads((HERE / "voice.json").read_text(encoding="utf-8"))
    lines = json.loads((V / "script.json").read_text(encoding="utf-8"))["lines"]
    if "--sample" in sys.argv: return sample(V, lines, conf)
    cfg = conf["voice"]
    if not cfg.get("speaker"): sys.exit("no speaker chosen in voice.json yet (run --sample and choose by ear)")
    if "--chunks" not in sys.argv:
        parts, rows = by_line(V, slug, lines, conf)
        return finish(V, slug, lines, parts, rows)
    chunks, cur = [], []
    for i, l in enumerate(lines):
        if cur and (l.get("chapter") or sum(len(lines[k]["text"]) for k in cur) + len(l["text"]) > CHUNK_CHARS):
            chunks.append(cur); cur = []
        cur.append(i)
    if cur: chunks.append(cur)
    chars = sum(len(l["text"]) for l in lines)
    print(f"{len(lines)} lines, {chars} characters (about Rs {chars * 30 / 10000:.0f}), {len(chunks)} chunks; voice {cfg}", flush=True)
    vd = V / "voice"; cache = vd / "chunks"; cache.mkdir(parents=True, exist_ok=True)
    parts, rows, t = [], [], 0.0
    for ci, ch in enumerate(chunks):
        wav = chunk_wav(cache, " ".join(lines[i].get("say", lines[i]["text"]) for i in ch), cfg)
        d = duration(wav); ends = boundaries([lines[i].get("say", lines[i]["text"]) for i in ch], d, silences(wav)); start = 0.0
        for i, e in zip(ch, ends):
            rows.append({"i": i + 1, "start": round(t + start, 3), "end": round(t + e, 3), "chapter": lines[i].get("chapter", "")}); start = e
        parts.append(wav); t += d
        if ci + 1 < len(chunks):
            gap = CHAPTER_GAP if lines[chunks[ci + 1][0]].get("chapter") else GAP
            sil = cache / f"gap-{gap}.wav"
            if not sil.exists(): ff("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(gap), str(sil))
            parts.append(sil); t += gap
        print(f"  chunk {ci + 1}/{len(chunks)}: {d:.1f} s", flush=True)
    finish(V, slug, lines, parts, rows)


def finish(V, slug, lines, parts, rows):
    vd = V / "voice"
    lst = vd / "list.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
    raw = vd / "sarvam-raw.wav"; ff("-f", "concat", "-safe", "0", "-i", str(lst), "-ar", "24000", "-ac", "1", str(raw))
    r = ff("-i", str(raw), "-af", POLISH, "-c:a", "libmp3lame", "-q:a", "2", str(vd / "sarvam-narration.mp3"), text=True)
    if r.returncode: sys.exit("ffmpeg polish failed: " + r.stderr[-300:])
    (vd / "sarvam-lines.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    # subtitles: never burned into the video; each line split into cues of at most 9 words, times shared by length
    cues = []
    for r_, l in zip(rows, lines):
        groups, g = [], []
        for w in l["text"].split():
            g.append(w)
            if len(g) >= 9 or (w.endswith(",") and len(g) >= 3): groups.append(g); g = []
        if g:
            if groups and len(g) <= 2: groups[-1] += g
            else: groups.append(g)
        total = sum(len("".join(x)) for x in groups); pos = r_["start"]; span_all = r_["end"] - r_["start"]
        for x in groups:
            span = span_all * len("".join(x)) / total; cues.append((pos, pos + span, " ".join(x))); pos += span
    (vd / f"{slug}.srt").write_text("".join(f"{n}\n{srt_time(a)} --> {srt_time(b)}\n{x}\n\n" for n, (a, b, x) in enumerate(cues, 1)), encoding="utf-8")
    print(f"done: sarvam-narration.mp3 {duration(vd / 'sarvam-narration.mp3') / 60:.2f} min, {len(rows)} lines, {len(cues)} subtitle cues")


if __name__ == "__main__": main()
