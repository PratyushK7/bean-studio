"""Writes audio-cues.json for insaan-kaise-bana v7 (27 Dec 2026; v7 is the spine rewrite, seven steps, one deep-time clock).
The music runs under the whole video and changes with the feeling, not with the chapter (the owner, 24 Dec: "add musics and
sfxs all along"): 30 cues, each chosen from its composer's own description (incompetech's pieces.json feel tags and notes,
not the title). The bansuri motif ("A Flute's Mourning") plays on the plant ("uska hissa aaj bhi aapke shareer mein"), returns
at the Dmanisi old man (the emotional low) and resolves on the answer. The opening's footprint music (Echoes of Time) comes
back when the footprints are found, and a clock tick marks every return of the one-day clock. Every sound effect is a
recorded sound placed on the words it belongs to (sfx/get_recorded.py, Mixkit free licence).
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


def A(n, at="start", offset=0.0):
    """an anchor on line n: its first two spoken words identify it"""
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
    say = lines[n - 1]["say"]; k = say.index(word)
    dur = TIMES[n]["end"] - TIMES[n]["start"]; guess = dur * k / len(say)
    got = [(difflib.SequenceMatcher(None, skeleton(word), skeleton(w)).ratio(), t) for w, t in heard_words(n) if skeleton(w)]
    near = [(r, t) for r, t in got if r >= 0.6 and abs(t - guess) < 2.5]
    t = max(near)[1] if near else guess
    return A(n, offset=round(max(0.0, t) + lead, 2))


# (first line, track, offset s, trim dB, what the story feels like there, the composer's description)
MUSIC = [
    (1, "Echoes of Time", 0, 0, "footprints in wet ash, 37 lakh years: awe", "deep, rich, thick soundscape with semi-tonal bells"),
    (5, "Crypto", 0, -2, "the two beliefs: from monkeys, brain first, a fake skull", "dark, eerie, suspenseful; moody with melodic interest"),
    (8, "Tempting Secrets", 0, -3, "the question aloud, seven steps promised", "starts with a big hit, then a string drone with a beautiful flute line"),
    (11, "A Flute's Mourning", 0, 0, "four kinds of humans, one long gone, alive in your body: the motif", "bansuri; YouTube Audio Library: dramatic"),
    (12, "Heart of Nowhere", 0, 0, "step one: not from monkeys, cousins, the split", "lush vocals and calming chords"),
    (18, "Thunder Dreams", 0, 0, "the one-day clock: we arrive in the last hour", "chordal soundscape; a little hope, tempered"),
    (22, "Lightless Dawn", 2.2, -2, "brain or feet? the experts' bet", "is there a clue? is there a need for ambiguity?"),
    (25, "Constance", 0, -3, "Piltdown presented, believed", "a low-level intensity burn under a tense situation"),
    (28, "Mirage", 0, 0, "the knitting needle, the child's face out of the stone: eerie wonder", "drone with something like a waterphone"),
    (30, "Oppressive Gloom", 0, -1, "London throws the child aside; the fake comes apart", "moody dark score, almost a death march"),
    (33, "Healing", 3, -2, "if not the brain, then what: Lucy", "calming, mystical; mostly pentatonic flute and guitar"),
    (37, "Echoes of Time", 0, 0, "the footprints found: the opening's music returns", "deep, rich, thick soundscape with semi-tonal bells"),
    (40, "Frost Waltz", 0, -2, "look at your own foot: the lesson", "calm, mysterious, mystical: celesta and glockenspiel"),
    (47, "Darkest Child", 0, 0, "the price: predators, claw marks in the child's eyes", "a childlike celesta among harp and deep bass; disturbing"),
    (49, "Lasting Hope", 0, -2, "what did standing give? measured on a treadmill", "dark, mystical, somber; a smooth synth line"),
    (53, "Morning", 0, -3, "free hands, the first stone tools: wonder", "the library's hope and wonder group (CREDITS.md)"),
    (58, "The Escalation", 0, -5, "the brain's electricity bill: building to a costly brain", "one long build, faster and fuller"),
    (64, "Mountain Emperor", 0, -6, "Homo erectus, long legs, out of Africa", "driving, mystical: big drums and gamelan"),
    (72, "A Flute's Mourning", 18, 0, "the toothless old man someone fed: the emotional low", "the bansuri motif returns"),
    (79, "Dhaka", 0, -2, "Attirampakkam: the steps reach India", "mysterious, mystical: sarod and dilruba over a drone"),
    (82, "Drums of the Deep", 0, 0, "no, not their descendants; our species appears", "dark, suspenseful; moody and atmospheric with a hint of power"),
    (88, "Long Road Ahead B", 33, -3, "a village-sized band walks out, along India's coast", "epic, mystical, somber: choir, strings, brass"),
    (98, "Impending Boom", 3, -2, "when we met them: the first thought is a fight", "tension music for when people are trying to defuse a bomb"),
    (104, "Hidden Agenda", 0, -3, "written inside the bones: the DNA book", "the library's spy, tension and secrets group (CREDITS.md)"),
    (110, "Night Vigil", 2.5, 0, "the 2 cm bone, the girl, her parents", "mystical, somber: choir and flute"),
    (118, "Ossuary 6 - Air", 0, 0, "where did they go; did we kill them: unease", "slow-moving drone of impending doom"),
    (129, "Eternal Hope", 42, -2, "they never fully left: the sangam", "building hopeful piece, supported piano solo"),
    (135, "Long Road Ahead B", 34, -3, "all seven steps together", "epic, mystical, somber: choir, strings, brass"),
    (142, "A Flute's Mourning", 40, 0, "the answer, and the last step we didn't take alone: the motif resolves", "the bansuri motif, last time"),
    (150, "Promises to Keep", 0, -4, "the footprints bookend, the question to the viewer, goodbye: warm", "a little hopeful, a little sorrowful"),
]
chapters = []
for k, (n, track, off, trim, story, desc) in enumerate(MUSIC):
    c = {"track": track, "offset": off, "trim_db": trim, "role": f"{story} | {desc}"}
    if k: c["from"] = A(n)
    chapters.append(c)

# music moments: the voice stops and the music plays alone
H = [(7, 2.0, "the truth was in these steps"), (10, 2.5, "the seventh step is in you"), (11, 3.0, "a part of them alive in you"),
     (20, 2.0, "the first step"), (29, 2.5, "a small brain that walked upright"), (32, 2.0, "Dart was right"),
     (35, 2.0, "the same steps"), (39, 3.0, "two-foot steps in the ash"), (46, 2.0, "the second step"), (48, 2.5, "the claw marks"),
     (52, 1.5, "four times the mileage"), (55, 1.5, "stone on stone"), (62, 2.0, "the third step"), (77, 4.0, "someone cared for him"), (81, 2.5, "steps on India's soil"),
     (91, 2.0, "all from one village"), (97, 2.0, "four kinds of humans"), (103, 3.0, "they had children"), (113, 1.2, "breath before the father"),
     (115, 3.5, "Denny"), (117, 2.0, "the sixth step"), (134, 3.0, "the sangam"), (141, 3.0, "each step made the next possible"),
     (143, 2.0, "the answer"), (149, 2.5, "still walking with us"), (152, 3.0, "the newest step is yours")]
holds = [{"line": n, "text": A(n)["text"], "where": "after", "min_gap": g, "why": why} for n, g, why in H]

silences = [
    {"id": "S1", "what": "the music leaves on 'uski maa Neanderthal thi'; the father lands on silence and a heartbeat hit",
     "out": A(113, "end"), "out_fade": 0.6, "back": A(115), "back_fade": 1.2},
    {"id": "S2", "what": "a breath of silence before the turn: they never fully left", "out": A(128, "end"), "out_fade": 0.8,
     "back": A(129, "start", 0.4), "back_fade": 0.5},
]
reduce = [
    {"id": "R1", "what": "the subscribe ask: the bed steps back", "from": A(92), "to": A(92, "end"), "db": -4, "fade_in": 1.0,
     "fade_out": 1.5, "lowpass": 2500},
    {"id": "R2", "what": "the bed settles under the honest 'we don't agree'", "from": A(123), "to": A(128, "end"), "db": -3,
     "fade_in": 1.5, "fade_out": 1.5, "lowpass": 2200},
    {"id": "R3", "what": "the music steps back for the stone striking stone", "from": A(55, "end", -0.6), "to": A(56), "db": -5,
     "fade_in": 0.5, "fade_out": 1.0},
]


def hits(id_, f, at, level, speech=-4.0, **kw):
    return {"id": id_, "files": [f], "hits": at, "level_db": level, "under_speech_db": speech, **kw}


sfx = [
    hits("open-thud", "rec-heart-impact.wav", [A(1, offset=0.1)], -12),
    hits("step-whoosh", "rec-whoosh.wav", [A(n, offset=-0.5) for n in (12, 22, 49, 64, 82, 98, 119, 142)], -13),
    hits("question-impact", "rec-impact-deep.wav", [A(8, offset=-0.2)], -8),   # under the opening music it needs 5 dB more
    hits("reveal-impact", "rec-impact-deep.wav", [A(n, offset=-0.2) for n in (7, 13, 31, 34, 44, 60, 83, 108, 143)] +
         [A(129, offset=0.2)], -13),
    hits("big-impact", "rec-impact-big.wav", [A(115, offset=-0.2)], -13),
    hits("father-heart", "rec-heart-impact.wav", [A(114, offset=-0.1)], -11),
    hits("seventh-heart", "rec-heart-impact.wav", [A(10, offset=-0.1)], -12),
    hits("risers", "riser-3s.wav", [A(n, offset=-3.0) for n in (31, 103, 113)], -7),
    hits("covid-riser", "riser-3s.wav", [A(148, offset=-3.0)], -4),
    hits("date-swell", "swell-soft.wav", [A(n, offset=-0.3) for n in (25, 37, 107)], -10),
    hits("turn-swell", "swell-soft.wav", [A(n, offset=-0.3) for n in (16, 21, 53, 69, 95, 102, 118, 126)], -6),
    hits("price-swell", "swell-soft.wav", [A(47, offset=-0.3)], -14),   # louder, it peaked the mix with the voice,
    hits("payoff-low", "hit-low.wav", [A(n, offset=-0.2) for n in (35, 67, 70, 94, 134, 140, 150)], -11),
    hits("dung-throw", "rec-whoosh.wav", [W(37, "फेंका")], -15),
    hits("hill-falls", "rec-stones.wav", [W(38, "गिरे")], -3, fade_out=1.5),
    hits("needle-scrape", "rec-stone-scratch.wav", [W(28, "खुरच"), W(28, "खुरच", 1.1)], -6.5),
    hits("eagle", "rec-eagle.wav", [W(48, "परिंदे")], -3, fade_out=1.5),
    hits("knapping", "rec-stones.wav", [A(55, "end", 0.1)], -2, fade_out=4.5),   # in the pause (on the word it clipped or was buried); the file ends on a crash
    hits("marrow-bones", "rec-stones.wav", [W(57, "तोड़कर")], -5, fade_out=2.0),
    hits("axe-scrape", "rec-stone-scratch.wav", [W(79, "कुल्हाड़ियाँ")], -6),
    hits("irhoud-wall", "rec-rockfall-short.wav", [W(86, "दीवार")], -10, fade_out=1.5),
    hits("erectus-walks", "rec-footsteps-short.wav", [W(68, "पहुँच")], -8, fade_out=1.0),
    hits("walk-out", "rec-footsteps-short.wav", [W(88, "निकली")], -7, fade_out=1.0),
    hits("flores-gone", "hit-low.wav", [W(120, "नहीं")], -11),
    hits("neanderthal-gone", "rec-impact-deep.wav", [W(121, "ग़ायब")], -13),
    {"id": "cave-drips", "files": ["rec-cave-drop.wav"], "hits": [], "every": {"from": A(111), "to": A(115, "end"), "interval": 1.8, "jitter": 0.6},
     "level_db": -18, "under_speech_db": -3},
]


def bed(id_, f, a, b, level, speech=-6.0, fi=1.5, fo=2.5):
    return {"id": id_, "file": f, "from": a, "to": b, "level_db": level, "under_speech_db": speech, "fade_in": fi, "fade_out": fo}


ambience = [
    bed("laetoli-savanna", "rec-savanna.wav", A(1), A(4, "end"), -10),
    bed("laetoli-steps", "rec-footsteps-stones.wav", W(3, "चल"), A(4, "end", 1.0), -7, -5, 1.0, 2.0),
    bed("chad-desert", "rec-wind-deep.wav", A(17), A(17, "end"), -12),
    bed("piltdown-village", "rec-birds-morning.wav", A(25), A(25, "end"), -14),
    bed("dart-study-clock", "rec-clock-pendulum.wav", A(28), A(28, "end"), -10, -4, 0.5, 1.0),
    bed("hadar-savanna", "rec-savanna.wav", A(34), A(34, "end"), -15),
    bed("camp-night", "rec-crickets-night.wav", A(37), A(38, "end"), -8, -5, 1.0, 1.5),
    bed("kenya-savanna", "rec-savanna.wav", A(55), A(55, "end"), -7),
    bed("dmanisi-wind", "rec-mountain-wind.wav", A(72), A(77, "end"), -7),
    bed("attirampakkam-birds", "rec-birds-morning.wav", A(79), A(80, "end"), -16),
    bed("irhoud-quarry-wind", "rec-wind-deep.wav", A(86), A(87, "end"), -14),
    bed("neanderthal-fire", "rec-hearth.wav", A(100), A(100, "end"), -2),
    bed("metro-crowd", "rec-hall-murmur.wav", A(101), A(101, "end"), -10),
    bed("denny-heartbeat", "rec-heartbeat-slow.wav", A(112), A(113, "end"), -12, -3),
    bed("ice-age", "rec-blizzard.wav", A(125), A(125, "end"), -16),
    bed("sangam-river", "rec-river-flow.wav", A(131), A(133, "end"), -12, -5),
    bed("plateau-wind", "rec-wind-deep.wav", A(147), A(147, "end"), -12),
    bed("bookend-steps", "rec-footsteps-stones.wav", A(150), A(151, "end"), -10, -5, 1.0, 2.0),
]
# the one-day clock: a clock ticks under each line that says what time it is (as single hits its clicks peaked the mix)
ambience += [bed(f"clock-{n}", "rec-clock-close.wav", A(n), A(n, "end"), lv, -4, 0.3, 1.0)
             for n, lv in ((18, -10), (45, -10), (76, -14), (88, -10), (121, -10), (152, -10))]

plan = {"_about": ("Audio plan for insaan-kaise-bana v7 (27 Dec 2026), from the emotion map in make_cues.py: music all the way through, "
                   f"{len(chapters)} cues chosen by the composers' own descriptions, the bansuri motif three times, the footprint music "
                   "twice, a clock tick on every return of the one-day clock, recorded effects on the words they belong to (Mixkit free "
                   "licence), ambience under the places, silence before the father."),
        "mix": MIX, "chapters": chapters, "holds": holds, "reduce": reduce, "silences": silences, "sfx": sfx, "ambience": ambience}
(P / "audio-cues.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(chapters), "music cues,", len(sfx), "effect cues,", len(ambience), "beds,", len(holds), "holds")
