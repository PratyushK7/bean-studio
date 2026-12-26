# Upload notes: इंसान कैसे बना?

**Video:** upload `cut/final-v7-master.mp4`, the v7 cut (27 Dec 2026), the spine rewrite.
- Length 19:43, 1920×1080 at 30 fps.
- Loudness −14.0 LUFS, peak −1.4 dBTP.
- `check_glitches` 0; `check_sound` 0; the voice check passed all 155 lines.

The voice is Sarvam v4-flash `ratan_hi_documentary`. The earlier cuts, up to `final-v5-master.mp4` (the v6 script), are superseded.

**Subtitles:** `voice/insaan-kaise-bana-held.srt`. Upload it as a caption track; it's never burned in.

The upload itself is yours; I don't run it.

## Title and thumbnail

**Title:** `इंसान कैसे बना? | जब धरती पर चार तरह के इंसान थे | पूरी कहानी`

- It asks the video's own question, in the form that worked on the sardi and Neem Karoli Baba videos.
- The hook phrase is from the ledger: at least four kinds of humans lived at once about 60,000 years ago (F1–F4).

The thumbnails were remade for v7 on 27 Dec 2026. The owner asked for "extra engaging" thumbnails whose words are
relevant to the video and not vague, so each hook is a line the video itself says.
- The art: ChatGPT. A uses the video's own opening shot, the Laetoli footprints (`art/frames/h45`, copied to
  `thumbnail/gpt/images/004-footprints.png`); B and C use `002` and `003`.
- The words: set in code by `thumbnail/thumb.html?v=1..3` and rendered by headless Edge into `thumbnail/final/`.
- All three lead with the topic, "इंसान" in a red box and "कैसे बना?" in white, then add their own hook in yellow.
- The v6 set is in `review/thumbnail-final-v6/`.

| | Thumbnail | The line in the video |
|---|---|---|
| B (publish with this) | `B-2-pratishat-dna.jpg`: "इसका 2% DNA आपमें!", over a Neanderthal looking at the viewer | line 108: about two pages in every hundred of your DNA are Neanderthal (F5). The strongest picture: a face, eye contact, a personal number |
| A | `A-dimaag-nahi-pair-se.jpg`: "दिमाग़ नहीं, पैर से!", over the Laetoli footprints, one print ringed with an arrow | the video's answer, line 143: "न बंदर से, न दिमाग़ से… सबसे पहले बदले पैर" |
| C | `C-bandar-se-nahi.jpg`: "बंदर से नहीं!", over a chimpanzee and an upright ancestor turning apart | step one, lines 12–16: cousins, not ancestors |

Test all three with YouTube's Test & compare. They were checked side by side at phone size (`thumbnail/review-phone.jpg`).

## Description

The chapters come from `python chapters.py` on the v7 timeline (27 Dec 2026).

```
ये क़दम 37 लाख साल पुराने हैं, और जिन्होंने इन्हें छोड़ा, वो न बंदर थे, न इंसान। बचपन से हमने सुना कि इंसान बंदर से बना, और सौ साल तक बड़े साइंटिस्ट्स मानते रहे कि इंसान पहले दिमाग़ से बना। दोनों बातें ग़लत निकलीं। तो बंदर जैसा एक जीव इंसान बना कैसे? पहले क्या बदला, और उस एक बदलाव ने आगे क्या-क्या बदल दिया? सात क़दमों में इंसान बनने की पूरी कहानी, और सातवाँ क़दम आज भी आपके अंदर है।

How did humans come to be? Not from monkeys, and not brain first: step by step, feet first. Piltdown and the Taung child, Lucy and the Laetoli footprints, the first stone tools, the brain's energy bill, the toothless old man of Dmanisi, Attirampakkam in Tamil Nadu, Jebel Irhoud, the walk out of Africa along India's coast, Neanderthal and Denisovan DNA, Denny, and what they left inside us.

अध्याय
0:00 37 लाख साल पुराने क़दम
1:14 पहला क़दम: क्या इंसान बंदर से बना?
2:44 दूसरा क़दम: पैर, दिमाग़ नहीं
6:22 तीसरा क़दम: ख़ाली हाथ
8:08 चौथा क़दम: महँगा दिमाग़
10:25 पाँचवाँ क़दम: अफ़्रीका से भारत
12:24 छठा क़दम: जब हम दूसरे इंसानों से मिले
14:59 सातवाँ क़दम: संगम
17:31 जो आज भी आपके अंदर है

इस वीडियो की तस्वीरें AI से बनी हैं (कलाकार की कल्पना), और नक़्शे व ग्राफ़िक्स अंदाज़न हैं। हर तथ्य नीचे दिए स्रोतों से लिया गया है।

मुख्य स्रोत: J. S. Weiner, The Piltdown Forgery (1955); R. Dart, Nature (1925) and L. Berger, AJPA (2006) (Taung, eagle); Brunet et al. 2002 (Toumaï); Raichlen et al. 2010 (Laetoli footprints); Sockol, Raichlen and Pontzer 2007 (walking energy); Harmand et al. 2015 (Lomekwi tools); Raichle and Gusnard 2002 (the brain's energy); Lordkipanidze et al. 2005 and 2007 (Dmanisi); Pappu et al. 2011 (Attirampakkam); Hublin et al. 2017 and Richter et al. 2017 (Jebel Irhoud); Green et al. 2010, Prüfer et al. 2014 (Neanderthal genome); Slon et al. 2018 (Denny); Sutikna et al. 2016 (Flores); Higham et al. 2014 (Neanderthal end); Vernot and Akey 2014, Sankararaman et al. 2014; Huerta-Sánchez et al. 2014 (EPAS1); Zeberg and Pääbo 2020 (Covid risk).

#humanevolution #insaankaisebana #neanderthal

Music: "Echoes of Time", "Crypto", "Tempting Secrets", "Heart of Nowhere", "Thunder Dreams", "Lightless Dawn", "Constance", "Mirage", "Oppressive Gloom", "Healing", "Frost Waltz", "Darkest Child", "Lasting Hope", "Morning", "The Escalation", "Mountain Emperor", "Dhaka", "Drums of the Deep", "Long Road Ahead B", "Impending Boom", "Hidden Agenda", "Night Vigil", "Ossuary 6 - Air", "Eternal Hope", "Promises to Keep" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Bansuri: "A Flute's Mourning" by Aakash Gandhi (YouTube Audio Library).
```

Before publishing, generate each Kevin MacLeod credit on incompetech and check it matches the combined line above. If
incompetech asks for one line per track, use the Nanda Devi sheet's format.

**Tags:** `insaan kaise bana, human evolution in hindi, insaan kahan se aaya, pehla insaan, neanderthal, denisovan, lucy fossil, piltdown man, taung child, laetoli footprints, dmanisi, attirampakkam, homo erectus, homo sapiens, manav vikas, इंसान कैसे बना, मानव विकास, पहला इंसान`

## At upload

- **Settings:** Category Education. Made for kids: No. Video language: Hindi.
- **Altered or synthetic content: Yes.** The pictures are realistic AI images; the description says so once, and the maps
  and graphics are marked as approximate.
- **Captions:** upload the held srt and set its language to Hindi.
- **End screen:** the last 20 s. The narration ends with the pitch to the Tibet video. If Tibet isn't out yet, point the
  video element at the shaadi video (https://youtu.be/qQNmBMK38zU) and add a Subscribe element; then make Tibet next, as
  the narration promises.
- **Pinned comment:** `आपको क्या लगता है, इन सात क़दमों में सबसे बड़ा क़दम कौन सा था? (वीडियो के आख़िर में यही सवाल है)`
- **Timing:** publish at 20:00 IST, like the earlier videos.
- **After a week:** read the retention graph. Does the footprints opening hold better than shaadi's 70% at 0:10? Does the
  question at 0:43 and the promised seven steps keep the curve flat through the step changes (the spine's first test)?

## Production record

- **Script v5** (24–25 Dec 2026): rebuilt as a missing-persons investigation after the owner found v4 too boring. Approved
  on "go ahead". The eval's v5 section has the details.
- **Pictures:** 76 ChatGPT stills (`art/frames/`). Five were redone after the check:
  - h43, h69: faces of recently living scientists, now backs and hands;
  - h104, h105, h106: new pictures that fit their v5 lines (the ash band, the Nobel line, the Nagpur skull).
- **Motion scenes:** 17 code-made scenes in `remotion/src/Motion.tsx`:
  - coastline-only maps: the four humans, the routes out of Africa, Toba's ash;
  - drawn scenes: Piltdown's pieces, the tree split, Lucy's 40%, the Laetoli trail, the Jwalapuram layers, the braid,
    Denny's parents, altitude and DNA;
  - the ending tree.
  `motion-lab-insaan` plays them all.
- **Music and sound:** `make_cues.py`, with 27 cues, 16 effects on their words, 15 ambience beds and 16 music moments.
  Speech-band margin is 18.9 dB or more.

- **Script v7** (26 Dec 2026): rebuilt on the spine after the owner rejected v6 as "jumping here and there". One
  question ("बंदर जैसा एक जीव इंसान बना कैसे?"), seven steps, one deep-time clock. It was written by Opus at max
  effort and taken through the ChatGPT review loop (plateau at about 8). Locked in `review/v7-locked/`.
- **v7 production** (26–27 Dec 2026):
  - 38 new pictures, 102 in use;
  - the paid voice: 155 lines, 18.9 min;
  - the sound plan in `make_cues.py`: 30 music cues, 26 effects, 24 beds and 26 music moments. The sound check went
    from 26 problems to 0;
  - the render, `final-v7`;
  - new thumbnails (see above).

## Runbook after the paid voice

The voice is Sarvam bulbul:v4-flash `ratan_hi_documentary`, the owner's pick from the audition on 25 Dec 2026. There is no
`speed_up.py` step.

1. `python channels/jadtak/voice/make_voice.py insaan-kaise-bana` (only after the owner's OK on the cost; about Rs 24).
2. `python make_cues.py` in the video folder, so every word effect lands where Whisper hears its word in the paid take.
3. `python remotion/make_music.py insaan-kaise-bana preview --voice videos/insaan-kaise-bana/voice/sarvam-narration.mp3 --lines videos/insaan-kaise-bana/voice/sarvam-lines.json`
   (run from `channels/jadtak`), then `python remotion/check_sound.py insaan-kaise-bana`. The check must report 0.
4. `python remotion/make_music.py insaan-kaise-bana holds` with the same `--voice` and `--lines`, then
   `python remotion/make_timeline.py insaan-kaise-bana`, then `python remotion/make_music.py insaan-kaise-bana`.
5. Delete `remotion/node_modules/.cache`, then render (in the background, 2-hour limit) to `cut/final-v3.mp4`.
6. `python remotion/check_glitches.py insaan-kaise-bana` must report 0. Then `master.py`, and `python chapters.py` for the
   description.
