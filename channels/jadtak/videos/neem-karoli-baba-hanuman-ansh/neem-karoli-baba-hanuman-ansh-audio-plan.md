# Audio plan v2: क्या नीम करोली बाबा सच में हनुमान जी थे?

Music, sound effects, silences and mix for script v4. The plan itself is machine-readable in `audio-cues.json`.
`remotion/make_music.py` builds it. This page is the human version.

**What was and was not done.** Nobody has listened to any of this, me included: I cannot hear audio. Every judgement
below comes from measurements of the actual files: loudness curves, spectra against the v4 narration, pulse, loop seams,
the rendered mix. Taste calls (mood, whether a cue feels right) are marked **audition**. A listening preview is rendered
and ready for that pass (see G).

**Update, 19 Nov (Sarvam take):** the final narration (aditya, pace 0.92) is recorded: 21:58, plus 17.6 s of opened
pauses = 22:16. The preview in `audio-preview/` now runs on that take. Its resolved times are in
`audio-preview/cues-resolved.md` (e.g. S1 0:24.76, S2 1:29.74, X1 2:05.15, S3 10:41.32, S4 17:36.08, S5 21:03.54,
X2 21:34.60, S6 22:04.46). Mix -14.8 LUFS, true peak -1.5 dBTP; voice ceiling lowered to -2.5 dBTP for that. The times
in the tables below are the earlier scratch ones, kept for reference.

**Timing (as first planned).** There was no Sarvam narration yet. Every cue is anchored to a script line plus a fragment of its text and is
timed from the narration's own waveform at render time, so it moves with any take. The times below are from the scratch
voice with the plan's silences opened (23:07 plus a 6 s tail). **Sarvam times are pending**, and they need no hand
transfer. Run `holds` and `preview` on the Sarvam take (see F) and `audio-preview/cues-resolved.md` lists them.

---

## A. BGM map

One bed per chapter. Each bed starts 0.3 s before its chapter card's first word, with a 1.5 s equal-power fade-in. It
ends 0.2 s after the next chapter card's first word, with a 2.0 s fade-out. So the old track leaves under the rehook's
last words and the 0.9 s chapter pause, and the new one arrives with the card. Chapter 1 fades in over 2.5 s from 0:00.
Chapter 10 fades out over the last 6 s.

| # | Chapter (start anchor: chapter-card line) | Start | Track (offset) | Trim | Arc | Measured (speech-band margin under speech · pulse · swings) | Decision |
|---|---|---|---|---|---|---|---|
| 1 | L1 एक प्रोफेसर, एक सवाल | 0:00.00 | Long Note Two (0 s) | -1 dB | mystery | 38 dB · **0.66, strongest regular pulse** · **±12 dB swells** in the used span | Kept, with conditions: levelled and peak-limited. Its album tag is "Scoring: Horror Soundscapes". Alternate ready: Lightless Dawn from 150 s, -3 dB. **Audition #1** |
| 2 | L46 एक लड़का, कई नाम | 3:15.36 | Dreamy Flashback (0 s) | 0 | discovery | 24 dB · 0.40 · ±1 dB (flattest) | Kept. 127 s covers the 120 s chapter, no loop |
| 3 | L72 गुफा, साँप और एक ट्रेन | 5:15.12 | Investigations (0 s) | -1 dB | discovery / tension | 22 dB · 0.32 · ±3 dB | Kept. Too short (94 s for 113 s): **loops 59.2 s → 16.2 s** so the track's own ending (last 4 s, -32 dB) never plays mid-chapter. **Audition the seam** |
| 4 | L100 एक ही समय, दो जगह | 7:08.79 | Unanswered Questions (0 s) | 0 | tension | 34 dB (least speech-band energy) · 0.24 · one -6 dB dip | Kept |
| 5 | L131 कैंची: जहाँ कुछ नहीं था | 8:57.78 | At Rest (0.4 s) | -1.5 dB | stillness | 23 dB · 0.25 · **+4 to +7 dB swell** from about 80 s in (Larry's prayer, just before the apple) | Kept. The leveller tames the swell, and S3 takes the music out at the apple anyway |
| 6 | L167 अमेरिकी डॉक्टर और एक भविष्यवाणी | 11:26.21 | Comfortable Mystery 4 (1.5 s) | -3.5 dB | hope | **18.6 dB, the lowest** (most energy in the speech band) · 0.21 · track ends at about 70 s | Kept, with conditions: **loops 51.2 s → 27.8 s**. Album tag "Scoring: Noire". Alternate ready: Healing from 300 s, -1.5 dB (no loop). **Audition #2** |
| 7 | L185 कंबल वाली रात | 13:12.77 | Dark Fog (1.0 s) | -1 dB | dread | 33 dB · 0.58 at about 72 bpm (its tag says 71) · ±3 dB | Kept. The slow pulse suits the night. R1 darkens it under the groaning |
| 8 | L214 बाबा ने ख़ुद क्या कहा | 15:02.94 | Healing (4.0 s, skips a -13 dB opening) | -1.5 dB | devotion | 23 dB · 0.27 · ±5 dB | Kept |
| 9 | L250 वृंदावन, सितंबर 1973 | 17:57.97 | Lightless Dawn (2.0 s) | 0 | grief | 25 dB · 0.30 · steady, slowly falling | Kept. The cleanest bed in the library |
| 10 | L276 जो देर से पहुँचा | 20:11.16 | Eternal Hope (0 s) | -1 dB | resolution | 25 dB · 0.16 · first 80 s sit 11 dB under its body, then it rises | Kept. Quiet under Jobs arriving too late, it rises toward the verdict. Its genre tag is "Religious". Sections: S5, R3, R4, S6, closing |

The arc is kept as written: mystery → discovery → tension → stillness and hope → dread → devotion → grief → resolution.
The speech-band margin is how far the 1–4 kHz energy of the music sits below the voice's while words are spoken, in the
final rendered mix. Above 18 dB, consonants stay clear. All ten pass. Before the presence dip and the new levels, four
tracks measured 13–16 dB.

**Ducking (automatic, whole film).** Speech is detected from the narration waveform. Under speech the bed drops 12 dB,
with a 0.12 s attack and a 0.7 s release, plus a 5 dB cut at 1–4 kHz. In pauses it drops 5 dB. A slow leveller pulls
each track's own swells down 3:1 above its median +3 dB. A -14 dBFS peak ceiling keeps the bed from ever peaking into
the voice.

## B. SFX cue sheet

The rule: an effect only for an object the narration names, and never on a miracle's payoff. The razor and the whistle
were moved off the miracle moments (the train starting, the soap clue) onto ordinary setup lines. No bells, whooshes,
impacts, "magic" sounds, crowds, footsteps or room tones anywhere.

Stereo: the narration is centre. The beads sit slightly left (pan -0.15), always the same place, so the motif reads as
one object. Levels are the hit's peak in dBFS in the final mix. The voice peaks around -2.5 dBFS, so a -20 tick sits
about 17 dB under it and reads as a small, close sound.

| ID | Kind | Anchor (line · fragment · point) | Time (scratch, held) | Duration | Level | Fades | Pan | Purpose |
|---|---|---|---|---|---|---|---|---|
| **X1** | motif, plant | from L30 "उनकी उँगलियाँ" · start of the 2nd comma part ("हर वक़्त…"), to L31 "…घबराहट की आदत है।" · end | 2:08.81 → 2:14.70, 8 ticks | about 6 s (ticks 0.12 s each, every 0.85 s ±0.06) | -22, 2 dB lower under speech | last 3 ticks fall 2/4/6 dB | -0.15 | Alpert notices the fingers. A 1.0 s hold after L30 lets one or two ticks sound alone |
| **X2** | motif, return | L307 "राम, राम, राम, राम।" · start of each of the 4 comma parts | 22:21.06 · 22:21.49 · 22:22.07 · 22:22.40 | 4 ticks | -20 | none (dry) | -0.15 | One bead per "राम" in the diary. A 1.0 s hold after lets the 4th ring |
| **X3** | motif, echo | from L311 "जो हर वक़्त अँगूठे पर" · 2nd comma part, to L311 end | 22:31.63 → 22:34.16, 4 ticks | about 2.5 s, every 0.85 s | -22, 2 dB lower under speech | last 2 fall 2/4 dB | -0.15 | The same rhythm as the plant, so the viewer recognises it. The ticks then **stop** for L312 "वह कोई घबराहट नहीं थी।" |
| **X4** | motif | L313 "वे उँगलियाँ माला के मनके थीं।" · end + 0.25 s | 22:40.19 | 1 tick | -21 | none | -0.15 | The fingers named as beads |
| **X5** | motif | L314 "हर थपकी पर, एक बार, राम।" · start of 3rd part ("राम") | 22:41.92 | 1 tick | -20 | none | -0.15 | One tap, one Ram |
| **X6** | motif, resolution | L316 "…बस राम था।" · end + 0.4 s | 22:54.38 | 1.1 s (bead + small room) | -19 | natural ring | -0.15 | The last sound before the final silence |
| **X7** | one-time · **audition** | L101 "बाबा दाढ़ी बनवा रहे थे।" · start + 0.25 s | 7:11.81 | 1.17 s (two strokes) | -27 | built in, 50 ms in, 90 ms out | +0.15 | Sets up the shave, so the half-shaved face later lands. Not on the miracle |
| **X8** | one-time · **audition** | L82 "एक दिन वह ट्रेन से फ़र्रुख़ाबाद…" · start - 0.8 s | 5:50.70 | 4.1 s (far, with space) | -28 | 0.12 s in, last 1.0 s faded | +0.35 | Sets up the journey. Moved **off** L95 "ट्रेन उसी पल चल पड़ी", where a whistle would sound like proof of the miracle |

Cut from the v1 sheet: the whistle on the train starting (it underlined the miracle) and any sound for the snakes, the
ghee, the blanket or Dada's vision.

## C. Silence cue sheet

Four kinds, kept distinct:
- **Complete silence:** no voice, no music, no effect. These are the holds opened in the narration.
- **Music fade-out:** music leaves over a set time while the voice may continue.
- **Ducking:** the automatic dip under speech, described in A.
- **Reduced music:** a fixed extra cut over a passage.

Six silences, each where the brief asked for one. Every other pause in the film is untouched.

| ID | Moment | Music out (anchor · type) | Complete silence | Music back | Times (scratch, held) |
|---|---|---|---|---|---|
| S1 | Alpert's question "मैं कौन हूँ?" (L7) | fade-out over 1.2 s, ending as L7 starts | the pause before L7, held to ≥ 0.9 s; L7 spoken with no music | L8 "काठमांडू…" start, 1.5 s fade-in | out 0:27.23 · back 0:28.76 |
| S2 | The machine stops (L22 "…और मशीन रुक गई।") | **hard cut** (50 ms) at the start of "और मशीन रुक गई" | pause before the phrase ≥ 0.9 s, after the line ≥ 1.2 s | L23 "सीने में…" start, 2.0 s fade-in | out 1:34.43 · back 1:36.73 |
| S3 | Larry: "कल लेक पर गए थे?" (L162) | fade-out over 3.0 s (under the foot-on-hand line), ending at "कल लेक पर गए थे" | pause before it ≥ 0.9 s; L162–164 dry (about 8 s) | L165 "…बच्चे की तरह रोने लगा।" start, 2.5 s fade-in | out 11:11.77 · back 11:20.13 |
| S4 | "आज मैं सेंट्रल जेल से…" (L252) | fade-out over 2.5 s under the statement, ending at its last word | after L252 ≥ 1.3 s | L253 "आगरा में…" start, 2.0 s fade-in | out 18:15.83 · back 18:17.13 |
| S5 | The diary: "बाबा ने ख़ुद लिखी।" (L297) | fade-out over 2.5 s across L296 | before L297 ≥ 1.0 s, after ≥ 0.8 s; L297 dry | L298 start, 3.0 s fade-in at -4 dB (R3) | out 21:48.65 · back 21:50.81 |
| S6 | Final payoff and the question (L316, L317) | fade-out over 4.0 s under L316, ending at "बस राम था" | after L316 ≥ 1.8 s, with only the last bead (X6) in it; **L317 "क्या आप कभी कैंची धाम गए हैं?" has no music under it** | **after** L317 ends, 2.5 s fade-in, ducked under L318–319, then a 6 s fade to the end | out 22:53.98 · back 22:57.93 |

The CTA contradiction from the v1 sheet ("bed back in gently under the question") is resolved: the closing music
starts only after the question.

Reduced-music passages:

| ID | Passage | Cut | Fades | Times |
|---|---|---|---|---|
| R1 | L191 "बाबा कराहने लगे" → L195 "डरा हुआ, चुप।" (the night) | -3 dB plus an 900 Hz low-pass, so the bed goes darker, not just quieter | 1.5 s in, 2.0 s out | 13:41.17 → 13:52.90 |
| R2 | L259 "जय जगदीश हरे" → L262 "…सवा एक बजे।" (last words, time of death) | -5 dB | 2.0 s in, 2.5 s out | 18:45.29 → 18:59.59 |
| R3 | L298 → L316 end (the diary) | -4 dB, room for the beads | 1.0 s in | 21:50.81 → 22:53.98 |
| R4 | L311 → L316 end (the fingers revealed) | a further -4 dB (-8 in all) | 2.0 s in | 22:29.56 → 22:53.98 |

**Holds:** 29 minimum gaps. Seven are for the silences and motif above. The other 22 are the script's own `_(hold)_`
marks, which the narration never had (a pause of at least 0.9 s before the line or phrase). All 29 were found in the
waveform: 23 at line breaks, 6 at comma pauses. Together they add 13.1 s, so the scratch take goes from 22:53 to 23:07
and the Sarvam take from about 22:04 to about 22:17. Details: `voice/holds.md`.

## D. Mixing recommendations (applied in `audio-cues.json → mix`)

| Setting | Was | Now | Why (measured) |
|---|---|---|---|
| Voice level | none (scratch at -16.9 LUFS) | **-14.5 LUFS integrated**, measured as dual-mono (how a mono narration plays in Remotion). Gentle limiter, sample ceiling -2.5 dBFS | the mix lands at YouTube's -14 reference without the voice being pushed |
| Track level | -20 LUFS | **-18 LUFS** + per-chapter trim (A) | at -20 the speech-band margins were 22–40 dB: room to lift the music 2 dB without masking |
| Under speech | -12 dB | -12 dB (kept) | margins after the presence dip are 18.6–38 dB |
| In pauses | -6 dB | **-5 dB** | the narration's pauses are 0.3–0.6 s, so the bed barely rises; in pauses it sits 14–20 dB below the voice |
| Presence dip | none | **-5 dB at 1–4 kHz under speech** (zero-phase, so no phase smear) | protects consonants on the four tracks that measured 13–16 dB |
| Leveller | none | above median +3 dB, 3:1, slow | Long Note Two swings ±12 dB and At Rest +7 dB inside their chapters |
| Bed ceiling | none (old mix peaked at +0.5 dBTP) | **-14 dBFS** | Long Note Two's transients stacked on the voice |
| Crossfade | 3 s symmetric, centred on the chapter start | out 2.0 s / in 1.5 s, equal-power, anchored to the card's first word | the new track lands with the card, not halfway into the rehook |
| Ducking | attack about 0.15 s, release about 0.8 s | 0.12 s / 0.7 s | slightly tighter, no audible pumping expected on 0.3 s pauses (**audition**) |
| SFX | none | own stem, never ducked, peaks -19 to -30 dBFS | effects must not dip with the music |

**Result, measured on the rendered preview:** mix **-14.7 LUFS** integrated, true peak **-1.0 dBTP**, LRA 2.3 LU;
voice -14.7 LUFS; music -31.0 LUFS (16 LU under the voice), peak -14.0 dBTP; effects peak -19 dBFS. Remotion sums the
same three stems, so the edit matches. After the final render, re-measure once: AAC encoding can add about 0.5 dB of
inter-sample peak.

## E. Credits (for the video description)

All ten candidate tracks are by Kevin MacLeod, which each file's embedded tags confirm. incompetech's licence page
offers them free under Creative Commons with credit required. The channel's standard credit (CC BY 4.0) is in
`music/CREDITS.md`. The files carry no licence tag, so generate the credits on incompetech before upload. List only
the tracks the final mix uses: the ten below, or with Lightless Dawn and Healing in place of Long Note Two and
Comfortable Mystery 4 if the alternates win. Lightless Dawn and Healing are used anyway, so in that case the list just
gets shorter.

```
Music: "Long Note Two" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Dreamy Flashback" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Investigations" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Unanswered Questions" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "At Rest" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Comfortable Mystery 4" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Dark Fog" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Healing" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Lightless Dawn" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Eternal Hope" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
```

The effects are generated by the channel (`sfx/make_sfx.py`) and need no credit (`sfx/CREDITS.md`).

## F. Production implementation

| Change | File | Backup |
|---|---|---|
| The audio plan (machine-readable) | `audio-cues.json` (new) | none needed; `music-map.json` is kept for the old path |
| Cue engine: line anchors timed from the waveform, holds, smart loops, leveller, presence dip, bed ceiling, voice levelling, SFX stem, preview with stems, clips and measurements, `--alt` audition. Without `audio-cues.json` it behaves exactly as before | `remotion/make_music.py` | `remotion/_backup-2026-11-19/before-audio-v2/make_music.py` |
| Uses `voice/narration-held*.{mp3,json}` when present, else the scratch take, as before | `remotion/make_timeline.py` | same folder |
| Plays `timeline.voice` (the levelled narration) and `sfx.mp3` when the timeline says so; old timelines play as before | `remotion/src/Doc.tsx` | same folder |
| Effects generator and files | `sfx/make_sfx.py`, `sfx/*.wav` (new) | none needed |
| v1 music sheet, map and old bed | `audio-v1/` | |

Steps, in order, once the final voice exists. Nothing here costs money; the paid Sarvam take itself still needs your OK:

```
cd channels/jadtak/remotion
python make_music.py neem-karoli-baba-hanuman-ansh holds --voice <sarvam.mp3> --lines <sarvam-lines.json>   # opens the 29 silences → videos/…/voice/
python make_music.py neem-karoli-baba-hanuman-ansh preview --voice ../videos/neem-karoli-baba-hanuman-ansh/voice/narration-held.mp3 --lines ../videos/neem-karoli-baba-hanuman-ansh/voice/narration-held-lines.json
#   (preview re-applies holds, which are already met, so nothing more is added; check audio-preview/cues-resolved.md and qc.json)
python make_timeline.py neem-karoli-baba-hanuman-ansh    # picks up voice/narration-held.*
python make_music.py neem-karoli-baba-hanuman-ansh       # writes public/…/music.mp3, sfx.mp3, narration-mix.mp3; marks timeline.json
```

The Sarvam lines file must use the scratch format (`[{"i", "start", "end", "chapter"}]`, one row per script line).
`voice/` currently holds the **scratch** take with holds opened, which is what `make_timeline.py` will use until the
Sarvam take replaces it. To swap an alternate track in for good, copy its `alt` block into the chapter in
`audio-cues.json`.

**Tested:** `preview` (main and `--alt 1,6`), `holds`, and the edit path end to end on a throwaway copy, which
produced the three stems and the timeline flags. That copy was then deleted. The edit path was not run on the real
`public/` folder: its `timeline.json` is still the old v2/v3 cut (177 shots), and rebuilding it waits for the 14
pictures.

## G. Quality-control report

**Ready to listen:**
- `audio-preview/preview-mix.mp3`: full 23:13 mix, the main plan.
- `audio-preview/{voice,music,sfx}.mp3`: the three stems.
- `audio-preview/clips/`: 28 14-second clips, one per silence, reduction, effect and chapter change. The quickest audition.
- `audio-preview-alt-1-6/`: the same mix and clips with both alternates (chapter 1: Lightless Dawn, chapter 6: Healing).
- `audio-preview/cues-resolved.md`: every cue, hold and effect hit with its resolved time and how it was found.
- `audio-preview/qc.json`: loudness and per-chapter margins.

**Needs a human ear (in order):**
1. **Chapter 1 bed.** Long Note Two against Lightless Dawn from 150 s (clip `00m00s…` in each preview). Is the
   horror-soundscape cue too threatening, or its pulse too busy, under a dense cold open?
2. **Chapter 6 bed.** Comfortable Mystery 4 (noir) against Healing from 300 s, and CM4's loop seam at about 51 s into the chapter.
3. **Chapter 3 loop seam.** Investigations, about 59 s into the chapter (5:15 + 59 s, about 6:14).
4. **The bead tick itself** (clip `02m08s-X1-from`). Does it read as mala beads, at the right level, at -0.15 left?
5. **X2 and X5 sync.** In L307 and L314 the comma pauses were not clean, so the word boundaries came from energy dips.
   Check each tick lands on its "राम". On the Sarvam take they are re-found automatically.
6. **X7 razor, X8 whistle.** Synthesized placeholders. Keep, replace with a licensed recording, or cut: set
   `"enabled": false` in `audio-cues.json`.
7. **S2 hard cut** mid-line, and **S3**'s 8 s dry stretch. Is either too abrupt or too long?
8. **R1 low-pass** on Dark Fog: darker, or just muffled?
9. **Chapter crossfades:** the 2 s fade-out under each rehook's last words.
10. **Pumping:** listen for the bed rising and falling between short pauses (chapters 5 and 6 sit closest to the voice).

**Unresolved assets and limits:**
- No Sarvam narration yet, so all times are scratch times and Sarvam times are pending. The plan re-times itself;
  re-check items 5 and 7 on that take.
- The 22 script holds lengthen the film by about 13 s. If 22:17 at the Sarvam pace is too long, lower `min_gap` in
  `audio-cues.json → holds` (0.9 → 0.7 halves the addition).
- The razor and whistle are not real recordings.
- No music is new; nothing was generated or bought.
- The credit wording follows the channel's standard CC BY 4.0 line. The exact licence version was not shown on the
  incompetech page I could reach; confirm with its credit generator before upload.
- `public/` was not touched. Its old `music.mp3` from v1 is copied to `audio-v1/music-v1-render.mp3`.
