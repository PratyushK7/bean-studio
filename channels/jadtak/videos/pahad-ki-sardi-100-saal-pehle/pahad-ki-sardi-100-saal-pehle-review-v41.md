# Independent review of script v4.1: "100 saal pehle sardi aate hi pahad ke poore gaon kahan chale jaate the?"

Reviewer: an outside script editor and fact-checker who did not write the script, 9 Dec 2026.

**What I read:**
- **The rules:** the script-base SKILL; the jadtak-documentary SKILL and its references (evaluation, hindi-narration,
  anecdote-engine, chapter-architecture, visual-direction, runtime-templates); voice-jadtak.
- **The work:**
  - every field of `script.json` (129 lines: text, say, beat, facts, frame, frame2, card, prompt, prompt2, visual, visual2);
  - the ledger and the v4.1 plan;
  - the v3 and v4 reviews;
  - the v4 to v4.1 diff (`script-hinglish-source.v4.txt` against the current source).
- **The competitors:** the V1 (13.6M) and V4 (the only hills video) transcripts at their key beats, and V1's top comments.
- **The evidence:** the OCR texts in `research/sources/`, searched with whitespace flattened, and the 2022 PDF, converted with
  pdftotext.
- **The edit tool:** `make_timeline.py`, lines 198 to 241, which show how `frame2` splits a shot and how same-picture shots merge.

**What I ran:**
- `scriptcheck.py`: 0 hard fails, 0 warnings. 129 lines and 1,683 words: 11:58 of narration plus a 20 s end screen, so 12:18 in
  all. The checker tests form only.
- Hold lengths from `scratch/scratch-narration-lines.json` (129 entries), using the brief's rule.
- Prompt hygiene and look-line checks across all 123 prompts (109 distinct frames).
- Word counts, sentence openers, 30-second attribution windows, and ledger-id resolution (all 43 ids resolve).

**How to read the references:** "L12" means line 12 of `script.json`, counting from 1. Times come from the v4.1 scratch
narration. Each replacement gives the Hinglish `text` first, then the Devanagari `say`.

---

## 1. Verdict

| Scorecard | v3 | v4 | **v4.1** | Pass mark | Result |
|---|---|---|---|---|---|
| script-base 10-point review | 7.0 | 7.5 | **7.5 / 10** | 8 | fail (house rule: below 8, rewrite the weak block, not lines) |
| Storytelling (11 dimensions) | 7.1 | 7.6 | **7.6** | average ≥ 8, none below 7 | fail on the average; no dimension below 7 |
| Research (7 dimensions) | 7.4 | 7.6 | **8.1** | average ≥ 8, none below 7 | **pass** |
| Hard fails | 0 | 0 | **0** | 0 | pass |

**Summary.** v4.1 does what it set out to do on the research side.
- **The two misreadings that sank v4's research score are gone:**
  - L78 now pays L13's promise in its own words, without claiming the custom survived where the ban applied;
  - "bina razai" is gone from L64 and L91, and the razai is told from Oakley (L87) and Atkinson (L88, L89). I found both passages
    word for word.
- **Precision:** I checked 42 of the script's 43 claim ids, on about 85 lines, against the source texts. The narration now says no
  more than its sources, apart from three small framings (§5). That earns the research pass.
- **The visual pacing is better:** an average hold of 5.0 s, down from 5.7 s, and a longest hold of 8.7 s, down from 9.7 s.

**It still fails the 10-point review and the storytelling average, for three reasons:**
1. **The stayers' section is still a level list, and v4.1 added a detour to it.** From 7:15 to 8:32 (L79 to L91) the film runs
   warmth, togetherness, blankets, a razai, the word "razai", then millet, joined by signposts.
   - L88 and L89 (the word was avoided before the Gorkhas because it sounded like a royal title) are about a word, not about how
     the stayers kept warm or where the villages went.
   - L89 then jumps to food (L90) with no bridge.
2. **The film loses its "somebody" for five minutes.**
   - "Aap" walks down from Riuni (L43 to L49) and never comes back.
   - Riuni returns once (L65, new and welcome) and is then absent from 5:57 to 11:10.
   - The climax's people are "log" of a whole district.
3. **Section 3 is still 6:10 (52%) and holds two questions:** how the stayers lived, and what happened when the winter failed.
   Inside it, time hops 1910, 2022, 1850, the 1901 census, 1905, before 1790, 1850, 1907–08, 1889 and 2011–18.

**New in v4.1 and worth fixing:** three of the 18 second pictures land against their words:
- L40's second picture shows the Bhabar harvest while the words say they reap after coming home;
- L82's two pictures run in the wrong order;
- L16's second picture shows the second wave just before the narration names the first.

The `alt_titles` field also still offers a "बिना रजाई-हीटर" title that L87 now contradicts.

**What to do.** The fixes in §8 are all cheap:
- **The stayers' block (Fix 1):** cut L88 and L89, split L87, and turn two signposts into small loops.
- **The somebody (Fix 2):** four line edits bring "aap" and Riuni back at the climax and the homecoming.
- **The structure (Fix 3):** move the section seam to L93, which needs no new narration.
- **The pictures (Fix 4):** correct the ones that contradict their lines.

They cut about 15 words, so the narration stays inside the band. With Fixes 1 to 5 and the ledger part of Fix 8, I would expect
the 10-point review to reach about 8.5, storytelling about 8.0 and research about 8.4. That is an estimate, not a score.
Storytelling would sit on the pass line. The lever beyond it is the stayers' list itself.

### As a viewer

The first five and a half minutes are the best writing in this folder, and I wanted the next minute at every seam:
- an empty Riuni guarded by one or two old men;
- a census that lost 36,000 people over one winter;
- a valley where 2 in 100 stayed;
- girls waving a sheet across a valley to call the next village's boys;
- a rich village whose people still walked down with their pots on their heads;
- an old father carried on his son's back;
- the honest twist that most people stayed.

After the midroll the film slows.
- **The goth and the British ban** are a real new twist on the trend's best-known beat.
- **From 7:15 to 8:32 it becomes a list**, and for 11 seconds (8:14 to 8:25) it is about a word.
- **The failed winter of 1907–08 pulls me back in:** rain in January, hope, a dry February, and grain you had to walk down in the
  heat to prove you were hungry.
- **The homecoming lands.**

I would watch it to the end. I would not yet pay a cinema ticket for 7:15 to 8:32.

---

## 2. Measured structure (v4.1 scratch timings)

| Part | Lines | Time | What happens |
|---|---|---|---|
| Hook | L1 to L7 | 0:00 to 0:26 | 1901 stamp; Riuni empty but for one or two old men guarding everyone's goods; the title's question at 0:23 |
| Proof and promise | L8 to L15 | 0:26 to 1:11 | about 5 lakh, then 36,000 fewer; one valley keeps 2 in 100; the road, the house's custom, the failed winter; "from the records" |
| Section 1 "Khaali gaon" | L16 to L38 | 1:11 to 3:23 | two waves; the Bhotias, Tibet trade, snow by mid-November; Byans 3,226 to 68 (1:55); camps; Dharchula; Sherring's Rambang (2:11 to 2:50); Riuni was rich (2:50 to 3:18); "why did it empty?" |
| Section 2 "Neeche ka raasta" | L39 to L63 | 3:23 to 5:48 | its Bhabar fields; "aap" in Riuni sow, pack and walk (3:46 to 4:22); Oakley's road (4:22 to 4:56); Tanakpur; life in the Bhabar; "most stayed" (5:36) |
| Section 3 "Jo ruk gaye" | L64 to L129 | 5:48 to 11:58 | the question; Riuni's old men (5:54); midroll (6:04 to 6:19, 51 to 52%); goth (6:19); the ban (6:35); the 2022 study (6:48); the list (7:15 to 8:32); the hinge (8:37 to 8:44); 1907–08 (8:44 to 10:08); proverb and 1889 (10:08 to 10:35); answer (10:35 to 10:53); 734 villages and the callback (10:53 to 11:22); closing (11:22 to 11:58) |

- **Section lengths:** 3:23, 2:25 and 6:10 (28%, 20%, 52%), with 471, 338 and 874 words. Section 3 is as long as the other two
  together.
- **Band:** 1,683 words, inside the Short band's 1,600 to 1,900. The narration (11:58) sits at the top of 10 to 12 minutes, and the
  video runs 12:18 with the end screen.
  - The runtime has crept up each round: 11:28, then 11:50, then 11:58.
  - Every fix below is word-neutral or cuts words.
- **Pace:** 141 words a minute in the scratch voice.
- **Against the Short template** (`runtime-templates.md` A), the opening beats sit almost exactly in their slots:
  - stamp at 0:00;
  - micro-story 0:05 to 0:26;
  - promise stack 0:47 to 1:06.

  The answer comes at 10:35 and the callback at 11:10, close to the template's 10:00 to 10:50. The closing runs 36 s against the
  template's 10 s, which the owner's closing rule allows.

---

## 3. The earlier reviews' problems: fixed, partly or not fixed

### 3.1 The v4 review's three reasons for failing

| # | Problem (v4 review §1) | v4.1 | Evidence |
|---|---|---|---|
| 1 | Chapter 3's centrepiece joined a British Garhwal ban to houses in former Tehri state, and called a desk review fieldwork | **Fixed** | L75 ("2022 ki ek study, Garhwal ke purane gharon ke baare mein ...") and L78 (repeats L13's promise; "kai pahadi gharon mein") claim only what the two sources share. The ledger's F55 row now says "desk review of secondary sources, not fieldwork" and names Uttarkashi. |
| 2 | "Bina razai" contradicted by Oakley and Atkinson | **Fixed in the narration and ledger; partly overall** | L64 and L91 are clean, and F66 and F67 are added and verified (§5). But `alt_titles[1]` in `script.json` is still "100 साल पहले पहाड़ों में लोग बिना रजाई-हीटर के सर्दी कैसे काटते थे?", and the ledger's own title line and the plan's v4 section (its lines 17 and 49) still say "no razai". |
| 3 | The stayers' section is the competitors' list, and L89 contradicted L90 | **Partly** | The contradiction is fixed: the doctor's line (L92) now follows "Aise ... kat jaati thi" (L91) as a hinge, and L93 carries it into 1907. L86 (far-north dress) and L87 (fodder) are cut. But the list remains in V1's order (goth, togetherness, blankets, coarse grain); L79 still uses V1's wording ("ek-doosre ka saath", V1 7:41); L116 still ends the answer on V1's closing triad (V1 16:29); and L88 and L89 add a detour (§4.1). |

### 3.2 The v4 review's other problems

| Problem (v4 review) | v4.1 | Evidence |
|---|---|---|
| Riuni's carts against the Riuni family's head loads (L37 against L47 and L48) | Not fixed | The optional insert from S1 p. 36's first clause wasn't taken. |
| L36: "paanch hazaar rupaye tak" capped an open figure | Fixed | L36: "paanch hazaar rupaye, ya usse bhi zyada" |
| L118: "March mein" against "March or April" | Fixed | L120: "March-April tak". L119's "March mein khatam nahi hota" is a trivial leftover. |
| L109 dropped "southern parganas" | Fixed | L111: "neeche ke Kumaon ke ...". The line is now 22 words, at the hard ceiling (§4.6). |
| L108: "1889" for the winter of 1889–90 | Unchanged (acceptable) | L110 |
| L101: "nayi naazuk fasal" | Unchanged (fair) | L103 |
| L106: "is mausam" points at the hot weather | Not fixed | L108 follows "garmi mein" (L106, L107), but the proverb is about March and July (§4.6). |
| Long lines (Fix 5) | Partly | L37 went from 21 to 18 words and L106 from 21 to 15. L54 was reworded but is still 19. L16, L57, L82 and L97 weren't trimmed. 13 lines still run 19 to 22 words, against 15 in v4. |
| Weak tags: L3 (F60), L32 (F45), L93 (F48) | Not fixed | Now L3, L32 and L95 (§5). |
| q98 had no family look line | Fixed | |
| q28 said "in Kali Kumaon" | Fixed | "in Riuni, a prosperous village on the Ranikhet cart road" |
| q88 invented fieldwork (a researcher) | Fixed | The house alone, no people |
| q47 (L76) should be a present-day Garhwali villager | Not fixed | Still "a Kumaoni villager" with no sign of the present day, for a 2022 line |
| The comment question (now L123) on the goth doorway q44 | Not fixed | |
| q100 and q43: old men who could be taken for the Riuni old man | Not fixed | v4.1 adds a third one: the elderly priest q106 (§6.3) |
| q97: "empty or lightly laden" is an either/or a model can't draw | Not fixed | |
| L12's q08 has the cattle following, against L47 (optional) | Not fixed | |
| Cards spell "Jad tak" and "Jad Tak" | Not fixed | "Jad tak" in L15, L128, L129; "Jad Tak" in L67, L69, L125 |
| Holds: average 5.7 s, longest 9.7 s | Partly | Average 5.0 s, longest 8.7 s; target 3 to 4 s (§6.1) |
| Ledger Gaps bullet 2 describes narration v4 doesn't have | Not fixed | It still says "The narration says the animals' warmth rose to the floor above", which contradicts bullet 1 two lines up. |
| Ledger Gaps bullet 3 (quilts) | Fixed | Marked as superseded, with the v4.1 note |
| Ledger "Not in this video" lists the ban and the Tibet trade as cut | Partly | A v4 note now says the Tibet trade is used. The F7 "ban ... cut in v3" line and the "Bhotia trade with Tibet ... a whole video of its own" line remain. |
| Ledger F17's excerpt lacks "left behind in the sub-alpine camps" | Not fixed | L85 rests on that clause. |
| The plan said the promises are paid "in chapter 2" | Partly | It now says "chapters 2 and 3, at L70 to L78 and at L93 to L112". Both payoffs are in section 3. The v4 section still has "no razai or heater" (lines 17, 49), "the custom survived the ban by a hundred years" (line 52) and "brass pins, fodder" (line 54). |
| `script.json`'s `answer` and `gain` fields were v3's | Fixed | |
| No v4 evaluation; `eval.md` was v2's | Not fixed | `pahad-ki-sardi-100-saal-pehle-eval.md` is still byte-identical to `eval.v2.md`. |

### 3.3 Long-running problems from the v3 review

| Problem | v4.1 | Evidence |
|---|---|---|
| Chapter 3 is 51 to 52% of the film and holds two questions (v3 §4.8) | Not fixed | 6:10, 52% |
| "Aap" disappears after the walk (roast item 9) | Not fixed | Last at L49 (4:19) |
| No person carries the film; Riuni absent from 4:22 to 11:02 | Partly | L65 (5:54) puts Riuni's old men among the stayers; then nothing until L120 (11:10). |
| A signposted list (roast item 10) | Partly | L79, L82, L87 and L90 still open with signposts. |
| The goth offered as the answer to the cold, with only present-day evidence (roast item 4) | Partly | No line claims the cattle's heat, and the stated warmth is the 2022 paper's (L77). But L66 still promises the goth as "the answer" (§4.4). |
| Echoes of V1 and V4 (roast item 2) | Partly | The ban twist and the 1850 doctor are new to the trend. L79's wording and L116's triad are V1's. |
| A dozen big numbers (roast item 7) | Unchanged, acceptable | About 12 spoken figures. All are rounded and paired, and the exact ones live on the cards. |

---

## 4. New problems in v4.1, most damaging first

### 4.1 The razai block detours and breaks the flow (L87 to L90)

- **L87 holds two sentences joined by a colon:** "Razai bhi hoti thi: 1905 mein Oakley ne likha ki ...". The rule is one spoken
  sentence per line. Sarvam may or may not pause at a colon.
- **L88 and L89 are off the point.** They say the word "razai" was avoided before the Gorkhas because it sounded like the Chand
  princes' title. It is a true, sourced and charming fact, but it is about a word.
  - It doesn't answer how the stayers kept warm (L64) or where the villages went (the title).
  - It adds a fourth century (before 1790) to the most time-hopping section of the film.
  - It raises a question nobody answers: what did they call a quilt before?
- **No bridge.** L89 ends on a royal title, and L90 opens "Khaane mein roz mandua hota ...".
- **The rule.** script-base §5 says: "if a section drifts to something the title didn't promise, cut it, however good it is."
  F67 stays in the ledger for a Chand-raja video.

### 4.2 Three second pictures land against their words (L16, L40, L82)

`make_timeline.py` cuts to `frame2` at the time midpoint of the line's shot (lines 225 to 231), so the second picture must fit
the second half of the sentence.
- **L40.** The second half is "aur March-April mein lautkar fasal kaatte": back home, they reap the hill crop they sowed (S1
  p. 216: "reaping it on their return"). q116 shows "reaping golden wheat ... in the Bhabar in March". The picture says the
  opposite of the line.
- **L82.** The first half is "Odhne ke liye kambal the, aur unke sabse bade bunkar ..." and gets the walking Bhotia (q54). The
  second half is "... wahi Bhotia the, jinhe humne abhi pahad se utarte dekha" and gets a stack of blankets (q123). Swapped, each
  picture meets its words, and q54 (spinning while walking) then leads straight into L83's close-up of the spindle (q55).
- **L16.** q110 shows a lower-Kumaon family with cows, the second wave, on "do badi lehrein". The very next line names the first
  wave, the Bhotias (L17, q13). The viewer sees the second wave before hearing about the first.
- **L107 (optional).** It is mildly reversed: the queue at the grain shed (q128) fits "udhaar ka anaaj bhi tabhi milta", and the
  hot feet (q72) fit "jab aap garmi mein pahad se utarkar".

### 4.3 The `alt_titles` field still offers "बिना रजाई-हीटर"

`script.json` `alt_titles[1]`: "100 साल पहले पहाड़ों में लोग बिना रजाई-हीटर के सर्दी कैसे काटते थे?". If this title is picked at
upload, the video's own L87 contradicts it, and so does the evidence (S6 p. 194). Remove it.

### 4.4 L66 promises one answer; the section gives five

- **The promise.** "Iska jawab ek aisi jagah mein hai ..." presents the goth as the answer to how the stayers got through winter.
- **What follows:** five answers:
  1. the goth, with cooking below;
  2. togetherness;
  3. blankets;
  4. the razai;
  5. food.
- **The evidence.** The goth's only warmth evidence is a 2022 desk review (L77). The 1910 Garhwal gazetteer the script itself
  quotes says cowsheds were by then separate "in most villages" (L74).
- **The fix.** "Iska *pehla* jawab" fixes the overpromise with one word, and it makes the list a sequence the viewer expects.

### 4.5 L122 is a fragment whose nearest verb gives the wrong reading

L120 says the emptiness ended ("khatam ho jaata tha"). L121 says "... aur gaon ke log laut aate". L122 then reads: "Aur un boodhon
ka intezaar bhi."
- By ear, the nearest verb is "laut aate", and "the old men's wait also returned" is wrong.
- This is the film's last emotional line, and the hindi-narration test is a listener half-attending while cooking.
- Saying the verb ("khatam ho jaata") costs three words.

### 4.6 Smaller edit slips

- **L111** is now 22 words, the hindi-narration hard ceiling. It is a correlative clause ("jin parivaaron ke paas ..., unke paas
  ...") with the reveal at the very end.
- **L108's "is mausam"** follows "garmi mein" (L106, L107). The proverb is about March and July, "before the harvests come in"
  (S2 p. 41), and its picture (q73) is a March peach blossom.
- **L112** ("sirf thand se bachna nahi tha") is tagged F37 and F43. Neither says people went down for warmth. F27 does (the Tanakpur
  Bhabar migrants "come down for the winter months for the sake of the warmth"), and F27 is used nowhere.
- **The `visual` field** of every figure card reads "figure card: map", and every map card reads "map card: map". This is a template
  leftover that will mislead an editor.

---

## 5. Fact-check against the source texts

**Sources:**
- S1 = `dli.csl.2925.txt` (Almora gazetteer, 1911)
- S2 = `GarhwalGazetteer.txt` (British Garhwal, 1910)
- S3 = `india.history.resource.469.txt` (Atkinson, vol. II)
- S4 = `wbsl.19297.txt` (Atkinson, vol. III)
- S6 = `holyhimalayareli00oaklrich.txt` (Oakley, 1905)
- S7 = `westerntibetbrit00sherrich.txt` (Sherring, 1906)
- S11 = `iia-2022-dhobekar-gupta.pdf`
- S12 = `in.ernet.dli.2015.53201.txt` (Renny, 1850)

Pages are the printed pages near the passage.

I checked 42 of the script's 43 ids, on about 85 lines:
- 41 against the period texts: every id the brief named (F40 to F50, F54, F55, F56, F59, F60 to F65, F66, F67) and all the
  others;
- F57 against our earlier ledger.

Only F38 (news) wasn't re-checked.

| Line | What the script says | Ids | What the source says | Verdict |
|---|---|---|---|---|
| L1, L9, L10 | 1901 count; about 5 lakh before winter; over 36,000 fewer on 1 March 1901 | F40 | S1 p. 82: "In the autumn of 1900 the total population was returned at 501,938; and on March 1st, 1901 at 465,893." | Matches (36,045). |
| L2, L4 to L6 | Riuni: all winter, only one or two old men, guarding everyone's houses and goods | F45 | S1 p. 83: "Whole villages are emptied of all their able-bodied inhabitants, and in Riuni, for instance, the total cold weather population consists of one or two decrepit old men left to guard the property of the absentees." | Matches. |
| L11, L22, L23 | One valley keeps 2 in 100; Byans, over 3,000 to 68 | F41 | S1 p. 82: "in Byans the figures were 3,226 and 68" | Matches (2.1%). |
| L16, L17 | A 1911 book: two big waves every winter; the first is the Bhotias' | F40, F42 | S1 p. 82: "Two well-defined but quite independent general movements of large numbers of the populace are known. As the winter advances the upper parts of Bhot ... become deserted." | Matches. |
| L18, L19 | Johar, Darma, Byans; trade to Tibet in summer; wool, salt and borax sold in villages on the way and in the lower markets | F52, F53 | S1 pp. 66 to 68: "They dispose of the salt they import from Tibet to the inhabitants of the upper pattis"; "excursions are usually made into the villages on either side of the route which purchase such salt and wool"; "reaches the plains at Haldwani, Tanakpur, or Ramnagar"; pp. 98 to 99 (the pattis); S6 p. 30: "From Tibet they bring chiefly salt and borax" | Matches. |
| L20, L21, L24 | Snow by mid-November; the whole village goes south; women and children wait in camps with the flocks | F42 | S1 p. 82: "By the middle of November the higher villages are buried in snow and the inhabitants ... begin to move southwards. Camps are established at convenient points and here the women and children remain with their flocks and herds" | Matches. |
| L25 | Dharchula becomes many Bhotias' winter base | F24 | S7 p. 22: "the cold weather rendezvous of very large numbers of Bhotias" | Matches. |
| L26 to L30 | Sherring, 1906: the Rambang spot is chosen first in camp; young people sing all night; marriages are arranged; two girls wave a long sheet; it is seen for miles | F54 | S7 pp. 105 to 107: "When the Bhotias are travelling or go to their winter quarters one of the first considerations is to set apart some spot for the Rambang. If girls wish to invite the boys of a neighbouring village to meet them, they wave long sheets, one girl holding one end and another the other end. This waving can be seen for miles, and is really a very pretty custom." | Matches. Leaving out Sherring's judgements ("lewd") is right. |
| L33 to L36 | Riuni was on the Ranikhet road and not poor; an ordinary pakka house cost Rs 300 to 400; some Riuni houses Rs 5,000 or more | F60 | S1 p. 108 (Goudge, quoted): "Huts have been replaced by masonry houses, each of which costs Rs. 300 or Rs. 400. In some of the more prosperous villages, such as Riuni on the Ranikhet cart road there are houses which must have cost as much as Rs. 5,000 or more." | Matches (v4's "tak" fixed). |
| L37 | A handful of carts in the district; Riuni's people earned well carting goods | F60 | S1 p. 36: "In 1898-99 there were only 315 carts in the district"; p. 216: "The Dwarsyun and Riuni people also own carts and make much money by transporting heavy goods between Almora, Ranikhet and the plains." | Matches. On p. 216 "Riuni" is the patti (§10). |
| L39, L40 | Riuni's people also had Bhabar fields; they sowed the rabi, went down in October or November, and came back to reap in March or April | F61 | S1 p. 216: "the people of the two Tikhuns, Riuni, Dwarsyun, Walla Athaguli, Uchyur and Bisaud also have cultivation in the Bhabar, whither they retreat in October or November after sowing their rabi, reaping it on their return in March or April." | Matches (q116 doesn't, §4.2). |
| L41, L44, L45 | The second wave, from lower Kumaon; the rains are over and the fever has passed; hill fields sown before leaving | F43, F61 | S1 p. 83: "as the rains dry up and fever abates very many of the inhabitants of the lower pattis descend to till their rich holdings in the Tarai and Bhabar ... Their ancestral fields in the hills are roughly sown before they depart" | Matches. |
| L47, L48 | The plough bullocks walk ahead, empty or lightly laden; men, women and even small children carry the household goods on their heads | F62 | S1 p. 36: "Very few bullocks have been broken into the cart, even by people living near the cart-roads, and it is a common sight to see a family pursuing its way down a cart-road to its Bhabar cultivation, driving the plough cattle in front, empty or but lightly laden, while the men, women and even the little children bear their household property on their heads." | Matches. The unused first clause explains the cart puzzle (§3.2). |
| L50, L51 | Oakley, an English padri living in Almora, described a road on this side in 1905: crowds of villagers going down in early November | F26 | S6 p. 29: "If the season be autumn, early in November or so, we meet great numbers of villagers going down with their families and household goods to winter in the Bhabar." He describes the bridle path from the Gola, just after leaving "the well-made cart-road that leads to Naini Tal and Ranikhet". | Matches. "Isi taraf ke raaste" is a fair hedge. |
| L52 to L54 | Infants tied on the animals; sometimes a young man carrying his old father down; Bhotia droves on the same road in the same season, with bells | F63 | S6 p. 30: "Chubby infants are also seen tied up and supported on the baggage animals ... occasionally one has met a sturdy highlander carrying his infirm old father on his back ... A different class of travellers on this road at the same season of the year are the Bhoteas ... the noise of numerous little bells tied to the necks of the animals" | Matches. L53's "neeche utarta" infers the direction from the context, which is fair. |
| L55, L56 | One measure: Tanakpur, 5,500 before winter, over 12,000 by 1 March | F44 | S1 p. 83: "the autumn figures for that police circle were 5,515; by March 1st the population was found to be 12,812." | Matches. "Ek hisaab" is honest. |
| L57 | Villagers build branch huts together, roofed with grass and leaves | F28 | S3: "the inhabitants of neighbouring villages in the hills usually canton together and construct for themselves temporary sheds of boughs of trees with roofs of thatch or leaves." | Matches. |
| L58, L59 | Crops; wages from felling trees; the year's salt, sugar, iron and cloth | F43, F25, F46, F29 | S1 p. 83: "many of them spend the winter in the forests with their cattle, earning good wages by felling trees or sawing wood ... the winter is the period when the hillman pays his visits to the Bhabar markets for his year's supply of salt, sugar, iron and cloth." | Matches. |
| L62 | Most of the district's people stayed in the hills | F40 | Inferred: 465,893 of 501,938 were still in the district on 1 March, with the Tanakpur Bhabar inside the district. | A fair inference (about 90%). |
| L70 to L72 | The ground floor is the goth; houses are two-storeyed, of stone with slate roofs; the family sleeps above, the cattle below | F4, F3, F5 | S1 p. 113: "houses of two stories are the rule ... The ground floor is called the goth and is usually tenanted by the cattle"; S4: "lower Story (goth) used for housing the cattle ... The first floor (majhyalo) has a verandah" | Matches. |
| L73, L74 | In Garhwal, they say, a Commissioner banned the custom; by 1910 most villages had a separate cowshed | F64 | S2 p. 65: "The cowsheds are in most villages also removed from the main habitation. Formerly cattle were stalled in the lower rooms of the houses ... This custom is said to have been prohibited by a former Commissioner" | Matches. "Kehte hain" carries "is said". |
| L75 to L77 | A 2022 study of old Garhwal houses: animals outside in summer and inside the goth in winter; many houses cook below in winter to keep the upper floor warm | F55 | S11 PDF p. 5, §3.5: "The use of spaces in the Garhwali houses changes as per weather conditions. On summer days, the cattle are kept outside. However, on winter days, they are kept inside the ground floor space. Usually, the ground floor is used for storage and cattle, but this space is used for cooking to keep the upper floors warm in winter times." The method (PDF p. 2): "This study has been done based on the secondary sources including DMMC reports, research papers and government reports." | Matches. It is told as a study of Garhwal houses, not as fieldwork, and not placed in British Garhwal. "Kai ghar" is a fair hedge. |
| L78 | The custom the British wanted to end still lives in many hill houses | F55, F64 | the two rows above | Fair, with one small widening: the paper says "Garhwali houses", and "pahadi gharon" stretches that to all hill houses. "Aaj bhi" rests on a desk review's present tense. |
| L80, L81 | In 1850 an English doctor was sent to Garhwal to investigate a disease; people live packed together in low, closed houses against the cold | F56 | S12 p. 417: "Their dwellings are generally low and ill-ventilated ... the necessity of their crowding together for mutual warmth and shelter against the inclemency of the weather." His journal places the Garhwal march in May 1850. | Matches. His view that crowding fed the disease is fairly left out. |
| L82 to L86 | The Bhotias are the great weavers; the spindle always turns; the day's march ends about 9 a.m., then the loom; the women left in camps weave; 5 of every 6 blanket weavers are women | F15, F16, F17 | S1 pp. 63 to 64: "The Bhotias are the great weavers of the district ... no Bhotia driving his pack animals along the roads, or northern shepherd tending his flock, is ever seen without his constantly-revolving spindle. As soon as he has finished his march for the day, usually about 9 a.m. ... the Bhotia sets up his loom and spends the rest of the day weaving. Weaving is also the constant occupation of the women and children left behind in the sub-alpine camps"; p. 104: "Blanket weavers number 2,870; of these 2,412 are females" | Matches (84%). L83 makes the "northern shepherd" a Bhotia, which is trivial. |
| L87 | Razais existed: in 1905 Oakley wrote that in winter the family priest received a razai as a gift | F66 | S6 p. 194: "Perquisites at sraddhas given to the purohita for the performance of the ceremonies are cloth, money, rice, etc. In winter he receives a 'razai' or quilted rug, a blanket, and such things." | Matches. "Daan" is a fair word for the perquisite. |
| L88, L89 | The word "razai" wasn't used in Kumaon before the Gorkhas came, because it sounded like the rajas' title | F67 | S3 (footnote to the Chand history): "Similarly the word 'razai' for quilt was never used until the Gorkhali invasion from its likeness in sound to the title 'Raja Rajui' borne by the Kumaon princes" | Matches. On the point, see §4.1. |
| L90 | Mandua every day, with bhat or gahat dal | F10, F11 | S1 p. 58: "Mandua is the staple food of the ordinary rural classes"; S2 p. 41: "The staple foods of the poorer classes are the coarser millets such as mandua and jhangora with the pulses bhat and gahat." | Matches. |
| L92 | The same doctor wrote that this coarse grain wasn't enough for so cold and damp a place | F59 | S12 p. 417: "The food of the majority is bad and insufficient ... the general food consists of the small grains, a poor diet, and not nourishing enough for a cold and moist climate." | Matches. |
| L94, L95 | Wheat sown in October, cut in April; it needed winter rain and snow | F51, F48 | S1 p. 47: "wheat sown in October and reaped in April"; p. 61: after January's rain "the seed which had lain dormant ... now began to germinate"; p. 59: "both the monsoon and the storms of local origin" | Matches. L95's best tag is F37 (p. 59). |
| L96 to L99 | 1907: the winter rain didn't come; the monsoon came late and left early; rice and millet failed; the wheat didn't sprout; clouds but no rain; people lost heart | F47, F49 | S1 pp. 60 to 61: "The rains of 1907 began late and closed very early throughout the centre and south of the district. The kharif therefore was generally an extremely poor crop. The rabi, where sown, failed to germinate, and though the sky was often overcast rain held off and the people began to lose heart"; "the failure of the rice and millet crops in the autumn" | Matches. L96's card generalises "centre and south" to the district, which is harmless. |
| L100 to L102 | The second week of January 1908: rain across the district, snow in places; seed asleep two months sprouted; "hope came back everywhere" | F48 | S1 p. 61: "Good rain or snow fell throughout the district during the second week of January; the seed which had lain dormant in the earth for two months or more now began to germinate ... Heavier rain fell at the end of the month and hope everywhere revived." | Matches. |
| L103 | February and March dry; the new tender crop withered | F49 | S1 p. 61: "February and March however remained dry, and the tender young growth of the crops sown in January withered." | Fair. |
| L104 to L107 | Grain on loan, but not up to the villages; kept at Ramnagar, Haldwani and Tanakpur; only the truly hungry would walk down in the heat; you had to prove your hunger | F50, F65 | S1 pp. 61 to 62: "orders should be met at the foot of the hills and that no grain should be imported into the interior ... an automatic test to separate the really needy ... No man who was not hungry, it was argued, would undertake the wearisome journey to the foot of the hills in the hot weather. Depots were therefore opened at Ramnagar ... Haldwani ... Tanakpur"; "the cash value being recoverable in four instalments ... The system worked excellently" | Matches. The gazetteer's verdict is left out, which is optional. |
| L108, L109 | A Garhwal proverb: when the peach flowers, hunger roams | F13 | S2 p. 41: "There is a proverb that hunger is abroad when the peach is in flower or when it is ripening, that is to say in March and July before the harvests come in." | Matches (half the proverb). "Is mausam" points the wrong way (§4.6). |
| L110 to L112 | 1889; families in lower Kumaon with no Bhabar fields had money but no food; so going down meant escaping hunger too | F37, F43 | S1 pp. 59 to 60: "a complete failure of the usual cold weather storms ... Those inhabitants of the southern parganas who had no Bhabar cultivation found themselves without food, though by no means without money." Relief began in March 1890. | Matches (v4's slip fixed). L112's "thand se bachna" needs F27. |
| L118 | 734 villages emptied completely between 2011 and 2018 | F38 | Ledger: PTI, 9 Dec 2018 | Not re-checked online (§10). |
| L126, L127 | Devotees see Neem Karoli Baba as a form of Hanuman; devotees report he said there was no Baba here | F57 | The Neem Karoli Baba ledger: F9 (established) and F83 (account) | Matches that ledger. It is reported speech, attributed. |

**Lines that say more than their source or misread its context.** Only small framings remain:
- L66 offers the goth as "the answer" (§4.4);
- L78 widens "Garhwali houses" to "pahadi gharon";
- L83 makes the shepherd a Bhotia.

A picture contradicts its line at L40 (§4.2).

**Fact-bearing lines with no id:** none.

**Weak tags:**
- L3: F60 on a scene line ("Ghar hain, aangan hain, khet hain"); F45 fits.
- L32: F45 doesn't place Riuni; F60 does.
- L42 and L112: the warmth half needs F27.
- L95: F37 says it.

**A find for later.** Atkinson's razai footnote (S3) is followed by a note that "the people of Rydni, near Rinikhet" were made the
Chand rajas' palanquin bearers. That may be our Riuni. It isn't used, and I couldn't confirm it.

---

## 6. Visual plan

### 6.1 How long each picture stays on screen

**The rule, as the brief sets it:**
- a hold runs from the start of its first line to the start of the next hold;
- a `frame2` line is two holds, split at the halfway point, which is also what `make_timeline.py` does (line 227);
- consecutive lines on the same frame or card are one hold.

The last line is timed to its own end; the 20 s end screen is separate.

| Measure | v3 | v4 | **v4.1** | Target |
|---|---|---|---|---|
| Holds | 116 | 124 | **144** (121 stills, 23 cards) | about 180 for a 4.0 s average |
| Average hold | 5.9 s | 5.7 s | **5.0 s** (stills 4.9 s, cards 5.5 s) | Short: 3 to 4 s |
| Median hold | 5.6 s | 5.8 s | **4.7 s** | |
| Longest hold | 15.1 s | 9.7 s | **8.7 s** (L10, the 36,045 card) | never more than 15 s |
| Longest still | | 9.7 s | **7.75 s** (L61 to L62, q42) | |
| Holds of 8 s or more | 23 | 16 | **2** (L10 card 8.7 s; L118 card 8.1 s) | |
| Distribution | | | 3 s or less: 7; 3 to 4 s: 23; 4 to 6 s: 73; 6 to 8 s: 39; 8 s or more: 2 | |

- **By section:** 4.7 s, 5.2 s and 5.1 s.
- **The 18 `frame2` halves** run 3.8 to 4.8 s each, which is exactly where the target is.
- **The gap to the target:** there are 34 still holds of 6 s or more, and splitting all of them gives 178 holds at 4.0 s (Fix 6).
  They are L12, L13, L19, L21, L33 to L34, L46, L48, L51, L53, L55, L58, L59, L61 to L62, L66, L71, L73, L74, L75, L76, L77,
  L81, L83, L84, L88, L90, L92, L94, L99, L103, L104, L106, L112, L116 and L123.

### 6.2 Where the 18 second pictures land

**Right:**
- L18 (village, then the summer mart);
- L26 (Sherring, then his hand);
- L28 and L29 (the fire, then two faces; the sheet, then the hands);
- L37 (carts, then the market);
- L50 (Oakley, then over his shoulder);
- L54 (the drove, then the bells: the best cut in the film);
- L57 (shelters, then the roof being tied);
- L78 (the family of 1901 upstairs, then the same custom today, exactly on "woh aaj bhi ... zinda hai");
- L80;
- L87;
- L97;
- L100;
- L111 (coins over an empty plate on "paisa toh tha, par khaana nahi").

**Wrong:** L16, L40 and L82 (§4.2). L107 is optional.

### 6.3 Look lines (the same person looks the same)

| Person | Look line pasted word for word in | Problem |
|---|---|---|
| The Riuni old man | q04 (L5, L65), q05 (L6, L38), q81 (L122) | None in his own prompts. But three other old men could be taken for him (below). |
| The Bhotia trader | q13, q111, q15, q17, q54, q56 | None |
| The Bhotia camp women | q18 (L24, L114), q103 | None |
| The 1850 doctor (from behind) | q51, q122, q53 | None |
| The "aap" family | q28, q33, q98; the father alone in q31 | None (fixed since v4). The homecoming (q80, q81) doesn't use it, which wastes the arc (Fix 2). |
| The house | q85 (L13, L73), q45 | None |

**Real people** are shown from behind or as hands only: Sherring (q20, q112), Oakley (q83, q118) and the doctor. This is correct.

**Risk of mistaken identity.** Three generic old men have no look of their own, and a model will happily give them the Riuni man's
thin white beard and white cap:
- **q100 (L53):** an old father carried *down* the path. If he looks like the Riuni man, who *stays*, the picture contradicts the
  story.
- **q43 (L63, L124):** an old couple on a verandah, two lines before L65 names Riuni's old men.
- **q106 (L87), new:** an elderly priest.

visual-direction says "no one in it may be mistakable for the main person". Each needs a look the Riuni man doesn't have (Fix 4).

### 6.4 Prompt hygiene

- One style prefix, identical in all 123 prompts.
- No Devanagari. None of "archival", "photo", "vintage", "sepia", "caption", "label", "reportedly", "illustration" or "stamp".
- Periods are given as settings ("around 1905"), never as photography.
- Scenes run 17 to 77 words. q112 sensibly asks for "the page unreadable".
- **Three small issues:**
  - q97 (L47) asks for bullocks "empty or lightly laden", an either/or a model can't draw. Its boy "guiding them" carries nothing,
    against L48 ("yahan tak ki chhote bachche bhi").
  - q93 (L33, L34) asks for "a milestone by the road". Milestones carry painted text, and a model will paint gibberish letters on
    it despite "no text".
  - q47 (L76) has no present-day marker for a 2022 line (§3.2).

### 6.5 Pictures that contradict or overstate their line

| Line | Picture | Problem | Change |
|---|---|---|---|
| L40 | q116 | Shows the Bhabar harvest on "lautkar fasal kaatte" | Reaping on a hill terrace in April (Fix 4) |
| L82 | q54, then q123 | The order runs against the words | Swap `frame` and `frame2`, with their prompts and visuals |
| L16 | q110 | Shows the second wave before the first is named | The first wave, close up: laden pack sheep coming down from the snows |
| L123 | q44, the goth doorway | The question is about half the village leaving | q102, the road full of families (a callback to L49) |
| L76 | q47 | "Kumaoni villager", no present day, for a 2022 Garhwal line | A present-day Garhwali villager |
| L53, L63 and L124, L87 | q100, q43, q106 | Old men who could be taken for the Riuni man | Distinct looks |
| L12 | q08 | Cattle following; L47 puts the bullocks in front | Optional: cattle walking in front |
| L37 | q96 | "A line of loaded carts" against "gini-chuni gaadiyan" | Optional: two carts |

### 6.6 Cards

- No source tags, status words or footnotes.
- The figures match the ledger: 501,938; 36,045; 3,226; 68; 12,812 (with 5,515); 2,412 of 2,870; 734.
- The map crops avoid the disputed Kalapani and Lipulekh area: the bounding box stops at 80.8° E, 30.1° N.
- **One owner rule still broken:** "Jad tak" (L15 kicker; L128 and L129 titles) against "Jad Tak" (L67, L69, L125).

**Not checked:** faces. No pictures exist yet (`art/` holds only `frames-prompts.json`).

---

## 7. Scorecards

### 7.1 script-base 10-point review: 7.5 / 10

| # | Item | Score | Evidence |
|---|---|---|---|
| 1 | The title is delivered | 1 | L7 asks the question. The high villages go to camps (L17 to L31) and the lower ones to the Bhabar (L39 to L60), restated at L113 to L116. The failed winter is tied back to going down at L112. |
| 2 | The hook proves the click within 30 s | 1 | L1 to L7, 0:00 to 0:26: a stamp, an empty Riuni, one or two old men guarding everyone's goods, and the question at 0:23. |
| 3 | The introduction answers the burning questions and sets context, stakes and payoff | 1 | L8 to L15, 0:26 to 1:11: the double count (context); 36,000 fewer and 2 in 100 (stakes); the road, the house and the failed winter (payoff); "sarkari record" (the doubt answered). |
| 4 | Simple, spoken language | 0.5 | 82 of 129 lines (64%) have 14 words or fewer, in natural Hinglish. But 13 lines run 19 to 22 words (L10, L12, L16, L26, L29, L54, L57, L81, L82, L84, L87, L97, L111), and L111 sits at the ceiling. L87 joins two sentences with a colon. L26 and L50 use the written appositive "afsar, Charles Sherring, ne". L122 is a fragment that misleads by ear. |
| 5 | One essence | 0.5 | The stayers' section serves a question the script itself raises (L61 to L64) and pays off into the climax (L91 to L93). But L88 and L89 are about a word, not warmth or migration. |
| 6 | The body escalates, joined by open loops | 0.5 | The stakes rise from L93 to L119 (hunger, a false hope, a test of hunger, then loss for good), and the loops are real (L38, L61 to L66, L91 to L93). But L79 to L90 is a level list opened by signposts: "Garmi ka ek aur zariya tha" (L79), "Odhne ke liye kambal the" (L82), "Razai bhi hoti thi" (L87), "Khaane mein" (L90). |
| 7 | Every point answers why, what and how, with evidence, shown | 1 | Every point stands on a named record with its picture written in (L16, L26, L50, L73 to L77, L80 to L81, L96 to L107, L118). |
| 8 | It is a story | 0.5 | Riuni is the frame (L2 to L7, L32 to L49, L65, L120 to L122), and the then-and-now contrast is strong. But "aap" (L43 to L49) never returns, Riuni is absent from 5:57 to 11:10, and the climax's people are "log". |
| 9 | The ending was planned; midroll; closing | 1 | The homecoming lands (L120 to L122). The midroll comes at 6:04 to 6:19 (51 to 52%), right after L66's open loop. Then the comment question (L123, L124), like and subscribe (L125), the next video with hook and curiosity (L126, L127), the sign-off (L128, L129) and a 20 s end screen. |
| 10 | It is edited | 0.5 | L89 jumps to L90 with no bridge; L108's "is mausam" points at the wrong season; L122's fragment; L37 (Riuni owns carts) against L47 and L48 (the Riuni family carries everything on their heads); "Jad tak" against "Jad Tak"; three second pictures against their words. |

### 7.2 Storytelling: 7.6 (fail)

| Dimension | Score | Evidence |
|---|---|---|
| Opening strength | 9 | L1 is a stamp. The Riuni micro-story ends on its question at 0:23 (L2 to L7). The promise stack is done by 1:06 (L12 to L14), then the trust line (L15). Minus: the first spoken sentence is a census sentence; the image arrives at L4 and L5. |
| Curiosity | 8 | Real questions open at L7, L11, L38, L64 to L66 and L91 to L93. The central question is felt, not stated. Minus: L64 is the trend's own question, and the goth (L70) is V1's 4:15 beat and V4's 3:24 beat. |
| Story density | 7 | The band's count is met: the Riuni frame; the Bhotia exodus with the Rambang; the walk (L43 to L54); the goth, the ban and its survival (L70 to L78); 1907–08 (L93 to L107). Something new arrives every few seconds. But L55 to L59 and L79 to L90 are lists between stories. |
| Anecdote quality | 8 | 1907–08 has 9 of the 10 steps, with reveals at the ends of sentences (L96, L99, L101, L103, L107). The walk has sourced reveals (L48, L53) but no turn. The Rambang is a six-step vignette with a payoff line (L31). |
| Pacing | 7 | The textures vary well in sections 1 and 2. One slow patch: the list from 7:15 to 8:32, made 11 s longer by L88 and L89. The closing runs 36 s before a 20 s end screen. |
| Suspense | 8 | Withheld and paid: where Riuni went (L7 to L39, three minutes later); 2 in 100 (L11 to L23); the custom the British wanted to end (L13 to L73, 5:35 later); the failed winter (L14 to L96). |
| Re-hooks | 8 | No gap over 60 s (checker). Hinges at L8, L20, L32, L34, L49, L55, L61, L65 to L66, L75, L92, L93 and L100. |
| Emotional connection | 7 | The Riuni old men open the film, return at L65 (new) and close it (L122). The infant on the pony and the son carrying his father (L52, L53) are its best human moments. The false hope of January 1908 is the low (L100 to L103). But "aap" vanishes after L49, and section 3's people are "log" and "parivaar". |
| Spoken-Hindi quality | 7 | Natural Hinglish, and "Aur/Lekin/Phir" open 9 lines (1 in 14). But there are 13 lines of 19 to 22 words, L87's colon, the L26 and L50 appositives, and L122's fragment. |
| Chapter progression | 7 | Clean handoffs (L38 to L39, L63 to L64) and paid seeds (L13 to L73 and L78; L14 to L96; L54 to L82; L2 to L6, then L65, then L122). But section 3 is 6:10 (52%) and holds two questions, and inside it time hops nine times. |
| Final payoff | 8 | An honest answer (L113 to L116) and a callback that changes the opening (L117 to L122: then the emptiness ended in spring; now it doesn't). Lines worth repeating: L31 and L112. Minus: the answer ends on V1's closing triad (L116), and L122 is a fragment. |

Average: 84 / 11 = **7.6**.

### 7.3 Research: 8.1 (pass)

| Dimension | Score | Evidence |
|---|---|---|
| Claim traceability | 8 | Every fact line has ids, and all 43 ids resolve. Weak tags: L3, L32, L42 and L112 (the warmth half needs F27), L95 (F37). The ledger's "Used in" column still names a section for 23 rows the script doesn't use (for example F1, F8, F18, F27). |
| Source accuracy | 8 | 42 claims checked on about 85 lines, nearly all word for word, and v4's misreadings are gone (L78, L64, L91, L36, L111). What remains are small framings: L66's "the answer" rests on 2022 evidence for a 1901 question; L78's "pahadi gharon" widens "Garhwali houses"; L83's shepherd. |
| Chronology | 8 | Every time jump is stamped. L110's "1889" is the winter of 1889–90. L43's "aap 1901 mein" walk is a composite of the census winter (1900–01), Oakley (1905) and the 1911 gazetteer, which "maan lijiye" covers. |
| Quote provenance | 9 | No quotation marks. L102 gives the book's words in reported form. L127 is reported speech from an `account` row, attributed to devotees. |
| Reported vs established | 8 | Attribution is natural and comes about once a minute (L15, L16, L26, L50, L73, L75, L81, L87, L92, L102, L126, L127). Three 30-second windows sit at the limit of two (L15 to L16, L73 to L75, L126 to L127). |
| Unsupported specificity | 9 | No invented names, numbers, ages, distances or weather. L36's cap and the old "March mein" are fixed (L36, L120). Trivial leftover: L119's "March mein". |
| Missing evidence | 7 | The razai and the 2022 method are now told honestly in the ledger. But Gaps bullet 2 still describes narration that doesn't exist (and contradicts bullet 1); F17's excerpt lacks the camps clause that L85 rests on; Riuni's village-or-patti question isn't logged; and there is no v4.1 evaluation. |

Average: 57 / 7 = **8.1**.

### 7.4 Hard fails

None.
- **Hard fail 9 is at its limit in three windows, which is allowed:** L15 to L16, L73 to L75 and L126 to L127. There are no
  disclaimer phrases.
- **Hard fail 10 doesn't apply.** The midroll and the closing sequence are the owner's own rule (script-base §7).
- **Hard fail 8 is not triggered.** "Ek bimari" (L80) is context, not a promised story, and every loop closes: L0 at L116, L1 at
  L23, L5 at L39, L4 at L91.
- **Not a hard fail, but against the schema:** L87 holds two sentences (Fix 1 splits it).

---

## 8. Ranked fixes, most damaging first

**Word budget.** Fixes 1 to 7 together cut about 15 words and keep the line count at 129: about 1,668 words, about 11:52 of
narration. Every replacement keeps one sentence per line. Pictures don't exist yet and the voice is only the scratch take, so line
numbers can still move.

### Fix 1. Rewrite the stayers' block as a block (L66, L79, L87 to L89)

By the house rule (below 8), this block is rewritten, not patched. Most of it is good and stays: L70 to L78 (the goth, the ban
and its survival), L80 to L86 (the doctor and the weavers), and L90 to L93. Four changes:

| Line | Replacement | Devanagari | Ids | Beat, picture |
|---|---|---|---|---|
| L66 | "Iska pehla jawab ek aisi jagah mein hai, jo aaj bhi pahad ke kai purane gharon mein dikhti hai." | "इसका पहला जवाब एक ऐसी जगह में है, जो आज भी पहाड़ के कई पुराने घरों में दिखती है।" | F55 | rehook, q44 |
| L79 | "Garmi ka doosra zariya bhi, ghar ke andar hi tha." | "गर्मी का दूसरा ज़रिया भी, घर के अंदर ही था।" | F56 | rehook, q50 |
| L87 (now two lines) | "Razai bhi hoti thi." | "रज़ाई भी होती थी।" | F66 | reveal, q107 |
| | "1905 mein Oakley ne likha ki sardi mein purohit ko daan mein razai milti thi." | "1905 में ओकली ने लिखा कि सर्दी में पुरोहित को दान में रज़ाई मिलती थी।" | F66 | explainer, q106 with frame2 q124 |
| L88, L89 | cut | | F67 to "Not in this video" (a Chand-raja story) | q108 unused |

**What this does:**
- **L66:** one word turns "the answer" into "the first answer". That fixes the overpromise (§4.4), and the viewer now expects a
  sequence rather than a list.
- **L79:** it no longer gives away L81's reveal. It drops V1's wording ("ek-doosre ka saath", 7:41) and lets the 1850 record
  deliver the answer at the end of L81 ("... sat kar rehte hain").
- **The razai:** the block keeps the trend-busting fact in four words, a sentence per line, and loses the off-point detour and
  L89's bridgeless jump.

If the owner can't part with the word story, keep one line, not two. But it belongs in a Chand-raja video.

### Fix 2. Give the film its somebody back (L57, L112, L121, L122; pictures q80, q81)

"Aap" walks down from Riuni at L43 to L49 and is never seen again. Four line edits carry the viewer-villager through the Bhabar
and home again, and put Riuni back at the climax's meaning line.

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L57 | "Bhabar mein aap padosi gaon waalon ke saath, tehniyon aur ghaas-patton ke kachche ghar banaate." | "भाबर में आप पड़ोसी गाँव वालों के साथ, टहनियों और घास-पत्तों के कच्चे घर बनाते।" | F28 ("inhabitants of neighbouring villages ... canton together ... boughs of trees with roofs of thatch or leaves") |
| L112 | "Yaani Riuni jaison ke liye, neeche utarna sirf thand se bachna nahi, bhookh se bachna bhi tha." | "यानी रियूनी जैसों के लिए, नीचे उतरना सिर्फ़ ठंड से बचना नहीं, भूख से बचना भी था।" | F37, F43, F61, F27 |
| L121 | "Bhabar mein fasal kat-ti, aur aap apne gaon laut aate." | "भाबर में फ़सल कटती, और आप अपने गाँव लौट आते।" | F43, F61 |
| L122 | "Aur un boodhon ka intezaar bhi khatam ho jaata." | "और उन बूढ़ों का इंतज़ार भी ख़त्म हो जाता।" | F45 |

**Why the lines hold:**
- **L112:** Riuni had Bhabar fields (F61), and in 1889 the families without them had no food (F37). So the line is sourced, and it
  names the film's village at the moment its point lands.
- **L121 to L123:** the "aap" of L43 comes home and the old men's wait ends. One line later "aapke gaon" (L123) becomes the real
  viewer's village, and the sign-off is "apne gaon ko yaad rakhiye". This gives one thread from 3:46 to the last line.

**Pictures:** paste the family's look line into q80 (L121) and q81 (L122), so the family we followed down is the family the old
man greets:
- **q80:** "a Kumaoni hill family: a Kumaoni man in his thirties in a white cap and a brown woollen coat, his wife in a long dark
  skirt, blouse and head scarf, a boy and a girl, and a grandmother in a grey shawl, walking back up a mountain path in spring with
  their cattle and loads, red rhododendron trees in bloom, wide shot, hopeful morning light"
- **q81:** keep the old man's look line, then "... smiling at the gate of his stone house as a Kumaoni hill family: a Kumaoni man
  in his thirties in a white cap and a brown woollen coat, his wife in a long dark skirt, blouse and head scarf, a boy and a girl,
  and a grandmother in a grey shawl, arrives up the path in spring with loaded baskets, medium shot, warm"

### Fix 3. Move the section seam to where the question changes (L39, L64, L93: `chapter` fields only)

| Line | Change |
|---|---|
| L39 | `chapter`: "Neeche ka raasta" becomes "Jo gaye, jo ruke" |
| L64 | remove `chapter` (the question card stays) |
| L93 | add `chapter`: "Jab baarish nahi aayi" |

**The result:** sections of 3:23, 5:21 and 3:14 (28%, 45%, 27%), still three, as the brief and SKILL.md ask.
- **Section 2 holds the title's two sides:** who went, and who stayed. It ends on the doctor's warning (L92), which is a real
  handoff: "a consequence not yet explained".
- **Section 3 is the failed winter,** its meaning and the homecoming.
- **The midroll** stays at 52%, right after L66's loop.

This fixes the "52% and two questions" problem both earlier reviews flagged, with no new narration. The description's YouTube
chapters can be finer: 0:00 Khaali gaon, 1:11 Do lehrein, 3:23 Neeche ka raasta, 5:48 Jo ruk gaye, 8:44 Jab baarish nahi aayi,
10:35 Jawab.

### Fix 4. Pictures that contradict their line, and look-alikes

Each new prompt keeps the channel's style prefix; only the scene changes.

| Frame (line) | New scene (after "Scene:") or change |
|---|---|
| q116 (L40 frame2) | "Kumaoni men and women reaping golden wheat with sickles on a terraced hill field below their stone village in April, bundles from the journey resting at the edge of the field, wide shot, warm". `visual2`: "Back in the hills in April: reaping the wheat sown before they left" |
| L82 | swap `frame` and `frame2` (with `prompt`/`prompt2` and `visual`/`visual2`): the blankets (q123) first, then the Bhotia trader spinning as he walks (q54), which leads into L83's spindle (q55) |
| q110 (L16 frame2) | "close view of a line of laden pack sheep and goats with small twin saddle bags coming down a stony high path at the start of winter, first snow on the slopes behind, medium close shot, steady". `visual2`: "The first wave up close: laden pack sheep coming down from the snows" |
| L123 | `frame` q44 becomes q102 (the road full of families going down: a callback to L49) |
| q47 (L76) | "present day: a Garhwali villager in a woollen jacket leading two cows into the low ground-floor doorway of an old stone-and-timber house at dusk in winter, frost on the courtyard, medium shot" |
| q100 (L53) | "a sturdy young Kumaoni hill man carrying his frail old father, bare-headed and clean-shaven, wrapped in a brown blanket, on his back down a steep mountain path, seen from the side, other travellers behind, medium shot, devotion" |
| q43 (L63, L124) | "an old Kumaoni woman in a dark shawl and her bare-headed, clean-shaven husband in a brown blanket, sitting in the winter sun on the wooden verandah of their stone house, seen from the side, medium shot, calm" |
| q106 (L87b) | "a Kumaoni householder handing a folded cotton quilt and a woollen blanket to a clean-shaven, bare-headed elderly family priest in a white dhoti and an off-white shawl in a stone courtyard on a winter morning around 1905, medium shot, respectful" |
| q97 (L47) | "two plough bullocks walking ahead down a winding hill cart road in early November, carrying only small, light bundles, a man walking behind them with a bundle on his head, wide shot, morning light" |
| q93 (L33, L34) | replace "a milestone by the road" with "a low stone parapet along the road" |
| Cards | "Jad Tak" in L15 (kicker), L128 and L129 (titles) |
| Optional | q08 (L12): cattle walking in front. q96 (L37): "two loaded wooden carts". L107: swap q72 and q128. |

### Fix 5. End the answer on the title's own answer (L115, L116: swap and reword)

| Line | Replacement | Devanagari | Ids | Picture |
|---|---|---|---|---|
| L114 | keep: "Oonche gaon, Tibet ki seema se neeche, deron mein." | | F42 | q18 |
| L115 | "Jo ruk gaye, woh goth ke upar, haath ki buni oon odhkar, ek-doosre se sat kar." | "जो रुक गए, वो गोठ के ऊपर, हाथ की बुनी ऊन ओढ़कर, एक-दूसरे से सटकर।" | F4, F15, F56 | q50 |
| L116 | "Aur neeche ke gaon, Bhabar ke garam jungal mein, apni fasal ke paas." (`closes`: L0) | "और नीचे के गाँव, भाबर के गरम जंगल में, अपनी फ़सल के पास।" | F43, F61, F27 | q37 |

**What this does:**
- The list of three ends on its heaviest item, the film's own reveal (the Bhabar and its fields), as hindi-narration asks.
- V1's closing triad is no longer the last word.
- "... apni fasal ke paas" hands straight to L117 ("Aaj Uttarakhand ke kai gaon phir khaali hain").

I don't recommend the v4 review's optional "unhi Bhotiyon ki buni oon": no source says the midland stayers wore Bhotia-woven
blankets. S1 p. 63 says the northern pattis wove rough blankets "for the use of the weaver and his family".

### Fix 6. Bring the average hold to about 4 s (34 holds)

Give every still hold of 6 s or more a second picture (§6.1). The subjects are sourced, and several reuse existing frames.

| Line (hold) | Second picture |
|---|---|
| L12 (7.4 s) | plough bullocks walking in front, the family's loads behind (F62; also corrects q08's order) |
| L19 (7.0 s) | close: coarse salt poured from a saddle bag into a villager's brass bowl (F53) |
| L48 (7.2 s) | close: a small girl steadying a bundle on her head with both hands (F62) |
| L58 (6.9 s) | hill cattle grazing on green grass at the forest edge in winter (F25: "fodder their cattle on the abundant herbage") |
| L59 (6.8 s) | close: a sack of salt and a bolt of cloth tied onto a pony for the climb home (F29) |
| L62 (7.75 s with L61) | smoke rising from many roofs across a winter valley at dusk (F40) |
| L74 (7.0 s) | the doorway of the separate cowshed, cattle inside, the house beyond (F64) |
| L77 (6.4 s) | close: a pot on three stones, smoke drifting up between the floor planks (F55) |
| L83 (7.2 s) | wide: a shepherd on a high meadow with his flock, spindle turning (F16) |
| L84 (7.4 s) | close: a hand passing the shuttle through coarse grey-brown wool on a simple loom (F16) |
| L90 (6.6 s) | close: a pot of dark gahat dal on a clay hearth (F11) |
| L92 (6.8 s) | close: a bowl of dark millet porridge on a plank floor (F59, F10) |
| L94 (7.5 s) | the same terrace in April: ripe wheat, a sickle at the edge (F51) |
| L99 (6.8 s) | heavy grey clouds over a dry ridge, no rain falling (F47) |
| L106 (6.3 s) | the long road down to the plains shimmering in heat haze (F50) |
| L10, L118 (cards, 8.7 s and 8.1 s) | split each card: the number, then q06 (the census clerk) and q78 (today's houses) |

The rest of the 34 follow the same pattern. Cut on the clause where you can, since the edit splits at the time midpoint.

### Fix 7. Small line fixes

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L108 | "Garhwal mein fasal aane se pehle ke mahino ke liye ek kahawat thi." | "गढ़वाल में फ़सल आने से पहले के महीनों के लिए एक कहावत थी।" | F13 ("in March and July before the harvests come in") |
| L111 (now two lines) | "Tab neeche ke Kumaon ke kuch parivaaron ke paas Bhabar mein khet nahi the." (q91) | "तब नीचे के कुमाऊँ के कुछ परिवारों के पास भाबर में खेत नहीं थे।" | F37 |
| | "Us sardi, unke paas paisa toh tha, par khaana nahi." (q129) | "उस सर्दी, उनके पास पैसा तो था, पर खाना नहीं।" | F37 |
| before L47 (optional, from v4) | "Gaadi ke liye bail kam hi sikhaaye jaate the." | "गाड़ी के लिए बैल कम ही सिखाए जाते थे।" | F62 (add S1 p. 36's first clause to the excerpt) |

**Why:**
- **L108:** it is accurate to the proverb and no longer points at the hot weather.
- **L111:** the two lines take it from 22 words to 14 and 10, and the reveal still ends its sentence.
- **The optional insert:** it answers the cart puzzle (L37 against L47 and L48) with the source's own sentence.

**Retag:**
- L112 and L42: add F27;
- L95: add F37;
- L32: F60;
- L3: F45.

### Fix 8. Bring the documents up to date

- **`script.json`:**
  - delete `alt_titles[1]` ("बिना रजाई-हीटर"), which L87 and S6 p. 194 contradict;
  - replace the "figure card: map" and "map card: map" `visual` leftovers with what is on screen.
- **The ledger:**
  - the H1 title (still "bina razai aur heater");
  - delete Gaps bullet 2;
  - add "left behind in the sub-alpine camps" to F17's excerpt;
  - correct the "Used in" column (23 rows);
  - "Not in this video": F67 (if cut), the F7 line (the ban is used, as F64), and the Tibet-trade line;
  - add a Gaps note on Riuni the village against Riuni the patti (§10).
- **The plan:** in the v4 section, lines 17 and 49 ("no razai"), 52 ("survived the ban by a hundred years") and 54 ("brass pins,
  fodder"); the promises are paid in section 3, not "chapters 2 and 3".
- **The eval:** `pahad-ki-sardi-100-saal-pehle-eval.md` is still the v2 file. Write the v4.1 evaluation (SKILL step 9).

---

## 9. What is genuinely fine (don't touch)

- **The hook and promise stack (L1 to L15).** It is the channel's own and precise, and it proves the click by 0:23.
- **The Bhotia section (L16 to L31).** The Rambang sheet "seen for miles" and "Barf ne unke gaon chheen liye the, unka gaana nahi"
  (L31) are the film's best minute, and they are faithful to Sherring without his judgements.
- **Riuni's prosperity twist (L32 to L39),** and the walk (L43 to L54). Every human detail checks out word for word.
- **"Ek baat ulti hai" (L61 to L63).** It is the honest correction the trend never makes.
- **The goth, the ban and its survival (L70 to L78),** now told without overreach. L78 repeats L13's promise in its own words.
- **The hinge into 1907 (L91 to L93),** and the 1907–08 story (L96 to L107): ten steps, reveals at sentence ends, and the grain
  correctly a loan.
- **1889 and L112.** The film's thesis: going down was escaping hunger too.
- **The callback (L117 to L122),** the midroll (L67 to L69) and the closing (L123 to L129), all to the owner's rules.
- **Prompt hygiene.** Real people are shown from behind, and the cards carry no source tags.

---

## 10. What I could not verify

- **Faces.** No pictures exist yet, so I couldn't run the contact-sheet check. Only the prompts were checked.
- **The audio.** I used the scratch timings but didn't listen. I could not see where in each sentence the `frame2` cut falls,
  because the timings are per line. TTS risks are predicted, not heard: "रमबंग" (L27, L28); the pause in "पादरी, ओकली, ने" (L50);
  and L87's colon.
- **Rambang.** I couldn't confirm the Rung community's own name and pronunciation for it. Sherring wrote "Rambang".
- **Riuni.** S1 uses the name for a village (pp. 83, 108) and for a patti of Barahmandal (p. 216), and the carts and Bhabar fields
  come from the patti passage.
  - "Riuni ke log" covers both, but I couldn't confirm the village lies in the patti.
  - I also couldn't confirm whether Riuni was in "the west of Barahmandal", which S1 p. 61 names with Pali as "the most seriously
    affected tract" of 1908. If it was, it would put Riuni inside the climax. Worth a look; not usable until confirmed.
- **"The people of Rydni, near Rinikhet"** as the Chand rajas' palanquin bearers (S3, footnote): possibly our Riuni; unconfirmed
  and unused.
- **F38** (734 villages): I took the ledger's PTI row and the v4 reviewer's online check; I didn't re-check online.
- **F57:** checked in the Neem Karoli Baba ledger, not in the books behind it.
- **V2 and V3** weren't re-read; I spot-checked the V1 and V4 transcripts.
- **The Commissioner.** S2 names neither him nor the date of the ban ("a former Commissioner"), so the script rightly doesn't
  either.
