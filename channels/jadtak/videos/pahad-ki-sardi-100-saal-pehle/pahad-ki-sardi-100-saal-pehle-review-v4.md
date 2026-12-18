# Independent review of script v4: "100 saal pehle sardi aate hi pahad ke poore gaon kahan chale jaate the?"

Reviewer: an outside script editor and fact-checker who did not write the script, 9 Dec 2026.

**What I read:**
- the rules: script-base SKILL; jadtak-documentary SKILL and its references (evaluation, hindi-narration, anecdote-engine,
  chapter-architecture, visual-direction, runtime-templates); voice-jadtak;
- the work: every field of `script.json` (127 lines: text, say, beat, facts, frame or card, prompt); the ledger; the v4 plan;
  the v3 review;
- the competitors: the V1 transcript (13.6M views) and the V4 transcript (the only hills video), and the top comments of both;
- the evidence: the period sources in `research/sources/` (OCR texts searched with whitespace normalised; the 2022 PDF converted
  with pdftotext).

**What I ran:**
- `scriptcheck.py`: 0 hard fails, 0 warnings; 1,665 words; 11:49.7 of narration plus a 20 s end screen, so 12:09.7 in all. The
  checker tests form only.
- Hold lengths from `scratch/scratch-narration-lines.json`, 127 entries.
- Prompt hygiene and look-line checks across all 103 prompts.
- Two web checks: the 734-villages figure, and the political status of the Barkot/Rawain area in the 1920s and 1930s.

**How to read the references:** "L12" means line 12 of `script.json`, counting from 1. Times come from the v4 scratch narration.
Replacement lines are given in Hinglish with their Devanagari `say`.

---

## 1. Verdict

| Scorecard | v3 (previous reviewer) | v4 | Pass mark | Result |
|---|---|---|---|---|
| script-base 10-point review | 7.0 | **7.5 / 10** | 8 | fail (house rule: below 8 is rewritten, not patched) |
| Storytelling (11 dimensions) | 7.1 | **7.6** | average ≥ 8, none below 7 | fail on the average; no dimension below 7 |
| Research (7 dimensions) | 7.4 | **7.6** | average ≥ 8, none below 7 | fail: source accuracy 6, missing evidence 6 |
| Hard fails | 0 | **0** | 0 | pass, with one borderline line (L90) |

**Summary.** v4 is a real improvement, and the first half is now the best writing this channel has done on any subject.

What improved:
- **Every v3 fact slip I re-checked is fixed:**
  - "sardi ke aakhir mein" (L10);
  - rain as well as snow (L14);
  - where the borax was sold (L19);
  - the Rambang limited to Darma and Byans (L26);
  - Oakley's road hedged (L50);
  - the weaving women placed in the camps (L84);
  - the 1908 grain called a loan (L102, L105);
  - January 1908 named (L98).
- **Riuni is now a real thread with surprising sourced details:**
  - houses worth Rs. 5,000 when an ordinary one cost Rs. 300 to 400;
  - carts in a district with 315 of them;
  - fields in the Bhabar.
- **The walk down has the film's best human moments, all verified word for word:**
  - the plough bullocks walk empty while even small children carry loads (L47 to L48);
  - infants tied on the baggage animals (L52);
  - a son carrying his old father on his back (L53);
  - the Bhotia bells (L54).
- **The structure is fixed in three places:**
  - the goth spoiler is gone, so the midroll's open loop is honest;
  - 1907–08 now pays off the title through 1889 (L108 to L110: going down meant escaping hunger too);
  - no picture holds 10 s or more.

**It still fails, for three reasons:**
1. **Chapter 3's new centrepiece rests on a misread source.** "Rok ke baawajood, sau saal baad bhi ... yeh rivaaj ... zinda hai"
   (L77) joins two different places:
   - **the ban:** the 1910 *British Garhwal* gazetteer says a former Commissioner was said to have banned stalling cattle in the
     house;
   - **the 2022 passage:** it describes Koti Banal-style houses in Uttarkashi (Yamuna valley, near Barkot). That area belonged to
     the princely state of Tehri Garhwal and was never under the British Commissioner;
   - **the method:** the 2022 paper is a desk review ("based on the secondary sources"), not the fieldwork the ledger says.

   No source shows the custom surviving where the ban applied.
2. **"Bina razai" is contradicted by the folder's own sources.** L64 asks how the stayers survived "bina razai aur heater ke", and
   L90 states that the long winter passed "bina razai". But:
   - Oakley (1905, p. 194) records that in winter the family priest "receives a 'razai' or quilted rug, a blanket";
   - Atkinson (vol. II) notes that the word "razai" came into use in Kumaon after the Gorkha invasion;
   - the current title doesn't need the word at all;
   - the trend's own audience remembers quilts: V1's top comment, with 1,200 likes, is about grandmothers' heavy homemade gudadi.
3. **The stayers' section (L78 to L89) is still the competitors' list.** It has V1's order (the animals, "ek-doosre ka saath",
   blankets, coarse grain) and some of V1's words ("sat kar"; V1 7:41, "ek doosre se sat kar sote the"). Then L89 ("this food
   wasn't enough") sits right before L90 ("this is how the winter got by").

**What to do.**
- **Rewrite L64 to L91** as one block. That's about 2:50, and it is what pulls the 10-point review below 8.
- **Line fixes elsewhere:** L36, L37, L54, L104, L109, L118.
- **Pictures:** six prompt fixes and more frames.
- **The documents:** bring the ledger, plan and eval up to date.

With Fixes 1 to 3 below, plus the ledger changes in Fix 8, I would expect about 8.5 / 8.0 / 8.1. That is an estimate, not a
score.

---

## 2. Measured structure (v4 scratch timings)

| Part | Lines | Time | What happens |
|---|---|---|---|
| Hook | L1 to L7 | 0:00 to 0:26 | 1901 stamp; Riuni empty but for one or two old men guarding everyone's goods; the title's question at 0:23 |
| Proof and promise | L8 to L15 | 0:26 to 1:11 | about 5 lakh, then 36,000 fewer; one valley keeps 2 in 100; the road, the house's custom, the failed winter; "from the records" |
| Ch 1 "Khaali gaon" | L16 to L38 | 1:11 to 3:23 | two waves; the Bhotias, their Tibet trade, snow by mid-November; Byans 3,226 to 68 (1:58); camps; Dharchula; Sherring's Rambang (2:11 to 2:49); Riuni was rich (2:49 to 3:19); "why did it empty?" |
| Ch 2 "Neeche ka raasta" | L39 to L63 | 3:23 to 5:49 | its Bhabar fields; "aap" in Riuni sow, pack and walk (3:46 to 4:22); Oakley's road (4:22 to 4:57); Tanakpur; life in the Bhabar; "most stayed" (5:39) |
| Ch 3 "Jo ruk gaye" | L64 to L127 | 5:49 to 11:49 | the question; midroll (6:02 to 6:16, 51 to 52%); goth (6:17); the ban (6:33); the 2022 study (6:46); the list (7:10 to 8:30); "Bas ek shart thi" (8:36); 1907–08 (8:49 to 10:01); proverb and 1889 (10:01 to 10:27); answer (10:28); callback (10:45 to 11:13); closing (11:14 to 11:49) |

- **Chapter lengths:** 3:23, 2:26 and 6:00. Chapter 3 is still 51% of the film and still holds two questions: how the stayers lived,
  and what happened when the winter failed. L110 now joins the two.
- **Band:** 1,665 words, inside the Short band's 1,600 to 1,900. The narration (11:50) is inside 10 to 12 minutes; with the end
  screen the video runs 12:10. The fixes below cut about 50 words.
- **Against the Short template** (`runtime-templates.md` A), the timings line up well:
  - the stamp at 0:00;
  - the micro-story ends on its contradiction at 0:24;
  - the promise stack runs 0:47 to 1:06, about 15 s late, which is acceptable;
  - stories 1, 2 and 4 sit in their slots;
  - the answer comes at 10:28 and the callback at 11:01.

  Story 3's slot (6:00 to 7:45) runs on into the list to 8:30.

---

## 3. The v3 review's problems: fixed, partly or not fixed

### 3.1 The 13 roast items (v3 review §3)

| # | Item | v4 | Evidence |
|---|---|---|---|
| 1 | A nostalgia title hiding a research paper | Fixed | L1 to L60 deliver the migration title. L64 still re-asks the old title's question as a sub-question. |
| 2 | A copied, pre-spoiled hook, and the "animals are the heater" twist | Partly | The spoiler is gone: L13 and q85 now show a house at dusk with no animals. The ban twist (L72 to L77) is new to the trend. But the goth reveal (L69 to L71) is still V1's 4:15 reveal, L78 to L89 follow V1's list, and L114 restates V1's closing triad (16:29, "jaanwaron ki garmi ... ek doosre ka saath"). |
| 3 | A bibliography in the first minute | Fixed | One trust line (L15). The L16 source card is now a picture (q89). |
| 4 | An unsourced cattle body-heat claim | Partly | L88's "Goth ki garmi ... yahi unka heater tha" is gone. The warmth now stated is the 2022 paper's (cooking below, L76). But L65 ("Iska jawab ek aisi jagah mein hai") and L114 ("jo ruk gaye, woh goth ke upar") still offer the goth as the answer to the cold. The only warmth evidence is a present-day Uttarkashi passage. |
| 5 | Oakley's oak-log fire; dried pumpkin flour | Fixed | Both cut. |
| 6 | "The biggest jugaad" when about 1 in 10 moved | Fixed | L61 to L63. |
| 7 | A dozen big numbers | Partly | About 11 figures are spoken (L9, L10, L11, L22, L23, L35, L36, L56 twice, L85, L116), plus about 12 years, and three come in the first 46 s. The money figures earn their place. |
| 8 | A drought report replacing the cold story | Fixed | 1889 (L108 to L110) ties the failed winter to why families went down. |
| 9 | No person to care about | Partly | Riuni is the thread, and the walk has real people (L47 to L54). But nobody has an arc, the "aap" family vanishes after L49, and Riuni is absent from 4:22 to 11:02. |
| 10 | Signposting | Partly | The four-item summary card is gone. The list remains: "Garmi ka ek aur zariya tha" (L78), "Odhne ke liye kambal the" (L81), "Chaara pehle se jama hota" (L87), "Khaane mein roz mandua hota" (L88). |
| 11 | A sad ending followed by "like kijiye" | Fixed | The ache (L115 to L117), then the homecoming (L118 to L120), then the closing. |
| 12 | A sign-off copied from V1 | Fixed | L122 "Neeche comment mein apni kahani likhiye"; L113's thesis line is cut. |
| 13 | Pictures holding 9 to 29 s | Partly | The average hold is 5.7 s (target 3 to 4 s) and the longest is 9.7 s; none is 10 s or more. |

### 3.2 The 12 new problems v3 introduced (v3 review §4)

| # | Problem | v4 | Evidence |
|---|---|---|---|
| 1 | The midroll's open loop was fake (L13 and q09 gave the goth away) | Fixed | L13 now promises the custom; q09 is gone. |
| 2 | Chapter 3 re-created the competitors' payoff | Partly | See roast item 2. |
| 3 | The 1907 climax answered neither the title nor the cold | Fixed | L108 to L110. |
| 4 | "Aap" was two different people | Fixed | L71: "Parivaar upar sota". |
| 5 | Stitched geography (a Kali Kumaon family on Oakley's road, arriving at Tanakpur) | Fixed in the narration | "Aap" now lives in Riuni (L43), L50 says "isi taraf ke raaste", and L55 says "ek hisaab". The q28 prompt still says "in Kali Kumaon". A new stitched geography appears in L72 to L77 (see §4). |
| 6 | Two "cost" beats raised and dropped | Fixed | Rinderpest and the disease view are cut. |
| 7 | "Jama anaaj" had no source | Fixed in the narration | The `answer` field in `script.json` still says "goth ki garmi ... jama anaaj", and `gain` keeps V1's "jawab koi ek jugaad nahi, poora saal tha". |
| 8 | Chapter 3 was 52% of the film with two questions | Not fixed | It is 6:00 (51%) with two questions, now linked by L110. |
| 9 | Pasted look lines caused prompt bugs (q31, q49) | Fixed | New: q98 drops the family's look line (§6). |
| 10 | L82's card had the wrong year | Fixed | L85's card reads "Almora zila". |
| 11 | The plan and ledger were out of date | Partly | See §4.7. |
| 12 | Smaller issues: "sau saal" for 1901, two-sentence lines, "man-rog" | Fixed | L118 now says "Us zamaane mein"; every line is one sentence; "man-rog" is cut. |

### 3.3 The v3 fact-check slips (v3 review §5)

All fixed:
- L10: "sardi ke beech";
- L14: snow instead of rain;
- L21: borax sold in villages;
- L29 to L31: Johar's Rambang;
- L40, L46, L47: Oakley's road;
- L82: the women weavers placed in villages instead of camps;
- L88: the goth as heater;
- L100 to L103: the grain loan;
- the weak tags on L36, L55, L84, L88 and L123;
- January 1908 unnamed.

### 3.4 The v3 scorecard lows

| Dimension | v3 | v4 | Why |
|---|---|---|---|
| Story density | 6 | 7 | The walk and Riuni added full stories, but the stayers' list remains. |
| Emotional connection | 6 | 7 | Real sourced people now (L52, L53), but no arc. |
| Source accuracy | 6 | 6 | The old slips are fixed; new misreadings appear (L74 to L77, L64 and L90). |
| Missing evidence | 6 | 6 | The ledger is partly updated; S11's method and place are hidden; the razai evidence is mis-described. |

---

## 4. New problems in v4, most damaging first

### 4.1 The ban and its "survival" join two different places (L72 to L77, the payoff of L13's promise)

- **The ban.** S2 is the gazetteer of *British* Garhwal (1910): "The cowsheds are in most villages also removed from the main
  habitation. Formerly cattle were stalled in the lower rooms ... This custom is said to have been prohibited by a former
  Commissioner" (p. 65). The Commissioner of Kumaon governed British Garhwal only.
- **The 2022 passage.** F55 comes from §3.5 ("Socio-Economic Aspects") of the paper. That section follows §3.3 to §3.4, which
  describe Koti Banal architecture, and the paper places Koti Banal "near Yamuna valley in the Uttarkashi district". Three of the
  paper's four case-study villages are in Uttarkashi (Koti Banal near Barkot, and Sonara and Gona in Rajgarhi); the fourth is
  Khirsu in Pauri. Uttarkashi was part of the princely state of Tehri Garhwal until 1949: in 1930 the Rawain valley near Barkot
  was ruled by Tehri's own Diwan (the Tiladi massacre). It was never under the British Commissioner.
- **The method.** The paper says: "This study has been done based on the secondary sources including DMMC reports, research papers
  and government reports." The ledger calls it "architecture fieldwork". The paper also swaps the Kumaon and Garhwal district lists
  in §3.1 (it says "Kumaon region comprises the districts of Chamoli, ... Uttarkashi"), which is a quality warning.
- **The result.** "Rok ke baawajood, sau saal baad bhi, sardi mein yeh rivaaj kai gharon mein zinda hai" (L77) says more than either
  source:
  - neither shows the custom surviving where the ban applied;
  - L77 also drops L72's "kehte hain" and treats the ban as established.

  L13's promise can still be paid honestly: the British wanted to end the custom, and it is still alive in old hill houses (Fix 1).

### 4.2 "Bina razai" (L64, L90)

- **What the sources say.** S6 (Oakley 1905), p. 194: "In winter he receives a 'razai' or quilted rug, a blanket, and such things."
  S3 (Atkinson, vol. II), in a footnote: "the word 'razai' for quilt was never used until the Gorkhali invasion", that is, it was
  in use after 1790.
- **What the ledger says.** Its Gaps note says the narration "doesn't claim nobody owned a quilt". L90 does claim it: "Aise, bina
  razai aur heater ke bhi, pahad ki lambi sardi kat jaati thi."
- **Why it matters.** The phrase is the old title's hook. The current title doesn't use it, and the trend's audience remembers
  quilts (V1's top comment).

### 4.3 The stayers' section is still the competitors' list, and L89 contradicts L90

**The overlap with V1 (13.6M views):**

| v4 | V1 |
|---|---|
| Goth (L69 to L71) | "sabse bada heater ... jaanwar", 4:15 |
| "Garmi ka ek aur zariya tha, ek-doosre ka saath" (L78), "sat kar" (L80) | "chautha jugaad tha ek doosre ki garmi. Parivaar ke log ek doosre se sat kar sote the", 7:41 |
| Blankets (L81 to L85) | "teesra jugaad tha kambal", 7:23 |
| Coarse grain (L88) | "makka, bajra aur jowar", 10:12 |
| L114: goth, wool, "ek-doosre se sat kar" | V1's close, 16:29: "jaanwaron ki garmi ... ek doosre ka saath" |

L87 (straw stacked in trees) is V4's beat at 2:01.

**What's new to the trend in this section:** the 1850 doctor, the Bhotia spindle, the 9 a.m. loom and the 5 in 6 women weavers.
Those are worth keeping.

**What doesn't belong:**
- L86 describes "Danpur aur Johar jaise uttari ilaake". Johar's Bhotias are people who *left* in winter, and the same page says
  that elsewhere people wore cotton "not sartorially distinguished from the plains men".
- L87's October fodder (F8) is said in S2 of two northern Garhwal pattis only (Dasjyuli and Malli Dasoli).
- L89 ("this coarse food wasn't enough for so cold and damp a place") comes right before L90 ("this is how the long winter got
  by").

### 4.4 Riuni's carts against the Riuni family's head loads (L37, L47 to L48)

L37 says Riuni's people made money carting goods to the plains. Ten lines later, the Riuni family ("aap") walks down a cart road
carrying everything on their heads while the bullocks walk empty.

Both facts are sourced, and the source itself explains the gap: "Very few bullocks have been broken into the cart, even by people
living near the cart-roads" (S1 p. 36). The script uses the sentence's second half and drops the first. A sharp viewer will ask why
the cart-owners don't use carts. (See the optional fix.)

### 4.5 Small accuracy slips

- **L36:** "paanch hazaar rupaye tak" (up to 5,000) against the source's "as much as Rs. 5,000 or more".
- **L118:** "March mein", where F61 says "March or April".
- **L109:** drops "of the southern parganas".
- **L108:** "1889"; the failed rains were the winter of 1889–90 (relief began in March 1890). Acceptable.
- **L101:** "nayi naazuk fasal" is fair. The source says "the crops sown in January withered", but after L99 the viewer hears that
  the sprouted seed died.
- **L116:** the 734 are "revenue villages/toks (hamlets)". "Gaon" is acceptable.

### 4.6 Pictures

- **The look lines:**
  - q98 (L48) shows "a Kumaoni family" without the family's look line, in the middle of the "aap" family's walk (q28, q33);
  - q28 (L43) still sets the family "in Kali Kumaon".
- **Pictures that say more than their line:**
  - q88 (L74) shows a researcher photographing a house, which is fieldwork the paper didn't do;
  - q47 (L75) shows "a Kumaoni villager" with no sign of the present day, for a line about today's Uttarkashi houses;
  - L121 uses the goth doorway (q44) for a comment question about half the village *leaving*.

  Details in §6.

### 4.7 Documents out of date

- **The ledger:**
  - Gaps bullet 2 still says "The narration says the animals' warmth rose to the floor above". v4 doesn't say this.
  - Gaps bullet 3 is wrong about the quilts (§4.2).
  - "Not in this video" still lists the Commissioner's ban (F7) and the Bhotia trade with Tibet as cut. v4 uses both, as F64 and
    F53.
  - F55's row says "fieldwork" and "Garhwal village houses" (§4.1).
  - F17's excerpt omits "left behind in the sub-alpine camps", which L84 relies on.
- **The plan:** it says the promises are paid "in chapter 2, at L72 to L77". They are paid in chapter 3.
- **`script.json`:** the `answer` and `gain` fields are v3's (above).
- **The eval file:** `pahad-ki-sardi-100-saal-pehle-eval.md` is byte-identical to `eval.v2.md`. There is no v4 evaluation.
- **Cards:** "Jad tak" (L15, L126, L127) against "Jad Tak" (L66, L68, L123). The owner's rule is one spelling everywhere.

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

Pages are the printed pages near the passage. I checked 42 claims on about 75 lines, including every new v4 claim: F60 to F65, F54,
F55, F56, F59, F40 to F45 and F47 to F50.

| Line | What the script says | Ids | What the source says | Verdict |
|---|---|---|---|---|
| L1, L9, L10 | 1901 count; about 5 lakh before winter; 36,000 fewer on 1 March 1901 | F40 | S1 p. 82: "A preliminary census was taken in all hill districts during the autumn of 1900 ... In the autumn of 1900 the total population was returned at 501,938; and on March 1st, 1901 at 465,893." | Matches (difference 36,045). |
| L2, L4 to L6 | In Riuni, all winter, only one or two old men stay, guarding everyone's houses and goods | F45 | S1 p. 83: "Whole villages are emptied of all their able-bodied inhabitants, and in Riuni, for instance, the total cold weather population consists of one or two decrepit old men left to guard the property of the absentees." | Matches. |
| L11, L22, L23 | One valley keeps 2 in 100; Byans goes from over 3,000 to 68 | F41 | S1 p. 82: "in Byans the figures were 3,226 and 68" | Matches (2.1%). |
| L16, L17 | Two big waves every winter; the first is the Bhotias' | F40, F42 | S1 p. 82: "Two well-defined but quite independent general movements ... the upper parts of Bhot ... become deserted" | Matches. |
| L20, L21, L24 | By mid-November the high villages are under snow; whole villages go south; women and children wait in camps with the flocks | F42 | S1 p. 82: "By the middle of November the higher villages are buried in snow ... begin to move southwards. Camps are established ... here the women and children remain with their flocks and herds" | Matches. |
| L18, L19 | Johar, Darma and Byans; Tibet trade; wool, salt and borax sold in villages on the way and in the lower markets | F52, F53 | S1 pp. 98 to 99 (the pattis); pp. 66 to 68: salt to "the inhabitants of the upper pattis"; "excursions are usually made into the villages on either side of the route"; S6 p. 30: "From Tibet they bring chiefly salt and borax" | Matches. |
| L25 | Dharchula becomes many Bhotias' winter base | F24 | S7 p. 22: "the cold weather rendezvous of very large numbers of Bhotias" | Matches. |
| L26 to L30 | Charles Sherring, 1906, on the Darma and Byans camps: the Rambang spot chosen first; young people sing all night; marriages arranged; two girls wave a long sheet; it can be seen for miles | F54 | S7 title page: "Charles A. Sherring ... Deputy Commissioner of Almora". pp. 105 to 107: the custom of "the three pattis Darma, Byans and Chaudans"; "men and women meet and spend the night singing"; "one of the first considerations is to set apart some spot for the Rambang"; "This waving can be seen for miles, and is really a very pretty custom." | Matches. "Jawan ladke-ladkiyan" softens Sherring, who includes girls from age ten and married women before a first child; that is fine for a family audience. Leaving out his judgements ("disreputable", "lewd") is right. |
| L33 to L36 | Riuni was on the Ranikhet road and not poor; an ordinary pakka house cost Rs. 300 to 400; some Riuni houses were worth up to Rs. 5,000 | F60 | S1 p. 108 (Goudge, quoted): "Huts have been replaced by masonry houses, each of which costs Rs. 300 or Rs. 400. In some of the more prosperous villages, such as Riuni on the Ranikhet cart road there are houses which must have cost as much as Rs. 5,000 or more." | Matches, except L36: "tak" caps a figure the source leaves open ("or more"). |
| L37 | When the district had a handful of carts, Riuni's people carted goods to Almora, Ranikhet and the plains | F60 | S1 p. ~216: "The Dwarsyun and Riuni people also own carts and make much money by transporting heavy goods between Almora, Ranikhet and the plains." p. 36: "In 1898-99 there were only 315 carts in the district" | Matches. Here "Riuni" is the patti (listed with the Tikhuns, Dwarsyun, Walla Athaguli and others). "Riuni ke log" covers both the patti and the village. |
| L39, L40 | Riuni's people also had fields in the Bhabar; they sowed their rabi, went down in October or November, and came back to reap in March or April | F61 | S1 p. ~216: "the people of the two Tikhuns, Riuni, Dwarsyun, Walla Athaguli, Uchyur and Bisaud also have cultivation in the Bhabar, whither they retreat in October or November after sowing their rabi, reaping it on their return in March or April." | Matches. |
| L44 | The rains are over and the fever season has passed | F43 | S1 p. 83: "as the rains dry up and fever abates" | Matches. |
| L47, L48 | The plough bullocks walk ahead, empty or lightly laden; men, women and even small children carry the household goods on their heads | F62 | S1 p. 36: "Very few bullocks have been broken into the cart, even by people living near the cart-roads, and it is a common sight to see a family pursuing its way down a cart-road to its Bhabar cultivation, driving the plough cattle in front, empty or but lightly laden, while the men, women and even the little children bear their household property on their heads." | Matches. A general "common sight" is placed on the Riuni family, whose patti "own carts" (§4.4). |
| L50, L51 | Oakley, an English padri living in Almora, described a road on this side in 1905: crowds of villagers going down in early November | F26 | S6 title page: "E. Sherman Oakley ... Of the London Missionary Society" (centred at Almora, p. 55). p. 29: Oakley leaves "the well-made cart-road that leads to Naini Tal and Ranikhet" for a bridle path over the Gola: "If the season be autumn, early in November or so, we meet great numbers of villagers going down with their families and household goods to winter in the Bhabar." | Matches. "Isi taraf ke raaste" is a fair hedge. |
| L52 to L54 | Infants tied on the animals; sometimes a young man carrying his old father on his back; Bhotia droves on the same road in the same season, with bells on the animals | F63 | S6 p. 30: "Chubby infants are also seen tied up and supported on the baggage animals ... occasionally one has met a sturdy highlander carrying his infirm old father on his back ... A different class of travellers on this road at the same season of the year are the Bhoteas ... the noise of numerous little bells tied to the necks of the animals" | Matches. |
| L55, L56 | One measure: Tanakpur, 5,500 before winter, over 12,000 by 1 March | F44 | S1 p. 83: "The destination of many of these emigrant cultivators is the Naini Tal Tarai, but numbers visit the Tanakpur Bhabar. Thus the autumn figures for that police circle were 5,515; by March 1st the population was found to be 12,812." | Matches. "Ek hisaab" is honest. |
| L57 | Villagers build branch huts together, roofed with grass and leaves | F28 | S3: "the inhabitants of neighbouring villages in the hills usually canton together and construct for themselves temporary sheds of boughs of trees with roofs of thatch or leaves" | Matches. |
| L58, L59 | Crops; wages from felling trees; the year's salt, sugar, iron and cloth | F43, F25, F46, F29 | S1 p. 83; S6 p. 23 | Matches. |
| L62 | Most of the district's people stayed in the hills | F40 | Inferred from the counts: 465,893 of 501,938 still in the district on 1 March, with the Tanakpur Bhabar inside the district | A fair inference. |
| L69 to L71 | The ground floor is the goth; houses are usually two-storeyed, of stone with slate roofs; the family sleeps upstairs, the cattle below | F4, F3, F5 | S1 p. 113: "houses of two stories are the rule ... The ground floor is called the goth and is usually tenanted by the cattle though there is, with the growth of more luxurious ideas, a general tendency to build separate sheds for the cattle." S4: "lower Story (goth) used for housing the cattle ... The first floor (majhyalo)" | Matches. |
| L72, L73 | In Garhwal, they say, an English Commissioner banned the custom; by 1910 most villages had a separate cowshed | F64 | S2 p. 65: "The cowsheds are in most villages also removed from the main habitation. Formerly cattle were stalled in the lower rooms of the houses ... This custom is said to have been prohibited by a former Commissioner, who also introduced a few rules of elementary sanitation." | Matches. "Kehte hain" carries "is said". This is British Garhwal. |
| L74 to L76 | A 2022 study of old Garhwal houses: animals outside in summer and inside the goth in winter; many houses cook below in winter to keep the upper floor warm | F55 | S11 printed p. 16, §3.5: "In most houses, the ground floor is used for cattle ... On summer days, the cattle are kept outside. However, on winter days, they are kept inside the ground floor space. Usually, the ground floor is used for storage and cattle, but this space is used for cooking to keep the upper floors warm in winter times." | The words match. The context doesn't: the passage sits in the paper's account of Koti Banal architecture (Uttarkashi, formerly Tehri state), and the method is "based on the secondary sources". |
| L77 | "Despite the ban, a hundred years on, the custom lives in many houses" | F55, F64 | No source joins them: the ban was British Garhwal, the 2022 houses are in Uttarkashi | **Says more than the sources** (§4.1). |
| L79, L80 | In 1850 an English doctor was sent to Garhwal to investigate a disease; people lived packed together in low, closed houses against the cold | F56 | S12: "Correspondence leading to Dr. Renny's deputation"; his report is dated August 1850. p. 417: "Their dwellings are generally low and ill-ventilated ... the necessity of their crowding together for mutual warmth and shelter against the inclemency of the weather." | Matches. His wider point (that crowding, filth and poor food fed the disease) is fairly left out. |
| L81 | The biggest weavers of blankets were the same Bhotias | F15 | S1 p. 63: "The Bhotias are the great weavers of the district." | Matches. |
| L82, L83 | A Bhotia's spindle always turns; the day's march ends by about 9 a.m., then he weaves | F16 | S1 p. 64: "no Bhotia driving his pack animals along the roads, or northern shepherd tending his flock, is ever seen without his constantly-revolving spindle. As soon as he has finished his march for the day, usually about 9 a.m. ..." | Matches. ("Northern shepherd" isn't necessarily a Bhotia; trivial.) |
| L84 | Women left in the camps also wove all day | F17 | S1 p. 64: "Weaving is also the constant occupation of the women and children left behind in the sub-alpine camps" | Matches. The ledger's F17 excerpt omits the camps clause. |
| L85 | Five of every six blanket weavers in the district were women | F17 | S1 p. 104: "Blanket weavers number 2,870; of these 2,412 are females, often the wives of Bhotia carriers" | Matches (84%). |
| L86 | In northern areas like Danpur and Johar, people wore only blankets, pinned at both shoulders with brass pins | F18 | S1 p. 113: "Further north in the Danpurs, Talla Johar, Talla Darma, and Malla Askot ... the people are dressed in blankets secured by brass pins on either shoulder." The same page says that elsewhere clothes "are of cotton, and the people are not sartorially distinguished from the plains men". | Matches, but it is the far north, and part of it migrates. It isn't evidence about most stayers. |
| L87 | Fodder was stored in advance; straw went up into nearby trees | F8, F9 | S2 p. 26: the October storage is said of Dasjyuli and Malli Dasoli only. S2 p. 33: "All such straw is stacked in trees near the homestead". | The straw matches. "Chaara pehle se jama hota" generalises two northern pattis; S1 p. 35 ("Surplus straw is stacked upon trees near the homestead") is the better tag. |
| L88 | Mandua daily, with bhat or gahat dal | F10, F11 | S1 p. 58; S2 p. 41 | Matches. |
| L89 | The same doctor wrote that this coarse-grain food wasn't enough for so cold and damp a place | F59 | S12 p. 417: "the general food consists of the small grains, a poor diet, and not nourishing enough for a cold and moist climate" | Matches. |
| L64, L90 | The stayers got through winter "bina razai" | none | S6 p. 194: "In winter he receives a 'razai' or quilted rug, a blanket, and such things." S3 vol. II: "the word 'razai' for quilt was never used until the Gorkhali invasion" | **Contradicted:** quilts were known in Kumaon. No ledger id covers the claim. |
| L92 | Wheat sown in October, cut in April | F51 | S1 p. 48: "wheat sown in October and reaped in April" | Matches. |
| L94 to L97 | 1907: the monsoon came late and left early; the kharif failed; the wheat didn't sprout; clouds but no rain; people lost heart | F47 | S1 pp. 60 to 61 | Matches. "Throughout the centre and south of the district" is left out, which is harmless. |
| L98 to L100 | The second week of January 1908: rain, and snow in places; seed asleep two months sprouted; "hope returned everywhere" | F48 | S1 p. 61: "Good rain or snow fell throughout the district during the second week of January ... Heavier rain fell at the end of the month and hope everywhere revived." | Matches. |
| L101 | February and March stayed dry; the new tender crop withered | F49 | S1 p. 61: "the tender young growth of the crops sown in January withered" | Fair (§4.5). |
| L102 to L105 | Grain on loan, but not up to the villages; kept at Ramnagar, Haldwani and Tanakpur; only the truly hungry would make the summer journey; you had to prove your hunger | F50, F65 | S1 pp. 61 to 62: orders "met at the foot of the hills ... an automatic test to separate the really needy"; depots at Ramnagar, Haldwani and Tanakpur; "recoverable in four instalments extending over a period of two years. The system worked excellently" | Matches. The gazetteer's verdict is left out; adding it is optional. |
| L106, L107 | A Garhwal proverb: when the peach flowers, hunger roams | F13 | S2 p. 41: "hunger is abroad when the peach is in flower or when it is ripening, that is to say in March and July before the harvests come in" | Matches. The proverb is about every year, not famine years. |
| L108 to L110 | 1889: families with no Bhabar fields had money but no food; so going down meant escaping hunger too | F37, F43 | S1 p. 59: "a complete failure of the usual cold weather storms ... Those inhabitants of the southern parganas who had no Bhabar cultivation found themselves without food, though by no means without money." | Matches. L109 drops "southern parganas". L110 is a fair inference. |
| L115, L116 | 734 villages emptied completely between 2011 and 2018 | F38 | PTI in Business Standard and The Tribune, 9 Dec 2018 (checked online): 734 "revenue villages/toks" depopulated since the 2011 census | Matches. |
| L124, L125 | Neem Karoli Baba: seen by devotees as a form of Hanuman; devotees report he said "there is no Baba here" | F57 | NKB ledger F9 (established) and F83 (account) | Matches; it is reported speech, attributed to devotees. |

**Lines that say more than their source or misread its context:** L77 (with L74), L64 and L90, L36. Minor: L109, L118, L87, and the
placement of L47 and L48 after L37.

**Fact-bearing lines with no id for the claim:** L90 ("bina razai"); L64 presupposes it.

**Weak tags:**
- L3: F60, on "Ghar hain, aangan hain, khet hain";
- L32: F45 doesn't say Riuni wasn't on the border; F60 would;
- L93: F48 implies the wheat's need for winter rain; S1 p. 59's "both the monsoon and the storms of local origin" says it.

---

## 6. Visual plan

### 6.1 How long each picture stays on screen

A hold is a run of consecutive lines with the same frame or the same card, timed from the start of its first line to the start of
the next hold.

| Measure | v3 | v4 | Target |
|---|---|---|---|
| Holds | 116 | 124 (101 stills, 23 cards) | about 177 for a 4.0 s average, about 203 for 3.5 s |
| Average hold | 5.9 s | **5.7 s** (stills 5.8 s, cards 5.5 s) | Short: 3 to 4 s |
| Median hold | 5.6 s | 5.8 s | |
| Longest hold | 15.1 s | **9.7 s** (L37, q96) | never more than 15 s |
| Holds of 8 s or more | 23 (31%) | 16 (139 s, 20% of the narration) | |
| Holds of 10 s or more | 5 | 0 | |
| Distribution | | 3 s or less: 8; 3 to 4 s: 12; 4 to 6 s: 47; 6 to 8 s: 41; 8 s or more: 16 | |

- **By chapter:** 5.5 s, 6.1 s and 5.7 s.
- **By beat:** the attribution lines are the slowest, at 9.1 s (L26, L50).
- **The pattern:** almost every line has exactly one picture, so a hold is as long as its line. The average can only reach 3 to 4 s
  if long lines get a second picture.

The 16 holds of 8 s or more:

| Hold | Picture | Length |
|---|---|---|
| L10 | card | 8.7 s |
| L16 | q89 | 9.6 s |
| L26 | q20 | 9.4 s |
| L28 | q22 | 8.6 s |
| L37 | q96 | 9.7 s |
| L40 | q27 | 8.3 s |
| L50 | q83 | 8.8 s |
| L54 | q101 | 9.0 s |
| L57 | q37 | 8.1 s |
| L79 | q51 | 8.1 s |
| L81 | q54 | 8.6 s |
| L86 | q57 | 8.8 s |
| L95 | q63 | 8.4 s |
| L104 | q71 | 8.4 s |
| L105 | q72 | 8.0 s |
| L116 | card | 8.1 s |

### 6.2 Repeated frames

All 13 repeats are deliberate callbacks or same-scene holds, which is good:

| Frame | Lines |
|---|---|
| q01 | L2, L32 |
| q05 | L6, L38 |
| q85 | L13, L72 |
| q10 | L14, L91 |
| q18 | L24, L112 |
| q93 | L33 to L34 |
| q27 | L40, L110 |
| q37 | L57, L113 |
| q41 | L60, L111 |
| q42 | L61 to L62 |
| q43 | L63, L122 |
| q44 | L65, L121 |
| q50 | L78, L114 |

### 6.3 Look lines (the same person looks the same)

| Person | Look line pasted word for word in | Problem |
|---|---|---|
| The Riuni old man | q04, q05, q81 | none |
| The Bhotia trader | q13, q15, q17, q54, q56 | none |
| Bhotia women | q18, q103 | none |
| The 1850 doctor (from behind) | q51, q53 | none |
| The "aap" family | q28, q33; the father alone in q31 | q98 (L48) shows "a Kumaoni family ... the man, the woman and even the small children" without the look line, in the middle of the same walk. q28 still says "in Kali Kumaon". |
| The house | q45, q85 | none |

**Real people are shown from behind**, which is correct: Sherring (q20), Oakley (q83) and the doctor (q51, q53).

**Risk of mistaken identity.** Two old men could be taken for the Riuni old man, the film's recurring face (visual-direction:
"no one in it may be mistakable for the main person"):
- the old father carried down the path (q100, L53);
- the old man on the verandah (q43, L63 and L122).

Give each a look the Riuni man doesn't have (bare head, a brown blanket), or show them from behind.

### 6.4 Prompt hygiene

- One style prefix, identical in all 103 prompts.
- No Devanagari. None of "archival", "photo", "vintage", "sepia", "caption", "label", "reportedly", "illustration" or "stamp".
- Periods are given as settings ("around 1901"), never as photography.
- Two small issues:
  - q97 asks for bullocks "empty or lightly laden", an either/or a model can't draw;
  - q28's place is stale.

### 6.5 Pictures that contradict or overstate their line

| Line | Picture | Problem | Change |
|---|---|---|---|
| L74 | q88: a present-day researcher photographing a house | The paper is a desk review; the picture invents fieldwork | The house alone: an old tall stone-and-timber house of the Yamuna valley in Uttarkashi today, no people |
| L75 | q47: "a Kumaoni villager" leading cows in | The line is about today's Uttarkashi houses | "a Garhwali villager of today in a woollen jacket ..., an old stone-and-timber house" |
| L121 | q44: the goth doorway | The question is about half the village leaving | q102 (the road full of families) or q41 |
| L48 | q98 | No family look line | Paste it (Fix 7) |
| L12 | q08: cattle following the families | L47 puts the bullocks in front (S1 p. 36) | Optional: cattle in front |
| L72 | q85: a Kumaon house | The line is about Garhwal | Minor; optional |

### 6.6 Cards

- No source tags or status words.
- L85 and L56 carry the exact figures, which is fine.
- One spelling problem: "Jad tak" (L15, L126, L127) against "Jad Tak" elsewhere.

**Not checked:** faces. No pictures exist yet; `art/` holds only `frames-prompts.json`.

---

## 7. Scorecards

### 7.1 script-base 10-point review: 7.5 / 10

| # | Item | Score | Evidence |
|---|---|---|---|
| 1 | The title is delivered | 1 | L7 asks the question. The high villages go to the camps (L17 to L31) and the lower villages to the Bhabar (L39 to L60), restated at L111 to L113. The back half was promised in the hook (L13, L14) and is tied to the title at L110 ("neeche utarna ... bhookh se bachna bhi tha"). |
| 2 | The hook proves the click within 30 s | 1 | L1 to L7 (0:00 to 0:26): a stamp, an empty Riuni, one or two old men guarding everyone's goods, and the title's question at 0:23. |
| 3 | The introduction answers the burning questions and sets context, stakes and payoff | 1 | L8 to L15 (0:26 to 1:11): the double count (context); 36,000 fewer and 2 in 100 (stakes); the road, the house and the failed winter (payoff); the records (the doubt answered). |
| 4 | Simple, spoken language | 0.5 | 64% of lines have 14 words or fewer, in natural Hinglish at 153 words a minute. But 15 lines run 19 to 21 words (L10, L12, L16, L26, L29, L37, L54, L57, L80, L81, L83, L86, L89, L95, L104), there are about 20 place names, some words go unexplained ("suhaga" L19, "bhat ya gahat" L88, "puaal" L87), and L104's "thaka dene wala safar" is a calque. |
| 5 | One essence | 0.5 | L78 to L89 is the old title's how-they-survived list in V1's order (§4.3). L86 describes the far north, part of which left. |
| 6 | The body escalates, joined by open loops | 0.5 | The stakes rise from L91 to L117 (hunger, then loss for good), and the loops are real (L38, L61 to L65, L91). But L78 to L89 is a level list joined by signposts, a dip straight after the ban twist. |
| 7 | Every point answers why, what and how, with evidence, shown | 1 | Every point stands on a named record with its picture written in (L16, L26, L50, L72 to L76, L79, L94 to L105, L116). |
| 8 | It is a story | 0.5 | Riuni is the thread (L2 to L7, L32 to L49, L118 to L120), but a village wants nothing on screen. "Aap" disappears after L49, and Riuni is absent from 4:22 to 11:02. The contrasts between states are strong (autumn against 1 March; then against now). |
| 9 | The ending was planned; midroll; closing | 1 | The homecoming lands (L118 to L120). The midroll comes at 51 to 52%, right after an open loop (L64 to L68). Then the comment question (L121, L122), like and subscribe (L123), the next video (L124, L125), the sign-off (L126, L127) and a 20 s end screen. |
| 10 | It is edited | 0.5 | L89 undercuts L90. L37 (Riuni owns carts) sits against L47 and L48 (the Riuni family carries everything on their heads). L77 is built on a false link. "Is mausam" (L106) after the hot-weather lines L104 and L105 points the wrong way (peach blossom is March). The `answer` and `gain` fields are stale. |

### 7.2 Storytelling: 7.6 (fail)

| Dimension | Score | Evidence |
|---|---|---|
| Opening strength | 9 | L1 is a stamp. The Riuni micro-story ends on its contradiction by 0:24 (L2 to L7). The promise stack is done by 1:06 (L12 to L14), then the title card (L15). Minus: the first spoken line is a census sentence. |
| Curiosity | 8 | Real questions open each part: L7; L11 (2 in 100); L38 (why would a rich village empty?); L64; L91. Minus: L64 is the trend's own question, and its first answer (the goth, L69) is the reveal V1 and V4 made famous. |
| Story density | 7 | Four full stories against the band's 4 to 5: the Riuni frame, the Bhotia exodus with the Rambang, the walk down, and 1907–08. Something new arrives every few seconds. But L55 to L59 and L78 to L89 are lists between stories. |
| Anecdote quality | 8 | 1907–08 (L91 to L105) has all ten steps, with reveals at the ends of sentences (L96, L99, L101). The walk has strong sourced reveals (L48, L53) but no turning point. The Rambang is a six-step vignette. |
| Pacing | 7 | The textures vary well in chapters 1 and 2. One slow patch: the list from 7:10 to 8:30. The closing runs 36 s before a 20 s end screen. |
| Suspense | 8 | Withheld and paid: where Riuni went (L7 to L39, 3:00); 2 in 100 (L11 to L23); the custom the British wanted to end (L13 to L72, 5:30); "Bas ek shart thi" (L91 to L94). Nothing is spoiled early any more. |
| Re-hooks | 8 | No gap over 60 s (checker). Good hinges at L32, L34, L49, L55, L61, L74, L91 and L98. |
| Emotional connection | 7 | The Riuni old men open and close the film (L5, L6, L120). The infant on the pony and the son carrying his father (L52, L53) are its best human moments. The low comes at L100 to L105. But chapter 3's people are "log" and "parivaar", and no one has an arc. |
| Spoken-Hindi quality | 7 | Natural Hinglish, and "Aur/Lekin/Phir" open 1 line in 14. But there are 15 lines of 19 to 21 words, about 20 place names, and a calque (L104). |
| Chapter progression | 7 | Clean handoffs (L38 to L39, L62 to L64) and paid seeds (L13 to L72, L14 to L94, L54 to L81, L2 to L118). But chapter 3 is 6:00 (51%) with two questions, and inside it time hops 1910, 2022, 1850, 1911, 1850, 1907, 1889, 2018, against "keep time moving forward inside a chapter". |
| Final payoff | 8 | An honest answer (L111 to L114) and a callback that changes the opening (L117 to L120: then the emptiness ended in spring, now it doesn't). Lines worth repeating: L31, L117. Minus: L114 re-runs V1's closing triad. |

Average: 84 / 11 = **7.6**.

### 7.3 Research: 7.6 (fail)

| Dimension | Score | Evidence |
|---|---|---|
| Claim traceability | 8 | Every fact line has ids, and every id resolves. Weak tags: L3, L32, L93. No id covers "bina razai" (L90). F55's row mis-describes its source (a desk review; Uttarkashi). |
| Source accuracy | 6 | About 40 checked claims match their sources almost word for word, a real achievement. But L74 to L77 joins a British Garhwal ban to houses in former Tehri state; L64 and L90's "bina razai" runs against S6 p. 194 and S3; L36's "tak" caps an open-ended figure; and L109 drops "southern parganas". |
| Chronology | 8 | Every time jump is stamped (1850, 1889, 1901, 1905, 1906, 1907, 1908, 1910, 1911, 2022, 2011 to 2018). "Sau saal" is fixed (L118). Minor: L108's "1889" is the winter of 1889–90. |
| Quote provenance | 9 | There are no quotation marks. L100 gives "hope everywhere revived" as the book's words without saying it is a translation. L125 is reported speech from an `account` row, attributed to devotees. |
| Reported vs established | 8 | Attribution is natural and comes about once a minute (L15, L16, L26, L50, L72, L74, L80, L89, L100, L124, L125). The one slip: L77 drops L72's "kehte hain" ("Rok ke baawajood"). |
| Unsupported specificity | 8 | No invented names, numbers, ages or distances. Slips: L118 "March mein" (the source says March or April); L36 "tak"; L116's "gaon" for villages and hamlets. |
| Missing evidence | 6 | Ledger Gaps bullets 2 and 3 describe narration v4 doesn't have and mis-state the quilt evidence. S11's desk-review method and Uttarkashi setting are hidden, and the Contradictions row treats the ban and the 2022 survival as one place. "Not in this video" lists the ban and the Tibet trade as cut. |

Average: 53 / 7 = **7.6**.

### 7.4 Hard fails

None.
- **L90 is borderline.** It states a claim, "bina razai", that no ledger id supports and that S6 contradicts. Treat it as a must-fix
  (Fix 2).
- **Hard fail 10 doesn't apply.** Its rule of "one call to action at the end" is overridden by the owner's closing sequence in
  script-base §7. The midroll is the owner's own rule.
- **Hard fail 9 is at the limit, which is allowed:** two attribution phrases within 30 s at L124 to L125, and two at L72 to L74.

---

## 8. Ranked fixes, most damaging first

**Word budget.** Fixes 1 to 6 together cut about 50 words: 1,665 becomes about 1,615 words, about 11:30 plus the end screen. That
stays inside the band.

### Fix 1. Tell the ban and its survival without joining two places (L74, L77; pictures q88 and q47; ledger)

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L74 | "Par 2022 ki ek study mein, Uttarkashi ke purane gharon ka haal likha hai." | "पर 2022 की एक स्टडी में, उत्तरकाशी के पुराने घरों का हाल लिखा है।" | F55 |
| L75, L76 | keep | | F55 |
| L77 | "Jis rivaaj ko angrez afsar band karwana chahte the, woh aaj bhi kai pahadi gharon mein zinda hai." | "जिस रिवाज को अंग्रेज़ अफ़सर बंद करवाना चाहते थे, वो आज भी कई पहाड़ी घरों में ज़िंदा है।" | F64, F55 |

- **Why this works.** L77 now repeats L13's promise word for word ("angrez afsar band karwana chahte the"), so the promise is paid
  in its own words. It claims only what both sources support: officials wanted the custom ended, and it still lives in old hill
  houses.
- **Pictures:** q88 becomes the house alone, with no researcher. q47 becomes "a Garhwali villager of today ..." (§6.5).
- **The ledger:**
  - Correct F55's source type: "secondary review, 'based on the secondary sources including DMMC reports, research papers and
    government reports'".
  - Correct F55's place: §3.5, inside the paper's account of Koti Banal architecture, Yamuna valley, Uttarkashi (Tehri Garhwal
    state until 1949, outside British Garhwal).
  - Rewrite the Contradictions row on cattle in the house accordingly.
- **Optional, for a stronger source.** The paper cites Routela (2015), *Exploring Traditional Practices of Local Communities in
  Uttarkashi, Bageshwar and Pithoragarh Districts of Uttarakhand* (DMMC). Bageshwar and Pithoragarh are in Kumaon. If that report
  records cattle coming into the goth in winter there, it is better evidence for this film's own region.

### Fix 2. Drop "bina razai", which the folder's own sources contradict (L64, L90; ledger)

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L64 | "Toh jo ruk gaye, unhone bina heater ke, itni lambi sardi kaise kaati?" | "तो जो रुक गए, उन्होंने बिना हीटर के, इतनी लंबी सर्दी कैसे काटी?" | (question) |
| L90 | "Aise, bina kisi heater ke, pahad ki lambi sardi kat jaati thi." | "ऐसे, बिना किसी हीटर के, पहाड़ की लंबी सर्दी कट जाती थी।" | F55, F56, F15 |

- **The ledger:** add a row for S6 p. 194 ("In winter he receives a 'razai' or quilted rug, a blanket, and such things") and S3
  vol. II (the word "razai" in use since the Gorkhali invasion). Rewrite Gaps bullet 3.
- **The `answer` field in `script.json`:** remove "goth ki garmi" and "jama anaaj".

### Fix 3. Turn the stayers' list into a hinge, and break V1's order (L78 to L91, L114)

By the house rule this is the block to rewrite, not patch:
1. **Cut L86** (northern dress, partly the people who left) **and L87** (fodder: V4's beat, and F8 covers two northern pattis
   only).
2. **New order:** L85, then L88 (food), then L90 (Fix 2's wording), then L89 reworded, then L91 reworded, then L92.
3. **Use the two replacements below.**

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L89 (now after L90) | "Par usi doctor ne likha, yeh mota anaaj itni thandi, seeli jagah ke liye kaafi nahi tha." | "पर उसी डॉक्टर ने लिखा, ये मोटा अनाज इतनी ठंडी, सीली जगह के लिए काफ़ी नहीं था।" | F59 |
| L91 | "Aur yeh khaana bhi, baarish ke bharose tha." (beat `rehook`) | "और ये खाना भी, बारिश के भरोसे था।" | F47, F48, F37 (S1 p. 59: "both the monsoon and the storms of local origin") |
| L114 (optional) | "Aur jo ruk gaye, woh goth ke upar, unhi Bhotiyon ki buni oon odhkar." | "और जो रुक गए, वो गोठ के ऊपर, उन्हीं भोटियों की बुनी ऊन ओढ़कर।" | F4, F15 |

**What this does:**
- It removes L89's contradiction of L90.
- It turns "the food wasn't enough" into the doorway to 1907.
- It cuts about 15 s from the slowest patch.
- The optional L114 ends the answer on the film's own connection (the Bhotias who left wove the wool for those who stayed) instead
  of V1's triad.

### Fix 4. Shorter holds (roast item 13)

**Give each of the 16 holds of 8 s or more a second still with a camera move.** For example (all subjects are sourced):

| Line | Second still |
|---|---|
| L16 | the snowy stream of pack sheep, close |
| L26 | the Bhotia camp by the river |
| L28 | two singers' faces lit by the fire |
| L37 | a cart wheel and sacks at the Almora end of the road |
| L40 | a Bhabar field at harvest in March |
| L50 | the suspension bridge over the Gola (Oakley's own route, S6 p. 29) |
| L54 | a small bell on a goat's neck in the dust |
| L57 | the inside of a branch shelter, with a fire and bedding |
| L79 | the porter's medicine chest |
| L81 | a finished blanket folded on a pack saddle |
| L95 | stunted rice ears, close |
| L104 | a grain depot at the foot of the hills in the heat |
| L105 | a man shouldering a grain sack for the climb back |
| L116 | split the card: the number, then q78's houses |

L86 goes with Fix 3, and L10's card can stay.

**Then add a second still to the longest of the 41 holds of 6 to 8 s.** About 35 more frames reach a 4.5 s average; about 53 more
reach the 4.0 s target.

### Fix 5. The longest lines (spoken Hindi)

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L37 (21 to 17 words) | "Tab poore zile mein gini-chuni gaadiyan thin, par Riuni ke log gaadiyon se maal dhokar achha kamaate the." | "तब पूरे ज़िले में गिनी-चुनी गाड़ियाँ थीं, पर रियूनी के लोग गाड़ियों से माल ढोकर अच्छा कमाते थे।" | F60 ("make much money by transporting heavy goods") |
| L54 (21 to 16) | "Usi raaste par Bhotiyon ke jhund bhi utarte, aur unke jaanwaron ke gale mein ghantiyaan bajtin." | "उसी रास्ते पर भोटियों के झुंड भी उतरते, और उनके जानवरों के गले में घंटियाँ बजतीं।" | F63 |
| L104 (21 to 15) | "Afsaron ne socha, jo sach mein bhookha hoga, wahi garmi mein itni door tak utrega." | "अफ़सरों ने सोचा, जो सच में भूखा होगा, वही गर्मी में इतनी दूर तक उतरेगा।" | F50 |

Trim L16, L57, L81 and L95 the same way when the pictures are re-cut.

### Fix 6. Small accuracy fixes

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L36 | "Riuni mein kuch ghar paanch hazaar rupaye, ya usse bhi zyada ke the." | "रियूनी में कुछ घर पाँच हज़ार रुपये, या उससे भी ज़्यादा के थे।" | F60 |
| L118 | "Us zamaane mein, Riuni ka khaali-pan March-April tak khatam ho jaata tha." | "उस ज़माने में, रियूनी का ख़ालीपन मार्च-अप्रैल तक ख़त्म हो जाता था।" | F45, F61 |
| L109 (optional) | "Tab neeche ke Kumaon mein, jin parivaaron ke paas Bhabar mein khet nahi the, unke paas paisa toh tha, par khaana nahi." | "तब नीचे के कुमाऊँ में, जिन परिवारों के पास भाबर में खेत नहीं थे, उनके पास पैसा तो था, पर खाना नहीं।" | F37 |
| insert before L47 (optional) | "Gaadi ke liye bail kam hi sikhaaye jaate the." | "गाड़ी के लिए बैल कम ही सिखाए जाते थे।" | F62 (add S1 p. 36's first clause to the excerpt) |

The optional insert uses the first half of the source's own sentence ("Very few bullocks have been broken into the cart") and
removes the cart puzzle of §4.4.

Also retag:
- L87, if kept: S1 p. 35 instead of F8;
- L93: add F37.

### Fix 7. Pictures

- **q98 (L48):** start with the family's look line ("a Kumaoni hill family: a Kumaoni man in his thirties in a white cap and a
  brown woollen coat, his wife in a long dark skirt, blouse and head scarf, a boy and a girl, and a grandmother in a grey shawl,
  walking down a hill cart road behind two plough bullocks, every one of them, even the children, carrying bundles of bedding,
  brass pots and baskets on their heads, medium shot").
- **q28 (L43):** "in Kali Kumaon" becomes "in Riuni, a village on the Ranikhet cart road".
- **q88 (L74), q47 (L75) and L121:** as in §6.5.
- **q100 (L53) and q43 (L63, L122):** give the old men a look the Riuni man doesn't have, or show them from behind.
- **q97 (L47):** "carrying only small, light bundles" instead of "empty or lightly laden".
- **Cards:** spell "Jad Tak" one way everywhere.

### Fix 8. Bring the documents up to date

- **The ledger:**
  - Gaps bullets 2 and 3;
  - "Not in this video" (remove the ban and the Tibet trade from the cut list);
  - F55 (Fix 1);
  - F17's excerpt (add "left behind in the sub-alpine camps");
  - the new razai row (Fix 2).
- **The plan:** "paid in chapter 2" becomes chapter 3.
- **`script.json`:** rewrite the `answer` and `gain` fields; drop V1's "jawab koi ek jugaad nahi, poora saal tha".
- **The eval:** write the v4 evaluation; the current eval file is v2's.

---

## 9. What I could not verify

- **Faces.** No pictures exist yet, so I couldn't do the contact-sheet check against the look lines. Only the prompts were checked.
- **The audio.** I used the scratch timings but didn't listen. TTS risks are predicted, not heard: "रमबंग" (L27, L28) and "बूढ़े
  बाप को" (L53).
- **Rambang.** I couldn't confirm the Rung community's own name and pronunciation for the institution. Sherring wrote "Rambang";
  a web search found nothing decisive. Check with a Rung source (for example the Rung Kalyan Sanstha) before the voice is
  recorded.
- **Riuni.** S1 uses the name for both a village (p. 83, p. 108) and a patti (p. ~216). "Riuni ke log" covers both, but I couldn't
  confirm that the village is in the patti.
- **Tehri's own rules.** Whether Tehri state ever had a rule of its own on cattle in houses: not searched. My point is only that the
  British Commissioner's ban didn't apply there.
- **Sharma (2020),** the paper S11 relies on for its Uttarkashi case studies: not seen.
- **F38** was checked against the PTI report online, not against the migration commission's report itself.
- **The Neem Karoli Baba rows** (F9, F83) were checked in that video's ledger, not in the books behind them.
- **V2 and V3** weren't re-read; I used the V1 and V4 transcripts and their comments.

**Web sources used:**
- [Business Standard (PTI), "Depopulation empties 734 U'khand villages"](https://www.business-standard.com/article/pti-stories/depopulation-empties-734-u-khand-villages-118120900277_1.html)
- [The Tribune, "Migration empties 734 U'khand villages"](https://m.tribuneindia.com/article/migration-empties-734-u-khand-villages/696000)
- [Wikipedia, "Tiladi massacre"](https://en.wikipedia.org/wiki/Tiladi_massacre): Rawain near Barkot under Tehri state in 1930
- [Wikipedia, "Rang community"](https://www.wikipedia.com/wiki/Rang_community): the Rambang search, inconclusive
