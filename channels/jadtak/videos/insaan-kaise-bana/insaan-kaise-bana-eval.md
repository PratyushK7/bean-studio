# Evaluation: इंसान कैसे बना? (v7, 26 Dec 2026)

The newest review comes first; the v1 to v5 sections below are kept as they were. Line numbers (L1–L155) are lines of
`script.json`, and times are estimates at the paid voice's measured speed. I wrote v7 and then reviewed it as a strict outside
editor would, and then took it through ChatGPT's review loop (below). Nobody has heard it read aloud yet.

## Result

- **Checker** (`scriptcheck.py`, saved in `insaan-kaise-bana-check.md`): 0 hard fails, 2 warnings. Both come from the brief itself.
  The checker's length band starts at 2,900 words, and the brief asked for 2,400–2,800 (v7 has 2,743). The checker allows 5
  chapters, and the brief asked for the seven steps plus an opening and an ending (9). There are no spine, clock, "फिर" or joins
  warnings.
- **Connection audit:** 7 of 7 pass.
- **10-point review (mine):** 9.0 / 10.
- **ChatGPT, fresh chats:** 7.2 and 7.4 for the first draft, then 8.0, 8.2, 7.4 and 7.2 for the edited ones. The edited draft won both
  blind comparisons.

The owner's complaint about v6 was "just stating the facts line by line, jumping here and there, very disconnected". The same
measures on both versions:

| Measure | v6 | v7 |
|---|---|---|
| Chapters that open with their question aloud | 0 of 5 | 8 of 9 (the ninth is the opening scene) |
| Switches between calendar years and deep time | 18 | 4 |
| Lines with a calendar year in them | 22 | 5 |
| "kyunki" and "isliye" per 1,000 words (Hindi hits: 1.0–4.6) | 0.4 | 5.8 |
| Lines that start with "Phir" | 9 | 0 |
| Questions asked aloud | 13 | 21 |
| Times the viewer is spoken to (aap, aapke…) | 5 | 31 |

## The ladder: each answer raises the next question

| Step | Question asked aloud | Answer | What it raises |
|---|---|---|---|
| Opening | L8, 0:47: "Toh bandar jaisa ek jeev insaan bana kaise? Pehle kya badla, aur us ek badlaav ne aage kya-kya badal diya?" | promised in L9: seven steps, each making the next possible | L10–L11: the seventh is inside you |
| 1 Alag raasta | L12: "kya insaan sach mein bandar se bana?" | L13: no, the chimpanzee is a cousin | L21: a separate road doesn't make a human; something had to change |
| 2 Pair | L22: "Toh sabse pehle badla kya: dimaag, ya pair?" | L34–L44: the feet, 37 lakh years ago, under a chimp-sized brain | L47–L48: but two feet are slow, and the predators were real |
| 3 Haath | L49: "Itna khatra uthaakar, seedha khade hone se aakhir mila kya?" | L53–L57: free hands, then tools, then new food | L63: now a costly brain could be paid for |
| 4 Dimaag | L64: "Toh kya zyada khaane se hi dimaag bada ho gaya?" | L65–L75: food made it possible, and a half-sized brain already cared for an old man | L81: these feet had now reached India |
| 5 Safar | L82: "Toh kya hum unhi pandrah lakh saal puraane logon ke vanshaj hain?" | L83–L91: no, we come from a village-sized group that left Africa about 60,000 years ago | L95–L97: the world they entered wasn't empty |
| 6 Milan | L98: "Aur jab hum unse mile, toh kya hua?" | L103: they had children together | L118: then why is no Neanderthal sitting on a metro today? |
| 7 Sangam | L119: "Toh baaki sab gaye kahan, aur zinda rehne ki is daud mein sirf hum hi kyun bache?" | L126–L133: they were few, and part of them merged into us | L135–L141: all seven steps put together |
| Ending | L142: "Toh insaan bana kaise?" | L143: not from a monkey, not brain first; step by step, and the feet changed first | L152: the newest step is yours |

## Connection audit (the study's seven checks)

1. **The hook, the title and the ending share one question: pass.** The title is "इंसान कैसे बना?". L8 asks it at 0:47, straight
   out of the contradiction in L5–L7. L142–L143 repeat it and answer it.
2. **Every section opens with its question and closes on an answer that raises the next: pass.** See the table. The steps can't be
   swapped, because each one's cause is the step before it: feet, then hands, then food, then brain, then travel, then meeting,
   then merging.
3. **Lines join by cause or question: pass.** No line starts with "Phir". Nine start with "Aur", 1 in 17 (the study's limit is about
   1 in 15). Every date hangs on the line before it: 1912 on "Isi yakeen mein woh phans gaye" (L24), 1924 on "jab ek asli khopdi
   saamne aayi" (L27), 1976 on "Yeh hum jaante kaise hain?" (L36), and 2010 on "pata kaise chala?" (L104).
4. **One clock: pass.** 70 lakh years are one day, starting at midnight (L18). After a preview in L19 it only runs forward: 11 am
   (L45), just before 6 pm (L76), 11 pm (L84), 12 minutes to midnight (L88), 8 minutes to midnight (L121), midnight
   (L152). Calendar years stay in two blocks: the story from Piltdown to Laetoli (L25–L37) and the reading of the DNA (L107–L109).
5. **Every idea the answer needs is taught with an everyday picture, and doubts are answered aloud: pass.**
   - Pictures: two cousins with one grandfather (L14), the one-day clock (L18), your own wet footprint (L43), mileage (L52), the
     electricity bill (L58–L61), water bottles (L66), one book's torn pages in a heap of raddi (L105–L106), the sangam (L131–L133).
   - Doubts: "toh bandar aaj bhi kyun hain" (L16), "kaise pata chala ki chalne wala seedha khada tha?" (L40), "patthar todne se
     koi insaan kaise ban jaata hai?" (L56), "pata kaise chala?" (L104), "kya humne unhe maar diya?" (L122).
6. **The first minute's plants pay off by name: pass.**
   - The fake skull: L6 → L25, "wahi nakli khopdi… jiski baat shuru mein hui thi".
   - The footprints: L1 → L35, "wahi kadam, jinse yeh video shuru hua tha".
   - The seventh step: L10 → L134, "Video ke shuru mein humne kaha tha…".
   - The four kinds of humans: L11 → L96–L97.
7. **The synthesis and the hand-off to the viewer are both there: pass.** L135–L141 chain all seven steps by cause. L152 hands over
   the last one: "sabse naya kadam aapka hai".

## script-base 10-point review: 9.0/10

| # | Point | Score | Evidence |
|---|---|---|---|
| 1 | One spine | 1 | One question (L8 → L143). One idea, named at the end of every step (L20, L46, L62, L78, L94, L117, L134). One clock (audit 4). |
| 2 | The hook proves the click in 30 s | 1 | L1 is a fact in 3 seconds, L2–L4 show it, and the contradiction starts at 0:23 (L5). |
| 3 | The introduction answers the burning questions | 1 | The payoff (seven steps, one of them inside you) is promised at about 1:00 (L9–L10), and "did we come from monkeys?" is answered at 1:21 (L13). |
| 4 | Simple, spoken language | 1 | 18 words a sentence on average, none over 34. Foreign names are explained as they come: Homo erectus "naam ka matlab, seedha khada insaan" (L67), Homo stupidus "yaani buddhu insaan" (L99). |
| 5 | The body is a ladder | 1 | See the ladder table: the end of every step raises the first line of the next. |
| 6 | The body escalates | 1 | From an old quarrel about a skull, to feet like yours (L44), to your own family (L91), to what is inside you (L108, L134). The promised count comes in order and is put together (L135–L141). |
| 7 | The viewer understands | 1 | Eight everyday pictures and five doubts answered aloud (audit 5). Evidence comes as objects: a knitting needle (L28), a filed tooth (L31), elephant dung (L37), a toothless skull (L72–L73), a pinch of bone powder (L107). |
| 8 | It is a story | 0.5 | Somebody ("aapke purvaj") wanted to stay alive (L21), but they were slow and hunted (L47–L48), couldn't feed a big brain (L61), were cold and toothless (L74) and weren't alone (L95), so each step came. It holds to L141. Half a point lost: the hero is a line of ancestors, not one person to follow for 19 minutes. |
| 9 | The ending was planned first | 1 | The last emotion is the first image: the same footprints (L150–L151), then midnight on the clock (L152). One subscribe ask at 11:44, 60% in, right after the "you are from this family" reveal (L91–L92), with the other human still to come (L93). Then the comment question, like and subscribe, the sign-off and a 20 s end screen. |
| 10 | It is edited | 0.5 | Ten editing passes, two of them on outside notes, and every line checked for its link to the one before. Half a point lost: nobody has heard it aloud. |

## The weakest points

1. **No single hero (point 8).** Dart (L28–L32), the old man of Dmanisi (L72–L77) and Denny (L111–L115) each carry less than a
   minute. "Aapke purvaj" carries the rest.
2. **Three stretches hold most of the facts:** how the DNA was read (L105–L109), why the others vanished (L120–L128) and what their
   genes do in us (L145–L148). They are joined by cause now, but they need the pictures and the voice to breathe.
3. **The genes come after the climax.** The approved spine puts them there. They are now four links (L145–L148) instead of five lines
   of figures, about 45 seconds. Every ChatGPT chat still flagged them, so listen for a dip here first.
4. **It hasn't been heard.** A read-aloud may still move a comma or a word, above all in the longest lines (L42, L99, L101).
5. **It is full length.** About 19:35 at the paid voice's speed, or about 20:05 with music holds like v6's.

## ChatGPT review loop (26 Dec 2026)

Every score came from a fresh chat with the channel's rules in the prompt (`review/prompt-v7*.txt`, replies in
`review/reply-v7*.md`). The drafts it saw are `review/script-*-source.v7a.txt` (first) and `.v7b.txt` (after round 1).

| Round | Draft | Scores | Blind comparison |
|---|---|---|---|
| 1 | v7a | 7.2, 7.4 | |
| 2 | v7b | 8.0, 8.2 | v7b beat v7a, high confidence |
| 3 | v7c | 7.4, 7.2 | v7d beat v7b, medium-high confidence |

v7b, v7c and v7d differ by a few sentences, so the swing between rounds 2 and 3 is the scorer's noise. I stopped there: the notes had
stopped following the edits. 9.5 was not reached.

**Taken, because more than one chat said it and it was right:**
- The subscribe ask no longer interrupts a live question. It moved from after "kya hum unhi ke vanshaj hain?" to after the family
  reveal, and is worded from it (L92).
- The gene section lost its percentages by country and is one chain (L145–L148).
- The electricity bill lost its fifty appliances (L59), the clock its long sum (L18–L19), and the tools their clock reading (L55).
- The old man's moment gets its own short line, "Aur koi kisi boodhe ka khayal rakh raha tha" (L77), and the step's payoff follows at once
  (L78). India comes after it.
- DNA no longer "gets lost in the bacteria's pages", an image that confused (L106).
- The footprints line now says scientists covered them again (L151). Two chats thought the script had made that up.
- "naapa ja chuka hai" became "yeh hum naap sakte hain" (L50), and "sabko chaunka diya" went, as no source says it (L69).

The final text is v7d with two details put back on that chat's advice: the dentist's drill (L107) and "unke chehre se" (L38).

**Not taken, on purpose:**
- "Make the four humans the main story": this was v6's frame, which the owner found disconnected, and it breaks the approved spine.
- "Don't announce seven steps" and "cut the recap": both are in the approved spine.
- "Cut the elephant dung" and "compress Piltdown": the first is the scene people remember (one chat called it brilliant), and the
  second pays off the fake skull in the hook. The dung line was only tightened.
- Rewrites that changed facts, such as Hill noticing the prints without falling, or the old man called a "jeev".

## What the last strict read changed

- **Piltdown's teeth were wrong.** v6 and the draft said they were a chimpanzee's (Wikipedia, from the 1953 exposure). A 2016 DNA
  study shows the jaw and the teeth very likely came from one orangutan. L31 is corrected. It now shows the 1953 lab and the file
  marks instead of the drawn scene, whose label still says "Chimpanzee ke daant" (ledger F111).
- **The genes were a list; now they are a chain.** We were new outside Africa and they weren't (L145), so some of their genes may
  have helped us (L146). The same happened in Tibet (L147). But not every inheritance is good (L148). Good or bad, they still
  walk with us (L149), and that leads back to the footprints (L150).
- **One pronoun said the opposite of what it meant.** "Hum unke vanshaj nahi hain" was followed by "unhi ke vanshajon mein…". L84
  now says "wahin Africa mein".
- **Three claims were a little too sure.** They are now hedged: the coast road to India ("maana jaata hai", L90), ten times as many
  of us ("ek andaaza kehta hai", L127), and how much of the Neanderthal genome survives ("kam se kam paanchvaan hissa", L130).
- **Two side facts were cut:** the 15-kilo stone, and "one lakh years older than we thought" (still on the card at L87).

---

# Evaluation: इंसान कैसे बना? (v1, 23 Dec 2026)

**Checker** (`scriptcheck.py`): 0 hard fails, 0 warnings once the six long sentences were split and the line openings varied.
Line numbers below are script.json lines (L1–L131).

## Storytelling: 8.2 (pass)

| Dimension | Score | Evidence |
|---|---|---|
| Opening strength | 8.5 | The shock is a fact by 0:10: four kinds of humans lived at once (L1–L2). Only us left (L3), their blood in ours (L4–L5), the question by 0:35 (L6). It's not the "close your eyes, 70 lakh years back" scene V2 uses, nor V3's monkey question. The myth is cleared early instead (L13). |
| Curiosity | 8.5 | Six loops, all paid: the fake skull (L8 → L44), the child the bird took (L9 → L48), India's turn (L10 → L95), Toumaï (L15 → L126), brain or feet first (L49 → L63), the title (L6 → L121). |
| Story density | 8.5 | A find with a person and a date every minute: Piltdown, Taung, Lucy, Laetoli, Turkana, Dmanisi, Attirampakkam, Narmada, Jebel Irhoud, Toba, Neander valley, Denisova, Denny. |
| Anecdote quality | 8.5 | Taung has 9 of the 10 steps: the blast, the crates on a wedding day, the brain cast, the knitting needle, 23 Dec, Nature in 40 days, rejection, "Dart was right", then the eagle. Piltdown has 8 and Denny 7. Lucy and Laetoli have 6–7 each, with a human detail apiece (the skipped notes, the dung). |
| Pacing | 7.5 | Two dense stretches. L86–L92 runs Jebel Irhoud, the route and Toba as facts. In L103–L107, the DNA explanations come one after another before Denny. Chapter 2 is the longest, at about 4.5 minutes. |
| Suspense | 8 | Withheld and paid: why the experts refused Taung (Piltdown), what killed the child, whether people survived Toba, who Denny's parents were. |
| Re-hooks | 8.5 | Every chapter ends on a handoff (L20, L50, L72, L97), and rehooks sit at L40, L45, L83 and L108. No gap is over 90 s on the estimate. |
| Emotional connection | 7.5 | The warm moments are human: the toothless old man someone fed (L69–L71), Denny, the "hope of life" name. There's no single protagonist, and the living scientists are faceless by rule. |
| Spoken-Hindi quality | 8 | Long spoken sentences, about 23 words on average. English where people use it (scientist, test, DNA, fossil, survey). One formal stretch: "puraatatvvid", "vilupt". |
| Chapter progression | 8.5 | Where (Africa) → feet before brain → India → the others and us. The stakes rise from bones to our own DNA. |
| Final payoff | 8.5 | An honest four-part answer (L120–L125), then the Toumaï callback that turns the weakest creature into the one listening (L126–L127). |

## Research: 8.2 (pass)

| Dimension | Score | Evidence |
|---|---|---|
| Claim traceability | 9 | Every fact line carries ids F1–F72 with an excerpt. The untagged lines are the question, the framing, the CTA and the sign-off. |
| Source accuracy | 8.5 | Darwin's sentence was checked in the text and kept hedged ("kuch zyada sambhav… kahin aur ke bajaaye"). The four humans at 60,000 years were checked against F1–F3, and H. luzonensis was dropped (dated 134k). Narmada is "the oldest skull found in India", not "the only". |
| Chronology | 8.5 | 7 Myr, 1871, 1912, 1924, 1925, 1947, 1953, 2006, 1974, 1976–78, 3.3 Myr, 1984, 1.8 Myr, 1863, 2011, 1982, 1961, 2017, 70–50k, 74k, 1856, 2008, 2010, 2012, 2015, 2018, 2003, 40k. Discovery dates and deep-time dates are both told in order inside each chapter. |
| Quote provenance | 8 | Darwin was read in the text (2nd ed.). Keith's "Dart was right" comes through Wikipedia. Dart's wedding and needle come from his memoir via three secondary pieces (marked `account`). |
| Reported vs established | 8.5 | The disputes are told as disputes: the split date (L14), Narmada's species and age (L82), the Toba bottleneck (L93), why Neanderthals vanished (L118–L119). The Dmanisi care is "andaaza hai" (L71). |
| Unsupported specificity | 8 | No invented scenes. Two small liberties to watch: "mazaak mein" (the source says a colleague threw the dung; whimsy is the source's word) and "jinhe dekhte hi" (Fuhlrott "reportedly recognized immediately"). |
| Missing evidence | 7 | No full paper read, only abstracts. Dart's and Johanson's own books are lending-only, and automated search was refused. Many rows are Wikipedia (reported). |

## script-base 10-point review: 8.5/10

1. The title is delivered: 1. How humans came to be is answered in four parts (L120–L125).
2. The hook proves the click within 30 s: 1.
3. The introduction answers the burning questions: 1. The monkey myth is cleared by 1:20; the promises name the fake, the child,
   the footprints and India.
4. Simple spoken language: 1.
5. One essence: 1. The origin of life, dinosaurs, Homo naledi and India's later ancestry were left out.
6. The body escalates: 1.
7. Why, what and how, shown: 0.5. *Why* we stood up isn't explained (it isn't settled, and the script doesn't pretend it is).
8. It is a story: 1. Scientists wanted the answer, believed a fake, laughed at the truth, and found it bone by bone, then in DNA.
9. The ending was planned first: 1. One midroll at the start of chapter 4 (L73), a comment question, the Tibet pointer, the
   sign-off and a 20 s end screen.
10. It is edited: 0. One editing round and one read-through; the scratch narration is the only listen so far.

## Fixed in this round (v1a → v1b)

- Six over-long sentences split or trimmed (the eagle, Laetoli, Dmanisi, the midroll, Jebel Irhoud, Denny's fragments).
- Cut: the Croatia detail and the Nobel line (they didn't answer the title); the two Taung critics' lines merged.
- Line openings varied: "Aur" from 12 to 1, "Lekin" from 9 to 7.
- Accuracy: Darwin's quote kept his hedge; the comment line is beat `cta`.

## v2 (24 Dec 2026): changes from the retention study

The changes follow `channels/jadtak/research/retention-2026-12-23.md`:
- **The shock in the first sentence, under 5 s:** "Saath hazaar saal pehle dharti par ek nahi, kam se kam chaar tarah ke
  insaan…". "Aaj inmein se sirf ek bacha hai: hum." is now a 2-second line.
- **The question is asked once**, without the three-part list.
- **Framing compressed:** three promise lines became two, and the faith line and the "buried story" line became one. About
  25 seconds less before the first story.
- **Links to today:** the Taung skull is kept at Wits, with the eagle's marks still visible (F73), and the Narmada skull is
  "Nagpur mein rakhi" (F74).
- **One honest promise of the end at the end of chapter 3** ("woh do centimetre ki haddi…"), paid off by Denny (loop L6).
- **The dense route stretch now holds a "you" line** ("aap bhi, isi toli ka vanshaj"), and Toba enters as a rehook
  ("ek aafat aayi").
- The checker shows 0 hard fails and 0 warnings. v1b's scratch narration ran 21.2 min, with chapters at 0:00, 3:05, 8:03,
  11:55 and 16:06. v2's scratch also runs 21.2 min, with chapters at 0:00, 2:41, 7:50, 11:51 and 16:05. With real timings
  the checker still shows 0 hard fails and 0 warnings.

## ChatGPT review loop (24 Dec 2026): v2 7.2, v3 7.1, v4 7.0, a plateau

Each round ran in a fresh chat through neo (`review/prompt-v*.txt`, replies in `review/score-v*.md`).

- **v2 → 7.2.** The middle reads like a run of finds; Piltdown/Taung runs long. It also flagged the Sherpas called Indian,
  "jahan na pakaane ko aag thi" (not in the source) and the Tibet pointer.
  **v3:** Piltdown and Taung compressed by 7 lines (the coconut and the "Europe" line cut, the setups merged); Johanson and
  Laetoli one line each; the India stretch turned into a question ("Toh yeh auzaar banaaye kisne?"); Denny told in beats;
  Sherpas fixed per F6; the Dmanisi line keeps to F42 and gets a breath; "lagbhag har" for the 2%.
- **v3 → 7.1.** Asked for the 2 cm bone as the main mystery from the open, the eagle stated as an inference, Toba as one
  question, and room for the walking-first reversal.
  **v4:** the open promises the fake skull and "do centimetre ki haddi… jiske maa aur pita do alag tarah ke insaan the"
  (L6 opens at L8); "hum Bharatiyon" for the DNA line (F5, F6); "andaaza hai" for the eagle; Toba merged and asked
  "Toh kya raakh mein dabe Bharat mein koi insaan bacha?"; the reversal split into its own line and card; the Tibet
  pointer bridges ("usi Denisovan gene ke sahaare duniya ki chhat par bas gaye; lekin…").
- **v4 → 7.0.** Its top demand (Denny as the early mystery, parents withheld) was already in v4 lines 7–8. Every round's
  core note is the same: a history rather than one continuous story, which a single protagonist would fix and the
  channel's rules rule out. One fair point applied: "first to leave Africa" now reads "Ab tak ke saboot kehte hain…".
- Not taken, on purpose: cutting the Manu/Adam line (round 1 kept it, round 2 cut it), cutting the dung scene (kept as one
  line: vivid scenes are where the curves bump) and cutting "woh shaakha is waqt yeh kahani sun rahi hai" (round 1 named it
  the personal turn, round 2 called it over-written).
- v4: 126 lines, 2,904 words, 0 hard fails, 0 warnings; about 18:53 at 160 words a minute (v2 ran 145 a minute, so about
  20 minutes).

## v5 (24–25 Dec 2026): rebuilt after the owner found v4 "too boring"

- **Diagnosis:** v4 had no engine. It was a survey of finds in date order ("Saal 1912…", "Saal 1924…"), with names and dates
  piling up and nothing carrying the viewer from one find to the next. That's the report style that loses viewers on every
  earlier curve.
- **The engine:** a missing-persons investigation. Three kinds of humans vanished; the clues lie across the world; "iska
  aakhri saboot aapke apne andar hai".
  - Chapters are numbered clues (Pehla saboot: ek jhooth / Doosra saboot: raakh mein kadam / Teesra saboot: Bharat ki mitti /
    Chautha saboot: hamara khoon), and each one overturns the one before.
  - The first sentence is personal: "Aapke sharir mein ek aise insaan ka DNA hai, jo chaalis hazaar saal pehle is dharti se
    mit chuka hai."
  - India is a whodunit: tools 15 lakh years old, the Narmada skull, Toba's ash. Someone survived, and nobody knows who.
  - The twist: they never fully left; they're in you.
- **Other changes:**
  - Fewer names and dates.
  - A question every few lines.
  - Three ledger beats added: the 1856 bones thrown out as a bear's and called a "flat-headed tribe" (F56, F57, F71); Denny's
    mother related to Croatian Neanderthals (F63); the Flores "Hobbit" found while searching for the route to Australia (F67).
  - Manu/Adam and the Darwin quote card cut.
- **Numbers:** 146 lines, 2,431 words, 0 hard fails (the only warning is the band's length floor, on purpose). The scratch
  narration runs 17.2 min, with chapters at 0:00, 1:11, 5:06, 8:39 and 11:23.
- **Sound** (`make_cues.py` → `audio-preview/preview-mix.mp3`, 17:53 with the music moments):
  - 27 music cues, chosen by composer tags, with the bansuri motif three times;
  - 16 effect cues on their spoken words;
  - 15 ambience beds;
  - 16 music moments, and silence before "Aur pita, Denisovan".
  - Words keep 18.9 dB or more of margin over the music and effects.
- **ChatGPT, fresh chat:** 7.2 again (`review/score-v5.md`). Its main structural note asks for the investigation structure
  v5 already has, which confirms its overall score doesn't track this script. One fair point was applied: the Denisovan line
  now says "kai logon mein… halke nishaan" (F6). The preview narration still has the older wording of that one line.

## Still to do

- The owner's listen of v5 with music, and their read (their reaction outranks the scores).
- Thin spots, if the owner wants them strengthened: L86–L92 and L103–L107 (dense facts).
- The Tibet pointer (L130) assumes Tibet goes out first. If this video goes first, point to Nanda Devi instead.
- Packaging: thumbnail variants (plan, section 9) and the title test.
