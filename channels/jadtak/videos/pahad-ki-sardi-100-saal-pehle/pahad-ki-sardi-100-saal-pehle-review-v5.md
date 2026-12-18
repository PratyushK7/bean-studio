# Independent review of script v5: "100 साल पहले सर्दी आते ही पहाड़ के पूरे गाँव कहाँ चले जाते थे?"

Reviewer: an outside script editor who did not write the script, 9 Dec 2026.

**What I read:**
- **The rules:** the script-base SKILL (10-point review), plus `evaluation.md`, `hindi-narration.md` and `visual-direction.md` from
  jadtak-documentary.
- **The work:**
  - `script.json`: all 129 lines, with every `frame`, `frame2`, `visual`, `visual2`, `card` and `facts` field;
  - `art/frames-prompts.json` and `build.py` (the look lines);
  - the ledger and the v5 plan;
  - the v4.1 review;
  - the full v4.1 to v5 diff (`script-hinglish-source.v41.txt` against the current source).
- **The evidence:** spot checks of every changed or added line against `research/sources/`, searched with whitespace flattened.

**What I ran:**
- `scriptcheck.py`: 0 hard fails and 0 warnings. 129 lines and 1,671 words: 11:55 of narration plus a 20 s end screen, so 12:15 in
  all. The checker tests form only.
- Hold lengths from `scratch/scratch-narration-lines.json`, which matches v5 (its chapter marks sit at L39 and L93). I used the
  brief's rule: a `frame2` line splits at its midpoint, and consecutive lines on the same picture make one hold.

"L12" means line 12 of `script.json`, counting from 1.

---

## 1. Verdict

| Scorecard | v3 | v4 | v4.1 | **v5** | Pass mark | Result |
|---|---|---|---|---|---|---|
| script-base 10-point review | 7.0 | 7.5 | 7.5 | **8.0 / 10** | 8 | **pass, on the line** |
| Storytelling (11 dimensions) | 7.1 | 7.6 | 7.6 | **8.0** | average ≥ 8, none below 7 | **pass, on the line** |
| Research (7 dimensions) | 7.4 | 7.6 | 8.1 | **8.3** | average ≥ 8, none below 7 | **pass** |
| Hard fails | 0 | 0 | 0 | **0** | 0 | pass |

**Summary.** v5 applied the v4.1 review's fixes faithfully. All five script fixes are fully in:
- **The razai detour is gone** (Fix 1).
- **"Aap" and Riuni come back** at L57, L112, L121 and L122 (Fix 2).
- **The section seam moved,** giving 28%, 44% and 28% (Fix 3).
- **Every picture fix is in** (Fix 4).
- **The answer now ends on the Bhabar** (Fix 5).

That is enough to lift both failing scorecards to the pass line. They do not go past it, for three reasons:
- **The stayers' block is still a signposted list.** It runs 7:16 to 8:37 (L79 to L92): "doosra zariya", "kambal", "razai", "khaane
  mein". It is shorter and now on the point, but it is still the trend's list in the trend's order.
- **The somebody is still thin in the middle.** "Aap" is absent from 5:17 to 9:58 (between L57 and L106), and the 1907–08 climax is
  told about "log".
- **v5 adds a handful of new slips, mostly in the pictures:**
  - two second pictures run in the wrong order (L58, L83);
  - the walking family has lost its look line (q98);
  - one split line's first picture gives away the next line's reveal (q91);
  - L47 brings in a colon and steps out of the present-tense "maan lijiye" walk.

All of the new slips are cheap to fix (§7), and none of them touches the facts.

### As a viewer

The first five minutes are still the best in this folder, and they now flow without a bump into the Bhabar, where "aap" builds the
branch hut (L57). After the midroll the goth, the ban and "aaj bhi zinda" (L70 to L78) land well.

The old 11-second detour about a word is gone. The weavers' callback ("jinhe humne abhi pahad se utarte dekha", L82) is a nice
touch. But from 7:16 to 8:30 I can still feel a list being read out. "Razai bhi hoti thi" (L87) also lands flat: it answers a claim
the film never set up.

The failed winter of 1907–08 is still the film's best stretch. L112, which now names Riuni, gives it a real "so what". The
homecoming is better too. "Aap apne gaon laut aate. Aur un boodhon ka intezaar bhi khatam ho jaata." (L121, L122) is the emotional
close it was missing.

I would watch to the end and recommend it. It is a solid pass, not yet excellent.

---

## 2. Measured structure (v5 scratch timings)

| Part | Lines | Time | Words | What happens |
|---|---|---|---|---|
| Section 1 "Khaali gaon" | L1 to L38 | 0:00 to 3:23 (28%) | 471 | the hook, the question at 0:24, the proof and promises, the two waves, the Bhotias and the Rambang, rich Riuni, "why did it empty?" |
| Section 2 "Jo gaye, jo ruke" | L39 to L92 | 3:23 to 8:37 (44%) | 741 | the Bhabar fields; "aap" sow, pack and walk; Oakley's road; Tanakpur; Bhabar life with "aap" (L57); "most stayed" (5:37); the question (5:49); Riuni's old men (5:54); "pehla jawab" (L66); midroll (6:05 to 6:20, 51 to 53%); goth, ban, 2022 (6:20 to 7:16); the list (7:16 to 8:30); the doctor's hinge (8:30 to 8:37) |
| Section 3 "Jab baarish nahi aayi" | L93 to L129 | 8:37 to 11:55 (28%) | 459 | wheat needs winter rain; 1907; January 1908's false hope; grain only at the foot of the hills; the proverb; 1889; "Riuni jaison ke liye" (10:23); the answer (10:30 to 10:49); 734 villages and the callback (10:49 to 11:19); closing (11:19 to 11:55) |

- **Band:** 1,671 words, inside the Short band's 1,600 to 1,900. The narration runs 11:55 (12:15 with the end screen), down 3 s
  from v4.1. The creep has stopped.
- **Fix 3 worked.** Each section now answers one question:
  - Section 1: who left, and from where.
  - Section 2: who went down and who stayed, the title's two sides.
  - Section 3: what happened when the winter failed.

  The doctor's warning (L91, L92) is a true chapter handoff.

---

## 3. The v4.1 review's fixes (§8): status in v5

| Fix | Status | Evidence |
|---|---|---|
| 1. Stayers' block (L66 "pehla jawab", L79 rewrite, L87 split, L88–L89 cut) | **Fixed** | L66 "Iska pehla jawab ..."; L79 "Garmi ka doosra zariya bhi, ghar ke andar hi tha."; L87 "Razai bhi hoti thi." and L88 Oakley are separate sentences; F67 has moved to "Not in this video". |
| 2. The somebody (L57, L112, L121, L122; q80, q81 look lines) | **Fixed** | All four lines are word for word as proposed, and q80 and q81 carry the family's look line (build.py lines 111 and 112). |
| 3. Section seam (L39, L64, L93) | **Fixed** | `chapter` is at L1, L39 and L93: 3:23, 5:15 and 3:18. |
| 4. Contradicting pictures and look-alikes | **Fixed** | L40's q116 is the hill reaping in April. L82 is swapped (q123, then q54). L16's q110 is the first wave up close. L123's q102 (with q145 added). q47 is a present-day Garhwali villager. q100, q43 and q106 are bare-headed and clean-shaven, so they can't be taken for the Riuni man. q97 has no either/or. q93 has a parapet. All cards say "Jad Tak". The optional q08 and q96 changes are in; the optional L106 swap is not. |
| 5. End the answer on the Bhabar (L115, L116) | **Fixed** | L115 is about the stayers; L116 reads "Aur neeche ke gaon, Bhabar ke garam jungal mein, apni fasal ke paas." and carries `closes=L0`. |
| 6. Average hold about 4 s | **Partly fixed** | There are 161 holds, up from 144, at an average of 4.44 s (5.0 in v4.1) and a median of 4.23 s. But 23 holds still run 6 s or more. The two 8 s cards are not split: L10 (8.7 s) and L118 (8.1 s). The Short target is 3 to 4 s. |
| 7. Small line fixes and retags | **Fixed, except one retag** | L108 is accurate to the proverb, and L111 is split into L110 and L111 (14 and 10 words). The retags on L3 (F45), L32 (+F60), L94 (+F37) and L112 (+F27) are done. **L42 still lacks F27.** The optional cart insert was not taken. |
| 8. Documents | **Partly fixed** | Done: `alt_titles[1]` is now clean; the card `visual` leftovers are gone; the ledger's H1, F17's excerpt and the "Used in" column (v5 line numbers) are corrected; the Riuni village-or-patti Gap is logged; the plan has a v5 section. Not done: (a) Gaps still says "The narration says the animals' warmth rose to the floor above" (ledger line 121), which v5 doesn't say and the bullet above contradicts. (b) The Contradictions razai row still says the script "tells F66 and F67". (c) The old "F7 ... cut in v3" and "Bhotia trade with Tibet ... a whole video of its own" lines sit under the v5 note that contradicts them. (d) `-eval.md` is still byte-identical to `eval.v2.md`. |

**Other v4.1 items:**
- **Riuni's carts against the head loads (L37 against L47 and L48):** still not explained. It is optional and minor.
- **The written appositives at L26 and L50** ("afsar, Charles Sherring, ne"; "padri, Oakley, ne"): unchanged.

---

## 4. New problems in v5, most damaging first

### 4.1 Two second pictures run in the wrong order (L58, L83)

`make_timeline.py` cuts to `frame2` at the line's midpoint, so the second picture has to fit the second half of the sentence.
- **L58** "Log wahan fasal ugaate, | aur kai aadmi jungle mein ped kaatkar achhi mazdoori kamaate."
  - The first half gets q39 (men sawing a felled log), and the second half gets the new q134 (men ploughing a green field).
  - Each picture lands on the other half's words.
  - This is new in v5: q134 was added as `frame2` without reordering.
- **L83** "Bhotia jaanwar haankta ho ya bhedein charata, | uske haath mein takli hamesha ghoomti rehti."
  - The first half gets q55 (a spindle close-up), and the second half gets the new q139 (a shepherd with his flock).
  - Swapped, the wide shepherd meets "bhedein charata" and the close spindle meets "takli hamesha ghoomti rehti".
  - The run then reads q54 (spinning while walking), q139 (shepherd), q55 (spindle), which is a proper wide-to-close build.

### 4.2 The walking family lost its look line (q98, L48)

In v4.1 q98 opened with the `FAMILY` look line, and the v4.1 review marked it fixed. In v5 (build.py line 126) it reads "a Kumaoni
family walking down a hill cart road ...", with no look line.
- L48 is the middle of the "aap" family's walk (q28, then q33 on L46, then q98 on L48, then q80 and q81 on L121 and L122).
- The model will invent a different family for the one shot the viewer most needs to recognise.
- visual-direction: "A prompt that names the person without the look line is a fail."

This regression comes with the L47 rewrite (§4.3). It looks as if the walk was recast as "a common sight" of anybody's family.

### 4.3 L47 steps out of the "maan lijiye" walk, with a colon

L43 to L49 is a present-tense, second-person scene: "aap ... rehte hain", "daal dete hain", "poora parivaar ... utarta hai",
"Raaste par aap akele nahi hain".
- **The break.** v5's L47 ("Raaste par ek nazara aam tha: hal ke bail aage-aage chalte, un par bojh bahut halka hota.") and L48
  ("... peeche chalte") switch to a distant habitual past, and L49 switches back. A half-attending listener hears the narrator leave
  the scene and return.
- **The colon.** v4.1 removed the colon from L87, and v5 brings one into L47. Sarvam may or may not pause at it.
- **The repetition.** "Raaste par" now opens L47 and L49, and "raaste" comes up again at L50, L51 and L54. That is five times in
  eight lines.

"It is a common sight" is the source's wording (F62), but "maan lijiye" (L43) already makes the walk a composite.

### 4.4 L110's picture gives away L111's reveal (q91)

Splitting the old L111 (Fix 7) was right. But the first half's picture, q91, still shows "the father holding a few silver rupee
coins in his palm beside an empty woven grain basket". It comes on screen during L110 ("... Bhabar mein khet nahi the"), 5.5 s
before L111 says "paisa toh tha, par khaana nahi" over q129 (coins over an empty plate). The reveal is shown before it is said, and
the coins are shown twice.

### 4.5 Smaller

- **L79's picture pre-empts L81** (q50, a family huddled under blankets). Fix 1 rewrote L79 precisely so that L81's "... sat kar
  rehte hain" would be the reveal. The picture still gives it away 4 s early. q50 also returns at L115, where it belongs.
- **"Razai bhi hoti thi" (L87) is now an answer to an unasked question.** Without the F67 lines, nothing in the film sets up the
  trend's "bina razai" claim, so the myth-bust reads as a flat aside.
  - The fix costs two words and claims nothing about the viewer.
  - This is optional.
- **L98 and L123, both optional, are mildly reversed:**
  - L98: the clouds (q144) fit "Aasmaan aksar baadalon se ghira rehta", and the farmer looking up (q65) fits "... aur log himmat
    haarne lage".
  - L123: the present-day grandmother (q145) fits "Kya aapke gaon mein bhi ...", and the road of families (q102) fits "... jab aadha
    gaon kahin aur chala jaata tha".
- **L40 now carries F27, which it doesn't need,** while L42 ("garam jungal"), which does need it, still doesn't have it.

---

## 5. Research: lines changed or added in v5, checked against the sources

Sources:
- S1 = `dli.csl.2925.txt` (Almora gazetteer, 1911);
- S2 = `GarhwalGazetteer.txt`;
- S3 = `india.history.resource.469.txt`;
- S6 = Oakley;
- S12 = Renny (1850).

| Line | Says | Ids | Source (flattened OCR) | Verdict |
|---|---|---|---|---|
| L47, L48 | a common sight on the road: plough bullocks in front, very lightly laden; men, women and even small children carry the household goods on their heads behind | F62 | S1 p. 36: "it is a common sight to see a family pursuing its way down a cart-road to its Bhabar cultivation, driving the plough cattle in front, empty or but lightly laden, while the men, women and even the little children bear their household property on their heads" | Matches. "Bahut halka" fairly covers "empty or but lightly laden". |
| L57 | "aap", with the people of neighbouring villages, build huts of branches and grass-and-leaf thatch | F28 | S3: "the inhabitants of neighbouring villages in the hills usually canton together and construct for themselves temporary sheds of boughs of trees with roofs of thatch or leaves" | Matches. "Aap" sits inside the "maan lijiye" composite. |
| L66 | "the first answer" lies in a place still seen in many old hill houses | F55 | S11 (2022, Garhwal): the ground floor "goshal or goth" | Fair. "Pehla" removes v4.1's overpromise. |
| L79 | the second source of warmth was also inside the house | F56 | S12 p. 417: "crowding together for mutual warmth and shelter" | Matches. |
| L87, L88 | razais existed; in 1905 Oakley wrote that the purohit got a razai in winter | F66 | S6 p. 194 (verified in v4.1) | Matches. |
| L108 | a Garhwal proverb for the months before the harvest | F13 | S2 p. 41: "in March and July before the harvests come in" | Matches. v4.1's "is mausam" slip is fixed. |
| L110, L111 | then some lower-Kumaon families had no Bhabar fields; that winter they had money but no food | F37 | S1 p. 59: "Those inhabitants of the southern parganas who had no Bhabar cultivation found themselves without food, though by no means without money." | Matches. |
| L112 | for people like Riuni's, going down was escaping not just the cold but hunger too | F37, F43, F61, F27 | F61 (S1 p. 216): Riuni "also have cultivation in the Bhabar"; F37 above; F27 (S1 p. 293): Tanakpur Bhabar migrants come "for the sake of the warmth" | A fair inference. The warmth half rests on F27, which is about Kali Kumaon hillmen in the Tanakpur Bhabar, not Barahmandal. "Riuni jaison" is a hedge that carries it. |
| L116 | the lower villages: in the warm Bhabar forest, near their crops | F43, F61, F27 | the rows above | Matches. |
| L121, L122 | the Bhabar harvest is cut and "aap" come home; the old men's wait ends | F43, F61, F45 | S1 p. 83: "do not return until after the rabi harvest has been reaped"; "one or two decrepit old men left to guard the property of the absentees" | Matches. |
| L3, L32, L94 | retags | F45; F45 + F60; F48 + F37 | as in v4.1 §5 | Correct now. |

- **Nothing new says more than its source.** The research pass holds.
- **F38 (734 villages)** was not re-checked online. It is unchanged since v4.
- **Confirmed for the Riuni gap:** Atkinson (`india.history.resource.107695.txt`, p. 405) lists "Rydni" among the old parganas
  "included in Bārahmandal" as pattis. So Riuni as a patti of Barahmandal is now confirmed. Whether the cart-road village lies in
  that patti is still unconfirmed, though it is very likely.

---

## 6. Visual plan

| Measure | v4.1 | **v5** | Target |
|---|---|---|---|
| Holds | 144 | **161** | about 180 for 4.0 s |
| Average and median hold | 5.0 s, 4.7 s | **4.44 s, 4.23 s** | Short: 3 to 4 s |
| Longest | 8.7 s (L10 card) | **8.7 s (L10 card)**; L118 card 8.1 s | never more than 15 s |
| Holds of 6 s or more | 41 | **23**: L10, L13, L21, L25, L33–34, L46, L51, L53, L55, L56, L61–62 (7.75 s), L69, L71, L73, L76, L77, L102, L103, L105, L115, L118, L126, L128 | |

- **The 16 new second pictures** (q130 to q145) are sourced in subject and well chosen. q131 (salt into a brass bowl), q133 (the
  girl steadying her load) and q143 (the same terrace in April) are the best of them.
- **Two of them land in the wrong half (L58, L83)**, and two more are mildly reversed (L98 and L123, both optional).
- **Prompt hygiene is clean:**
  - one identical style prefix on every prompt;
  - no Devanagari, no "photo", "archival", "vintage" or "illustration";
  - present-day frames are marked "present day".
- **Look lines** are word for word in q04, q05 and q81 (the old man), in q13, q54, q56 and q139 (the Bhotia), and in q28, q33, q80
  and q81 (the family). **q98 is missing it** (§4.2).
- **Faces weren't checked,** because no pictures exist yet.

---

## 7. Scorecards

### 7.1 script-base 10-point review: 8.0 / 10 (pass)

| # | Item | Score | Evidence |
|---|---|---|---|
| 1 | The title is delivered | 1 | The question is asked at L7 (0:24). The high villages go to the camps (L17 to L31) and the lower ones to the Bhabar (L39 to L60), and the answer is restated at L113 to L116, ending on the Bhabar. |
| 2 | The hook proves the click in 30 s | 1 | L1 to L7: a stamp, an empty Riuni guarded by one or two old men, and the question at 0:24. |
| 3 | The introduction sets context, stakes and payoff | 1 | L8 to L15: 5 lakh, then 36,000 fewer; 2 in 100; the road, the house and the failed winter; "sarkari record". |
| 4 | Simple, spoken language | 0.5 | 83 of 129 lines (64%) have 14 words or fewer, and v4.1's ceiling line and fragment are gone. Against it: 11 lines run 19 to 21 words (L10, L12, L16, L26, L29, L54, L66, L81, L82, L84, L96); L47 brings in a colon; L26 and L50 keep the written appositive "afsar, Charles Sherring, ne". |
| 5 | One essence | 1 | The F67 word detour is cut. Every block serves where the villages went or how the stayers got through (L64), and that pays off into the climax (L91, L92, L112). |
| 6 | The body escalates, joined by open loops | 0.5 | Real loops at L38, L61 to L66 ("pehla jawab") and L91 to L93; the stakes rise from L93 to L119. But L79 to L90 is still a level list opened by signposts ("doosra zariya" L79, "Odhne ke liye kambal the" L82, "Razai bhi hoti thi" L87, "Khaane mein" L89). |
| 7 | Every point answers why, what and how, with evidence, shown | 1 | Every point stands on a named record, with its picture written in (L16, L26, L50, L73 to L77, L80 and L81, L95 to L106, L118). |
| 8 | It is a story | 0.5 | Much better: one thread now runs from the "aap" of L43 through L57, L106 ("jab aap garmi mein ... utarkar"), L112 ("Riuni jaison"), L121 and L122, to "aapke gaon" (L123). But "aap" is absent from 5:17 to 9:58, and the 1907–08 climax is about "log" (L98, L102). |
| 9 | The ending was planned; midroll; closing | 1 | The homecoming lands (L120 to L122). The midroll is at 6:05 to 6:20 (51 to 53%), right after L66's loop. Then the comment question (L123, L124), like and subscribe (L125), the next video (L126, L127), the sign-off and a 20 s end screen. |
| 10 | It is edited | 0.5 | v4.1's slips are fixed (L108, L111, L122, "Jad Tak", alt title). New ones: L58 and L83 have reversed second pictures, q98 has lost its look line, q91 spoils L111, and L47 has a tense break and a colon. |

### 7.2 Storytelling: 8.0 (pass)

| Dimension | Score | Evidence |
|---|---|---|
| Opening strength | 9 | L1 is a stamp; the Riuni micro-story ends on its question at 0:24 (L2 to L7); the promises are done by 1:06 (L12 to L14). Minus: the first spoken sentence is a census sentence. |
| Curiosity | 8 | Real questions at L7, L11, L38, L64 to L66 and L91 to L93. L66's "pehla jawab" makes the viewer expect a sequence. Minus: L64 is the trend's own question. |
| Story density | 7 | The band's count is met (the Rambang, the walk, goth and ban, 1907–08). But L55 to L59 and L79 to L90 are still lists between stories. |
| Anecdote quality | 8 | 1907–08 has 9 of the 10 steps, with reveals at the ends of sentences (L96, L99, L101, L102, L106). The Rambang is a full vignette with a payoff (L31). The walk has reveals (L48, L53) but no turn. |
| Pacing | 8 | Something new arrives every 5 to 15 s. The cut detour removes 11 s from the slow patch, and the list now varies between testimony (L81, L88), explanation (L83, L84) and a stat card (L86). The average hold is 4.4 s. Minus: L79 to L90 still reads as a list, and the closing runs 36 s. |
| Suspense | 8 | Withheld and paid: Riuni (L7 to L39), 2 in 100 (L11 to L23), the British custom (L13 to L73), the failed winter (L14 to L95). |
| Re-hooks | 8 | No gap over 60 s (checker). Hinges at L8, L20, L32, L34, L49, L55, L61, L65, L66, L75, L91, L92 and L99. |
| Emotional connection | 8 | The old men open the film (L5), return among the stayers (L65) and have their wait end (L122). The family we followed down comes home (L121, with q80 and q81). There is a real low: January's false hope dying in February (L99 to L102). Minus: the middle act's people are thin (§7.1 item 8). |
| Spoken-Hindi quality | 7 | Natural Hinglish; "Aur/Par/Lekin/Phir" are not overused (13 of 129 openers); the fragment is fixed. But there are 11 lines of 19 to 21 words, L47's colon and tense break, and the L26 and L50 appositives. |
| Chapter progression | 8 | Fix 3 gives each section one question and a real handoff (L38 to L39, L91 and L92 to L93). Seeds are paid (L13 to L73 and L78; L14 to L95; L54 to L82; L2 to L65 to L122). Minus: time still hops 1901, 1910, 2022, 1850, 1911 and 1905 inside section 2 (L70 to L91). |
| Final payoff | 9 | An honest answer that ends on the film's own reveal (L116). A callback that changes the opening's meaning (L117 to L122: then the emptiness ended in spring, now it doesn't). Lines worth repeating: L31, L112 and L119. Minus: L119's "March mein" against L120's "March-April". |

Average: 88 / 11 = **8.0**. No dimension is below 7.

### 7.3 Research: 8.3 (pass)

| Dimension | Score | Evidence |
|---|---|---|
| Claim traceability | 9 | Every fact line has ids; the checker resolves all of them; v4.1's weak tags on L3, L32, L94 and L112 are fixed; "Used in" now cites v5 lines. Minus: L42 lacks F27, and L40's F27 is decorative. |
| Source accuracy | 8 | Every changed line matches its source (§5), and L66's overpromise is gone. Small framings remain: L78's "pahadi gharon" widens "Garhwali houses"; L83's shepherd becomes a Bhotia; L112's warmth half leans on F27 (Kali Kumaon). |
| Chronology | 8 | Every jump is stamped. L109's "1889" is the winter of 1889–90. The L43 walk is a composite, covered by "maan lijiye". |
| Quote provenance | 9 | No quotation marks. L101 gives the book's words in reported form. L127 is attributed reported speech from an `account` row. |
| Reported vs established | 8 | Attribution comes about once a minute and naturally (L15, L16, L26, L50, L73, L75, L81, L88, L91, L101, L126, L127). The checker finds no window over 2. |
| Unsupported specificity | 9 | No invented names, numbers or weather. "Bahut halka" (L47) stays inside "empty or but lightly laden". |
| Missing evidence | 7 | The Riuni gap is now logged, and F17's excerpt is complete. But Gaps still describes narration that doesn't exist (ledger line 121), the Contradictions row still says F67 is told, and there is no v5 evaluation file. |

Average: 58 / 7 = **8.3**.

### 7.4 Hard fails

**None.**
- **HF9:** the checker finds no 30 s window with more than 2 attribution phrases, and there are no disclaimer phrases.
- **HF10:** the midroll and the closing sequence are the owner's own rule (script-base §7).
- **HF8:** every loop closes (L7 at L116, L11 at L23, L38 at L39, L64 at L90, L91 at L92 to L106).
- **HF5 and HF6:** prompts and cards are clean.

---

## 8. Remaining fixes that matter, most damaging first

None of these changes a fact or the runtime by more than a word or two.

### Fix A. Put the second pictures in the right halves (L58, L83)

| Line | Change |
|---|---|
| L58 | Swap `frame` and `frame2`, with `prompt`/`prompt2` and `visual`/`visual2`. The first half gets q134 ("Hill men ploughing a green field in the Bhabar in winter") on "Log wahan fasal ugaate", and the second half gets q39 ("Hill men sawing a felled log in the forest") on "... ped kaatkar achhi mazdoori kamaate". |
| L83 | Swap. The first half gets q139 ("A shepherd on a high meadow with his flock, spindle turning") on "... jaanwar haankta ho ya bhedein charata", and the second half gets q55 ("A hand spindle turning, wool drawn from a bundle") on "uske haath mein takli hamesha ghoomti rehti". |
| L98, L123 (optional) | Swap both: q144 then q65, and q145 then q102. |

### Fix B. Give the walking family its look line back (q98)

In `build.py` line 126, restore the v4.1 scene:

`FAMILY + ", walking down a hill cart road in early November, the man, the woman, the grandmother and even the two small children carrying bundles of bedding, brass pots and baskets on their heads, medium shot, determined"`

### Fix C. Keep the walk in the present tense, without the colon (L47, L48)

| Line | Replacement (text) | Devanagari (say) | Ids | Picture |
|---|---|---|---|---|
| L47 | "Hal ke bail aage-aage chalte hain, un par bojh bahut halka hota hai." | "हल के बैल आगे-आगे चलते हैं, उन पर बोझ बहुत हल्का होता है।" | F62 | q97, then q132 (unchanged) |
| L48 | "Aur aadmi, auratein, yahan tak ki chhote bachche bhi, ghar ka saamaan sar par uthaaye peeche chalte hain." | "और आदमी, औरतें, यहाँ तक कि छोटे बच्चे भी, घर का सामान सर पर उठाए पीछे चलते हैं।" | F62 | q98 (with Fix B), then q133 |

**What this does:**
- L43 to L49 become one present-tense scene again.
- The colon goes, along with one of the five "raaste" in eight lines.
- It costs 2 words.

### Fix D. Don't show the coins before they're said (q91, L110)

Replace q91's scene with: "a Kumaoni hill family standing at the edge of their bare winter terrace around 1889, watching a line
of other families with cattle going down the path toward the plains far below, medium wide shot, left behind". Also set the
`visual`: "A hill family with no Bhabar land watching others go down".

L111's q129 (coins over an empty plate) then carries the reveal alone.

### Fix E. Let L81 make its own reveal (L79's picture)

L79's `frame` q50 shows the huddle 4 s before L81 says it. Replace it with a new frame:
- **Scene:** "the low closed wooden door and small shuttered window of a Garhwal stone house on a winter night around 1850, a thin
  line of warm light under the door, frost on the step, medium shot, quiet".
- **`visual`:** "A closed house on a winter night: the warmth is inside".

Keep q50 at L115.

### Fix F. Optional: set up the razai line (L87)

| Line | Replacement | Devanagari | Ids |
|---|---|---|---|
| L87 | "Aur haan, us zamaane mein razai bhi hoti thi." | "और हाँ, उस ज़माने में रज़ाई भी होती थी।" | F66 |

"Aur haan" marks it as a correction, aimed at the 13.6M-view "bina razai" trend, without claiming anything about the viewer. It
adds 4 words.

### Fix G. Housekeeping (documents only)

- **Ledger:**
  - In Gaps (line 121), delete "The narration says the animals' warmth rose to the floor above as the reason the arrangement made
    sense, without a number. (The physical reasoning is common knowledge; no claim id.)".
  - In the Contradictions razai row, change "v4.1 drops 'bina razai' and tells F66 and F67" to "v5 tells F66 only; F67 is kept for a
    Chand-raja video".
  - In "Not in this video", delete the stale "The Commissioner's ban (F7) ... cut in v3" and "Bhotia trade with Tibet ... a whole
    video of its own" lines.
  - Add to the Riuni gap: Atkinson (`india.history.resource.107695`, p. 405) names Rydni as a patti of Barahmandal.
- **`script.json` facts:** add F27 to L42 ("garam jungal"). F27 can come off L40.
- **The eval:** write `pahad-ki-sardi-100-saal-pehle-eval.md` for v5. It is still the v2 file.

### Fix H. Optional: bring the average hold under 4.2 s

Split L61 and L62 (q42, 7.75 s): give L62 a second picture of "smoke rising from many roofs across a winter valley at dusk" (F40).
If the card component allows a `frame2`, also split the L10 and L118 cards (8.7 s and 8.1 s): q06 (the census) and q78 (today's
empty houses).

**Not recommended:** rewriting the stayers' list (L79 to L90) again. It is now on the point and sourced, and it pays off into L91.
Turning it into a story would mean new material (a named stayer), which the sources don't give for Riuni. The lists are what keep
story density at 7 and item 6 at 0.5, and that is the price of the honest evidence base.

---

## 9. What is genuinely fine (don't touch)

- **The hook and promise stack (L1 to L15).**
- **The Bhotia section and the Rambang (L16 to L31).** "Barf ne unke gaon chheen liye the, unka gaana nahi" is the film's best line.
- **Riuni's prosperity twist (L32 to L39),** and the walk's sourced human details (L50 to L54).
- **"Ek baat ulti hai" (L61 to L63).**
- **The goth, the ban and "aaj bhi zinda" (L70 to L78).**
- **The 1907–08 story and the hinge into it (L91 to L106).**
- **L112,** now with Riuni in it.
- **The answer ending on the Bhabar (L116),** the callback (L117 to L122) and the closing.
- **Fixes 1 to 5,** exactly as applied.

---

## 10. What I could not verify

- **Faces.** No pictures exist yet, so I couldn't run a contact sheet.
- **The audio.** I used scratch timings per line, so I couldn't hear where the midpoint cut falls inside each sentence, nor how
  Sarvam handles L47's colon or the L26 and L50 appositives.
- **F38** (734 villages): not re-checked online.
- **Whether the Riuni cart-road village lies in the Riuni patti:** likely, but not confirmed (§5).
