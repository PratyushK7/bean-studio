"""Writes audio-cues.json for insaan-kaise-bana v5 (24 Dec 2026, the owner: "add musics and sfxs all along"). The music runs
under the whole video and changes with the feeling, not with the chapter: 25 cues, each chosen from its composer's own
description (incompetech's pieces.json feel tags and notes, not the title). The bansuri motif ("A Flute's Mourning") plays
on "sirf ek bacha: hum", returns at the Dmanisi old man (the emotional low) and resolves on the Toumai callback. Every
sound effect is a recorded sound placed on the words it belongs to (sfx/get_recorded.py, Mixkit free licence).
Run: python make_cues.py, then python ../../remotion/make_music.py insaan-kaise-bana preview."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
lines = json.loads((P / "script.json").read_text(encoding="utf-8"))["lines"]
MIX = json.loads((P.parent / "nanda-devi-nuclear-device" / "audio-cues.json").read_text(encoding="utf-8"))["mix"]
# the owner wants music all the way through: the bed sits 1-2 dB higher than Nanda Devi's approved mix (words stay 18+ dB clear)
MIX.update({"gap_db": -1.5, "speech_db": -9})
# 25 Dec 2026, from check_sound.py: busy stretches of some tracks came within 9 dB of the words; the guard pulls only those down
MIX["min_margin_db"] = 18


# v6 (25 Dec 2026) added six lines (Homo stupidus after 104, the subway pair before 129, three DNA lines after 135). The
# numbers in this file are v5's: S() moves them to v6's numbering; N(n) marks a number that is already v6's (the new lines).
def S(n): return n + (n >= 105) + 2 * (n >= 129) + 3 * (n >= 136)
class N(int): pass


def A(n, at="start", offset=0.0):
    """an anchor on line n: its first two spoken words identify it"""
    n = n if isinstance(n, N) else S(n)
    a = {"line": n, "text": " ".join(lines[n - 1].get("say", lines[n - 1]["text"]).split()[:2]).rstrip(",।:;"), "at": at}
    if offset: a["offset"] = offset
    return a


# the narration the effects are placed on: the paid take when there is one, else the scratch voice
REAL = (P / "voice/sarvam-lines.json").exists()
AUDIO, TIMED = ((P / "voice/sarvam-narration.mp3", P / "voice/sarvam-lines.json") if REAL else
                (P / "scratch/scratch-narration.mp3", P / "scratch/scratch-narration-lines.json"))
TIMES = {r["i"]: r for r in json.loads(TIMED.read_text(encoding="utf-8"))}
WORDS_F = AUDIO.with_name(AUDIO.stem + "-words.json")      # Whisper's word times per line, cached next to the narration
WORDS = json.loads(WORDS_F.read_text(encoding="utf-8")) if WORDS_F.exists() else {}
_model = []


def heard_words(n):
    """[(word, start s from the line's start)] as Whisper (free, local) hears line n in the narration"""
    key = f"{n}:{TIMES[n]['start']:.2f}"
    if key not in WORDS:
        import subprocess, numpy as np
        if not _model:
            from faster_whisper import WhisperModel
            _model.append(WhisperModel("large-v3-turbo", device="cpu", compute_type="int8"))
        s, e = TIMES[n]["start"], TIMES[n]["end"]
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s:.3f}", "-t", f"{e - s + 0.2:.3f}", "-i", str(AUDIO), "-af",
                              "adelay=500,apad=pad_dur=0.5", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
        segs, _ = _model[0].transcribe(np.frombuffer(pcm, np.float32), language="hi", word_timestamps=True, condition_on_previous_text=False)
        WORDS[key] = [(w.word.strip(), round(w.start - 0.5, 2)) for sg in segs for w in sg.words]
        WORDS_F.write_text(json.dumps(WORDS, ensure_ascii=False, indent=1), encoding="utf-8")
    return WORDS[key]


def W(n, word, lead=0.0):
    """an anchor on the spoken word itself: where Whisper hears it in line n (25 Dec 2026); when Whisper heard it too
    differently to match, its place in the line by characters, times the line's length"""
    import difflib, sys
    sys.path.insert(0, str(P.parents[1] / "voice")); from make_voice import skeleton
    n = n if isinstance(n, N) else S(n)
    say = lines[n - 1]["say"]; k = say.index(word)
    dur = TIMES[n]["end"] - TIMES[n]["start"]; guess = dur * k / len(say)
    got = [(difflib.SequenceMatcher(None, skeleton(word), skeleton(w)).ratio(), t) for w, t in heard_words(n) if skeleton(w)]
    near = [(r, t) for r, t in got if r >= 0.6 and abs(t - guess) < 2.5]
    t = max(near)[1] if near else guess
    return A(N(n), offset=round(max(0.0, t) + lead, 2))


# (first line, track, offset s, trim dB, what the story feels like there, the composer's description)
MUSIC = [
    (1, "Drums of the Deep", 0, 0, "the shock: an extinct human's DNA in your body", "dark, suspenseful; moody and atmospheric with a hint of power"),
    (3, "Tempting Secrets", 0, -3, "four kinds of humans at once: awe", "starts with a big hit, then a string drone with a beautiful flute line"),
    (5, "A Flute's Mourning", 0, 0, "only one left; where did the other three go: the motif", "bansuri; YouTube Audio Library: dramatic"),
    (8, "Lightless Dawn", 2.2, -2, "the clues of a disappearance: the investigation opens", "is there a clue? is there a need for ambiguity?"),
    (11, "Crypto", 0, -2, "Darwin's guess, the experts' Europe, Piltdown arrives", "dark, eerie, suspenseful; moody with melodic interest"),
    (17, "Constance", 0, -3, "dynamite at Taung, the crates on the wedding day", "a low-level intensity burn under a tense situation"),
    (21, "Mirage", 0, 0, "the needle, the child's face coming out of the stone: eerie wonder", "drone with something like a waterphone"),
    (29, "Oppressive Gloom", 0, -1, "London throws the child aside", "moody dark score, almost a death march"),
    (32, "Impending Boom", 3, -2, "1953: the test, the truth comes out", "tension music for when people are trying to defuse a bomb"),
    (36, "Darkest Child", 0, 0, "the child's real secret: the eagle", "a childlike celesta among harp and deep bass; disturbing"),
    (42, "Heart of Nowhere", 0, 0, "not from monkeys; Toumai, the hope of life", "lush vocals and calming chords"),
    (46, "Healing", 3, -2, "Ethiopia, a hot morning, Lucy found", "calming, mystical; mostly pentatonic flute and guitar"),
    (57, "Echoes of Time", 0, 0, "footprints in the ash, 37 lakh years: awe", "deep, rich, thick soundscape with semi-tonal bells"),
    (62, "Mountain Emperor", 0, -6, "Homo erectus walks out of Africa", "driving, mystical: big drums and gamelan"),
    (64, "A Flute's Mourning", 18, 0, "the toothless old man someone fed: the emotional low", "the bansuri motif returns"),
    (69, "Dhaka", 0, -2, "India's secret, the tools, who made them", "mysterious, mystical: sarod and dilruba over a drone"),
    (79, "Thunder Dreams", 0, 0, "the Narmada skull: found, unexplained", "chordal soundscape; a little hope, tempered"),
    (87, "Stormfront", 205, -4, "Toba erupts, ash over India", "intense and reserved, unrelenting drumming (its full part)"),
    (91, "Lasting Hope", 0, -2, "tools above the ash: someone survived, nobody knows who", "dark, mystical, somber; a smooth synth line"),
    (97, "Long Road Ahead B", 33, -3, "our species, the walk out of Africa past the others", "epic, mystical, somber: choir, strings, brass"),
    (105, "The Escalation", 0, -5, "the proof in the blood: Neanderthal DNA, a new human from a finger", "one long build, faster and fuller"),
    (113, "Night Vigil", 2.5, 0, "the 2 cm bone, the girl, her parents", "mystical, somber: choir and flute"),
    (123, "Frost Waltz", 0, -2, "Tibet's breath, our own Denisovan traces", "calm, mysterious, mystical: celesta and glockenspiel"),
    (126, "Ossuary 6 - Air", 0, 0, "where did they go; did we wipe them out: unease", "slow-moving drone of impending doom"),
    (134, "Eternal Hope", 42, -2, "they never fully left: they are in you; the answer", "building hopeful piece, supported piano solo"),
    (140, "A Flute's Mourning", 40, 0, "Toumai, the hope of life, and you listening: the motif resolves", "the bansuri motif, last time"),
    (143, "Promises to Keep", 0, -4, "the question to the viewer and the goodbye: warm", "a little hopeful, a little sorrowful"),
]
chapters = []
for k, (n, track, off, trim, story, desc) in enumerate(MUSIC):
    c = {"track": track, "offset": off, "trim_db": trim, "role": f"{story} | {desc}"}
    if k: c["from"] = A(n)
    chapters.append(c)

# music moments: the voice stops and the music plays alone
H = [(5, 2.5, "only us"), (10, 3.0, "the last clue is in you"), (23, 3.0, "the child's face"), (27, 1.5, "the opposite of Piltdown"),
     (34, 2.5, "fake"), (38, 3.5, "the eagle"), (58, 3.0, "the footprints are still there"), (68, 4.5, "someone cared for him"),
     (70, 2.0, "India's secret"), (88, 2.5, "ash over India"), (94, 2.5, "nobody knows who"), (112, 2.0, "a new human"),
     (118, 1.2, "breath before the father"), (121, 4.0, "Denny"), (135, 4.0, "in you too"), (142, 4.0, "the branch is listening"),
     (76, 1.5, "lekin kaun?"), (93, 1.5, "kaun?"), (136, 1.5, "so how did humans come to be?")]
holds = [{"line": S(n), "text": A(n)["text"], "where": "after", "min_gap": g, "why": why} for n, g, why in H]

silences = [
    {"id": "S1", "what": "the music leaves on 'uski maa Neanderthal thi'; the father lands on silence and a heartbeat hit",
     "out": A(118, "end"), "out_fade": 0.6, "back": A(120), "back_fade": 1.2},
    {"id": "S2", "what": "a breath of silence before the twist: they never fully left", "out": A(133, "end"), "out_fade": 0.8,
     "back": A(134, "start", 0.4), "back_fade": 0.5},
]
reduce = [
    {"id": "R1", "what": "the subscribe ask: the bed steps back", "from": A(71), "to": A(71, "end"), "db": -4, "fade_in": 1.0,
     "fade_out": 1.5, "lowpass": 2500},
    {"id": "R2", "what": "the drumming settles under the debate", "from": A(89), "to": A(90, "end"), "db": -4, "fade_in": 1.5,
     "fade_out": 1.5, "lowpass": 1800},
]


def hits(id_, f, at, level, speech=-4.0, **kw):
    return {"id": id_, "files": [f], "hits": at, "level_db": level, "under_speech_db": speech, **kw}


sfx = [
    hits("open-thud", "rec-heart-impact.wav", [A(1, offset=0.1)], -12),
    hits("chapter-whoosh", "rec-whoosh.wav", [A(11, offset=-0.5), A(42, offset=-0.5), A(71, offset=-0.5), A(97, offset=-0.5)], -13),
    hits("open-impact", "rec-impact-deep.wav", [A(3, offset=-0.2)], -8),   # under the opening music it needs 5 dB more
    hits("reveal-impact", "rec-impact-deep.wav", [A(15, offset=-0.2), A(26, offset=-0.2), A(33, offset=-0.2),
                                                   A(51, offset=-0.2), A(81, offset=-0.2), A(108, offset=-0.2), A(112, offset=-0.2),
                                                   A(134, offset=0.2),
                                                   A(75, offset=-0.2), A(100, offset=-0.2), A(106, offset=-0.2)], -13),
    hits("big-impact", "rec-impact-big.wav", [A(120, offset=-0.2)], -13),
    hits("father-heart", "rec-heart-impact.wav", [A(119, offset=-0.1)], -11),
    hits("risers", "riser-3s.wav", [A(32, offset=-3.0), A(36, offset=-3.0), A(86, offset=-3.0), A(113, offset=-3.0), A(126, offset=-3.0)], -7),
    hits("date-swell", "swell-soft.wav", [A(23, offset=-0.3), A(79, offset=-0.3)], -10),
    hits("turn-swell", "swell-soft.wav", [A(13, offset=-0.3), A(83, offset=-0.3), A(102, offset=-0.3), A(130, offset=-0.3)], -6),
    hits("payoff-low", "hit-low.wav", [A(59, offset=-0.2), A(93, offset=-0.1), A(136, offset=-0.2)], -11),
    hits("kaun-heart", "rec-heart-impact.wav", [A(76, offset=-0.1)], -12),
    hits("dynamite", "rec-explosion-far.wav", [W(17, "डायनामाइट")], -10),
    hits("rubble", "rec-stones.wav", [W(17, "मलबे")], -4.5, fade_out=3.5),   # the recording ends on a louder crash
    hits("needle-scrape", "rec-stone-scratch.wav", [W(22, "खुरचने"), W(22, "खुरचने", 1.1)], -6.5),
    hits("eagle", "rec-eagle.wav", [W(38, "उठा")], -3, fade_out=1.5),
    hits("toba-blast", "rec-explosion-far.wav", [W(87, "फटा")], -8),
    hits("toba-rumble", "rec-rumble-short.wav", [W(87, "फटा", 0.5)], -12, fade_out=4.0),
    hits("skull-stones", "rec-stones.wav", [W(80, "खोपड़ी")], -8),
    hits("axe-scrape", "rec-stone-scratch.wav", [W(73, "कुल्हाड़ियाँ")], -6),
    hits("irhoud-wall", "rec-rockfall-short.wav", [W(99, "दीवार")], -10, fade_out=1.5),   # the hammer file is all click and no body
    hits("walk-out", "rec-footsteps-short.wav", [W(101, "निकली")], -10, fade_out=1.0),
    hits("father-whoosh", "rec-whoosh.wav", [A(122, offset=-0.4)], -15),
    {"id": "cave-drips", "files": ["rec-cave-drop.wav"], "hits": [], "every": {"from": A(110), "to": A(115, "end"), "interval": 1.8, "jitter": 0.6},
     "level_db": -18, "under_speech_db": -3},
]

# v6's new lines: the myth knocked down, the others fading out, the Covid stretch
sfx += [
    hits("buddhu-swell", "swell-soft.wav", [A(N(130), offset=-0.3)], -10),
    hits("flores-gone", "hit-low.wav", [W(N(129), "नहीं")], -11),
    hits("neanderthal-gone", "rec-impact-deep.wav", [W(N(132), "ग़ायब")], -13),
    hits("covid-riser", "riser-3s.wav", [A(N(140), offset=-3.0)], -7),
]


def bed(id_, f, a, b, level, speech=-6.0, fi=1.5, fo=2.5):
    return {"id": id_, "file": f, "from": a, "to": b, "level_db": level, "under_speech_db": speech, "fade_in": fi, "fade_out": fo}


ambience = [
    bed("chad-savanna", "rec-savanna.wav", A(44), A(45, "end"), -5),
    bed("hadar-savanna", "rec-savanna.wav", A(46), A(51, "end"), -15),
    bed("camp-night", "rec-crickets-night.wav", A(52), A(52, "end", 0.5), -8, -5, 1.0, 1.5),
    bed("laetoli-savanna", "rec-savanna.wav", A(54), A(55, "end"), -8),
    bed("rain-on-ash", "rec-rain-light.wav", A(56), A(56, "end", 0.8), -9, -5, 1.0, 2.0),
    bed("laetoli-steps", "rec-footsteps-stones.wav", W(57, "चलते"), A(58, "end", 1.5), -7, -5, 1.0, 2.0),
    bed("dmanisi-wind", "rec-mountain-wind.wav", A(63), A(66, "end"), -7),
    bed("piltdown-test-clock", "rec-clock-pendulum.wav", A(32), A(32, "end"), -10, -4, 0.5, 1.0),
    bed("narmada-river", "rec-river-flow.wav", A(79), A(80, "end"), -16, -5),
    bed("ash-wind", "rec-wind-deep.wav", A(88), A(90, "end"), -13),
    bed("denny-heartbeat", "rec-heartbeat-slow.wav", A(116), A(118, "end"), -12, -3),
    bed("plateau-wind", "rec-wind-deep.wav", A(123), A(123, "end"), -15),
    bed("nature-typewriter", "rec-typewriter.wav", A(28), A(28, "end"), -3, -4, 0.4, 0.8),
    bed("newspaper-typewriter", "rec-typewriter.wav", A(104), A(104, "end"), -9, -4, 0.4, 0.8),
    bed("neanderthal-fire", "rec-hearth.wav", A(129), A(130, "end"), -7),
]

plan = {"_about": ("Audio plan for insaan-kaise-bana v5 (24 Dec 2026), from the emotion map in make_cues.py: music all the way through, "
                   f"{len(chapters)} cues chosen by the composers' own descriptions, the bansuri motif three times, recorded effects on the "
                   "words they belong to (Mixkit free licence), ambience under the places, silence before the father."),
        "mix": MIX, "chapters": chapters, "holds": holds, "reduce": reduce, "silences": silences, "sfx": sfx, "ambience": ambience}
(P / "audio-cues.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(chapters), "music cues,", len(sfx), "effect cues,", len(ambience), "beds,", len(holds), "holds")
