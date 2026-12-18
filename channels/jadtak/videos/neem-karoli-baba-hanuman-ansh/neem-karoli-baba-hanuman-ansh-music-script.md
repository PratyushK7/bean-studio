# Background music script: क्या नीम करोली बाबा सच में हनुमान जी थे?

> **Superseded** by `neem-karoli-baba-hanuman-ansh-audio-plan.md` (audio plan v2: BGM, SFX, silences, mix, built by
> `remotion/make_music.py` from `audio-cues.json`). This first draft is kept for reference; a copy is in `audio-v1/`.

Based on script v4 (319 lines, 3,091 words). Times are from the scratch-narration timing (1,373 s, 22:53). The Sarvam take will run shorter, so re-read the cue points against the real narration before the timeline is built.

## Approach

- **One motif:** a wooden mala bead tick. It is planted in chapter 1 at the fingers line and paid off at the ending. The skill allows effects only for objects the story names. Beads are named in the script, so this is the one allowed effect.
- **Bed:** one library track per chapter, as already set in `music-map.json`. `remotion/make_music.py` levels each track to -20 LUFS, drops it 6 dB in pauses and 12 dB under speech, and crossfades at each chapter start (3 s). Short tracks loop automatically.
- **Silence is a tool:** the bed drops out before four reveals and once after the most emotional line.
- **No music under the CTA's last words:** the bed comes back gently at the end, after the question to viewers.

## Chapter bed

| # | Chapter | Start | Length | Track | Length of track | Mood | Note |
|---|---|---|---|---|---|---|---|
| 1 | एक प्रोफेसर, एक सवाल | 0:00 | 3:13 | Long Note Two | 7.7 min | Mystery, drone | Opens sparse. Its onsets are high, so drop it to -3 dB under the first 30 s if it feels busy |
| 2 | एक लड़का, कई नाम | 3:13 | 1:59 | Dreamy Flashback | 2.1 min | Childhood, wistful | Fits the roof and the broken-pot stories |
| 3 | गुफा, साँप और एक ट्रेन | 5:12 | 1:53 | Investigations | 1.6 min | Tension, then release | Loops once. The train whistle is the only effect here |
| 4 | एक ही समय, दो जगह | 7:05 | 1:49 | Unanswered Questions | 2.8 min | Puzzle | Barber and two lives. The razor is the only effect allowed |
| 5 | कैंची: जहाँ कुछ नहीं था | 8:54 | 2:27 | At Rest | 3.4 min | Open, still | Kainchi place opening. No bhajan, just the bed |
| 6 | अमेरिकी डॉक्टर और एक भविष्यवाणी | 11:21 | 1:46 | Comfortable Mystery 4 | 1.3 min | Warm, hopeful | Loops once. The Larry prophecy |
| 7 | कंबल वाली रात | 13:07 | 1:50 | Dark Fog | 4.0 min | Dread, low | The blanket night. Lowest bed in the film |
| 8 | बाबा ने ख़ुद क्या कहा | 14:57 | 2:54 | Healing | 8.7 min | Warm, devotional | Dada's account. Keep the bed lower under the quote card |
| 9 | वृंदावन, सितंबर 1973 | 17:51 | 2:11 | Lightless Dawn | 6.3 min | Grief, quiet | The hospital and the pyre |
| 10 | जो देर से पहुँचा | 20:02 | 2:51 | Eternal Hope | 4.7 min | Resolve, then warmth | Jobs, the diary, the ending. Holds to the last line |

## Cue sheet (key moments)

Times are the scratch-narration start of the line. Quotes are the script's own text.

| Time | Line | Music action | Effect |
|---|---|---|---|
| 0:27 | "मैं कौन हूँ?" | Bed drops to silence for 0.8 s before the line, returns under it | none |
| 1:31 | "घंटी बजी, बत्ती जली, और मशीन रुक गई।" | Bed cuts out for 1 s at "मशीन रुक गई", then returns under the chest-pain line | none. No bell here |
| 2:05 | "उनकी उँगलियाँ, हर वक़्त अँगूठे पर चलती रहती थीं।" (plant) | Bed low | **Bead tick:** one soft tick about every second for 4 s, then gone. It is a habit, not a beat |
| 3:47 | "दस-ग्यारह साल की उम्र में ... रस्सी से बाँधकर छत पर" | Bed at normal level | none |
| 5:08 | "उसी गुफा में, कोई बिना पूछे अंदर चला गया।" | Bed at normal level | none. The snakes are narration only |
| 5:48 | "सीधे फ़र्स्ट क्लास में जा बैठे।" | Bed at normal level | none |
| 6:32 | "ट्रेन उसी पल चल पड़ी।" | Bed lifts slightly | **Train whistle, far**, once, on "चल पड़ी" |
| 7:10 | "नाई परेशान था।" | Bed at normal level | **Razor**, one soft scrape, only under the barber line |
| 9:56 | "पंगत बैठी थी, पूरियाँ तल रही थीं, और तभी घी ख़त्म हो गया।" | Bed at normal level | none |
| 10:53 | "एक सेब गिरा पड़ा था।" | Bed drops to 0.5 s silence before "सेब", returns on the next line | none |
| 13:35 | "थोड़ी देर बाद, बाबा कराहने लगे।" (blanket night) | Bed narrows to the low drone | none |
| 14:05 | "कंबल अजीब तरह से भारी था।" | Bed at its lowest for the line | none |
| 16:08 | "15 जून 1968। कैंची का भंडारा।" | Bed at normal level | none |
| 18:03 | "आज मैं सेंट्रल जेल से हमेशा के लिए छूट गया हूँ।" | Bed drops to 1 s silence after the line | none |
| 18:37 | "जय जगदीश हरे।" | Bed low, under the hospital narration | none. No bhajan recording |
| 19:17 | "डायबिटिक कोमा।" | Bed at normal level | none |
| 19:40 | "चंदन की चिता जली।" | Bed at its lowest | none |
| 20:30 | "पाँच हज़ार डॉलर" | Bed at normal level | none |
| 21:38 | "बाबा ने ख़ुद लिखी।" (rehook) | Silence for 1 s before the line, bed returns on the next line | none |
| 22:10 | "राम, राम, राम, राम।" | Bed under; **bead tick on each "राम"**, four ticks | the motif returns |
| 22:18 | "और बाबा की वे उँगलियाँ, जो हर वक़्त अँगूठे पर चलती रहती थीं?" | Bed low | **Bead tick** as in 2:05, to recall the plant |
| 22:26 | "वे उँगलियाँ माला के मनके थीं।" | Bed low | the ticks settle into a slow count |
| 22:35 | "हर उँगली पर, हर पन्ने पर, बस राम था।" | Silence for 1.5 s after the line | **Last bead tick** on "राम था" |
| 22:43 | "क्या आप कभी कैंची धाम गए हैं?" | Bed back in gently under the question | none |
| 22:53 | end | Bed fades over the last 4 s | none |

## Production notes

- **Credits:** every track used needs its line in the video description, from `music/CREDITS.md`. All ten tracks are Kevin MacLeod (CC BY 4.0).
- **Nobody has auditioned these pairings.** The moods come from track names and measurements (`music/_analysis.json`). Before lock, someone needs to listen to each chapter once with the scratch narration, and swap any track that fights the line.
- **Visual cues only where the picture supports them:** the bead ticks coincide with the fingers picture (m24, the close-up on the blanket). If that picture is not ready, the ticks still work, because they are audio.
- **Nothing to add to the bed:** no bhajan vocals, no temple bells in the bed, and no added sound for the miracles. The miracles stay in the narration, as the script states them.
- **Open:** the chapter 1 track may be too busy for a cold open. Decide after the listen.
