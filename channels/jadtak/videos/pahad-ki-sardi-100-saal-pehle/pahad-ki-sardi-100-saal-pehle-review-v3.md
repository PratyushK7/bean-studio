# Independent review of script v3: "100 saal pehle sardi aate hi pahad ke poore gaon kahan chale jaate the?"

Reviewer: an outside script editor and fact-checker who did not write the script, 8 Dec 2026.

**What I read:** the script-base SKILL; the jadtak-documentary SKILL and its references (evaluation, hindi-narration, anecdote-engine,
chapter-architecture, visual-direction); voice-jadtak; every field of `script.json` (125 lines); the ledger; the plan; the
competitor files (the V1 and V4 transcripts at their key beats, and the top comments of all four videos); and the period sources in
`research/sources/` (the OCR texts, plus the 2022 PDF read with pypdf).

**What I ran:** `scriptcheck.py` using the v3 scratch timings (`scratch/scratch-narration-lines.json`, 125 entries). Result: 0 hard
fails, 0 warnings, 1,620 words, 11:28 of narration plus a 20 s end screen, so 11:48 in all. The checker tests form only.

**How to read the references:** "L12" means line 12 of `script.json`, counting from 1. Times come from the v3 scratch narration.
Every replacement line is given in Hinglish. Its Devanagari `say` must be changed to match; I give the Devanagari for the main
replacements.

---

## 1. Verdict

| Scorecard | Score | Pass mark | Result |
|---|---|---|---|
| script-base 10-point review | **7.0 / 10** | 8 | fail. The house rule says a script below 8 is rewritten, not patched |
| Storytelling (11 dimensions) | **7.1** | average ≥ 8, none below 7 | fail. Story density and emotional connection both score 6 |
| Research (7 dimensions) | **7.4** | average ≥ 8, none below 7 | fail. Source accuracy and missing evidence both score 6 |
| Hard fails (evaluation.md) | **0** | 0 | pass, with one borderline card (L82) |

**Summary.** v3 is clearly better than v2. Its first five minutes are the strongest writing on this topic I have seen from the channel:
- an original hook: Riuni, emptied except for one or two old men guarding everyone's property (L2 to L7);
- an honest correction: most people stayed in the hills (L60 to L62);
- a callback that changes what the opening meant: back then the emptiness ended in March, and today it does not (L114 to L119).

The second half is where it fails.
- **It repeats the competitors' payoff.** After the midroll it re-runs the trend's best-known reveal: animals under the floor as the
  heater, togetherness, and "it wasn't one thing". L13 already gave this away at 0:54, and the 13.6M, 6.6M and 456k viewers of V1,
  V2 and V4 have seen it.
- **The climax is off-title.** The 1907 section (8:20 to 10:03) is a drought story. It answers neither the new title's question nor
  how people survived the cold.
- **No single person carries the film.**

**Research.** The research is broadly faithful. I checked 33 claims against the source texts, and most match them almost word for
word. There are, however, six or seven context slips. The material that would fix the weak half is unused, in the same books.

**What to do.** This doesn't need a restart.
- L1 to L62 need line fixes.
- L63 to L113 need a rewrite around two storylines the sources already give:
  1. The British tried to take cattle out of the house, yet cattle still come into the goth in winter today (S2 p. 65 against S11).
  2. Bhabar fields protected families against a failed winter. In 1889, families with no Bhabar land "found themselves without food,
     though by no means without money" (S1 p. 59, F37, already in the ledger).

---

## 2. Measured structure (v3 scratch timings)

| Part | Lines | Time | What happens |
|---|---|---|---|
| Hook | L1 to L7 | 0:00 to 0:26 | The 1901 count; Riuni empty except one or two old men; the title's question at 0:23 (L7) |
| Proof and promise | L8 to L15 | 0:26 to 1:10 | About 5 lakh people, then 36,000 fewer; one valley keeps 2 in 100; three promises (the road, the house, the failed winter); "from the records" |
| Ch 1 "Khaali gaon" | L16 to L37 | 1:10 to 3:16 | Snow; "do badi awaajahi" with a source card (1:20); the Bhotias trade, leave and camp; Byans 3,226 to 68 (2:04); Dharchula; Sherring's Rambang (2:25 to 3:05); back to Riuni |
| Ch 2 "Neeche ka raasta" | L38 to L62 | 3:16 to 5:32 | Riuni in the second movement; the Bhabar defined; "aap" in Kali Kumaon sow, pack and walk; Oakley's road; Tanakpur 5,515 to 12,812; life in the Bhabar; rinderpest; "most stayed" (5:20) |
| Ch 3 "Jo ruk gaye" | L63 to L125 | 5:32 to 11:28 | The question; midroll (5:44 to 5:59, 50 to 52%); the goth (5:59); the 2022 study; the 1850 doctor; weavers, food, light; "yahi unka heater tha" (8:11); 1907 (8:20 to 9:39); hunger proverb, chuwa, pumpkin (9:39 to 10:03); the answer (10:03 to 10:25); the callback (10:25 to 10:53); the call to action from 10:53 (95%) |

- **Chapter lengths:** 3:16, 2:15 and 5:56. Chapter 3 is 52% of the film and carries two separate questions.
- **Band:** 1,620 words, at the very bottom of the Short band's 1,600 to 1,900.

---

## 3. The 13 roast items: were they fixed?

| # | Roast item (v2) | v3 | Evidence |
|---|---|---|---|
| 1 | A nostalgia title hiding a research paper | **Fixed** | The new title promises the migration mystery, and L1 to L62 deliver it. Caveat: L63 re-asks the old title's question ("bina razai aur heater ke, sardi kaise kaati?"), and the back half answers that question instead. |
| 2 | A copied, pre-spoiled hook and the "animals are the heater" twist | **Partly** | The hook is new and the channel's own (L1 to L7). The twist is still chapter 3's payoff. L13 and its picture q09 give it away at 0:54, L64 withholds it across the midroll, and L68 to L74 reveal it. L88 ("Goth ki garmi, ek-doosre ka saath ... yahi unka heater tha, aur yahi razai") and L113 ("Jawab koi ek jugaad nahi tha. Jawab poora saal tha.") follow the shape of V1's close (16:18 to 16:48: "सबसे बड़ा हीटर ... एक चीज नहीं बल्कि पूरा समाज ... एक दूसरे की गर्मी") and V4's "यही रसोई, यही हीटर" (3:57). |
| 3 | A bibliography in the first minute | **Fixed** | One trust line comes at 1:05 (L15). The named sources are spread out: the 1911 gazetteer at L18 (1:20, with a source card), Sherring at L29, Oakley at L47, the 2022 study at L71 and the 1850 doctor at L76. |
| 4 | An unsourced claim that cattle body heat warmed the house | **Partly** | The explicit claim is gone, and L73 is sourced (cooking downstairs "to keep the upper floors warm", F55). But L88's "Goth ki garmi ... yahi unka heater tha", and the pictures q09 and q49, still say the animals heat the house. The only evidence is present-day Garhwal (2022). The 1910 Garhwal gazetteer says that cowsheds "in most villages" were already separate from the house (S2 p. 65). |
| 5 | Oakley's oak-log fire misread as village life; dried pumpkin flour as winter cooking | **Fixed** | The oak-log is cut. The pumpkin flour has moved to the hungry months (L108), which is a fair reading of S2 p. 41. A new, smaller Oakley slip appears: a Kali Kumaon family (L40) is put on Oakley's road, which is the bridle path from the Gola river at Kathgodam up to Almora (S6 pp. 29 to 30), a different route about 55 km (in a straight line) west of the Kali Kumaon to Tanakpur road. |
| 6 | Calling leaving "the biggest jugaad" when about 1 in 10 moved | **Fixed** | L59 says "kai gaon". L60 to L62: "zile ke zyadatar log sardi mein pahad mein hi rehte the". |
| 7 | A dozen big numbers read aloud | **Partly** | The numbers are rounded and set as before-and-after pairs. Still, 9 population figures are spoken (L9, L10, L11, L24, L25, L51, L52, L82, L115), plus 10 years, and three of the figures come in the first 50 s. The cards show the exact figures (501,938; 36,045; 3,226; 68; 5,515; 12,812; 2,412). |
| 8 | A drought report replacing the cold story; a famine policy as the neat ending | **Partly** | The policy is no longer the thesis, and "Bas ek shart thi" (L89) is a good hinge. But 1907 and the hunger foods take 1:43 (8:20 to 10:03) in the climax slot and answer neither the new title nor the cold. L103 still closes the climax on the policy. L100 now hides that the grain was a loan. |
| 9 | No person to care about | **Partly** | The Riuni old men open and close the film (L5, L6, L119), and a second-person family walks down (L40 to L50). But nobody has a want and an arc. The family disappears after L50. L70 ("Aap upar sote, aur aapke neeche goth mein gaayein aur bail") contradicts it, because that family left with its cattle at L45. |
| 10 | Signposting ("ab khaana") | **Partly** | There is no "ab khaana". But L75 to L87 is a list joined by soft signposts ("Garmi ka ek aur zariya tha", "Odhne ke liye ...", "Khaane mein ...", "Lambi raaton mein roshni ke liye ...") and summed up in a four-item list (L88). |
| 11 | A sad ending followed by "like kijiye" | **Fixed** | The sad figure (734 villages, L115) comes first. The film ends on the homecoming and the old men's wait ending (L117 to L119), and only then on the closing. |
| 12 | A sign-off copied from the 13.6M video | **Fixed** (the sign-off) | L125 is the channel's own template. Remaining echoes: L121 "Comment mein zaroor likhiye" is V1's exact wording (17:27, "कमेंट में जरूर लिखिए"), and L113 copies V1's final thesis shape (see item 2). |
| 13 | Pictures holding 9 to 29 s | **Partly** | The average hold is now 5.9 s (5.8 s for stills), the median 5.6 s, and the longest 15.1 s (the midroll title card, L65 to L67). The target for a Short is 3 to 4 s. Twenty-three holds last 8 s or longer, which is 31% of the runtime. |

**Tally:** 6 fixed (1, 3, 5, 6, 11, 12), 7 partly fixed (2, 4, 7, 8, 9, 10, 13), none not fixed.

---

## 4. New problems v3 introduced

1. **The midroll's open loop is fake.** At 0:54, L13 and its cutaway picture q09 ("cows ... lying on straw, above them ... a hill family
   asleep") reveal the goth. Five minutes later, L64 withholds that same goth across the midroll (5:37 to 5:59).
2. **Chapter 3 re-creates the competitors' payoff** (roast item 2). For the trend's audience, the second half is a video they have
   already watched.
3. **The 1907 climax (73 to 88% of the film) answers neither the new title nor the cold.**
4. **"Aap" is two different people.** The same "aap" migrates with its cattle (L40 to L45) and then sleeps above its cattle all winter
   (L70).
5. **The geography is stitched together.** The Kali Kumaon family (L40) walks Oakley's Almora to Kathgodam road (L46 to L47) and
   arrives at Tanakpur (L51), on a different road about 55 km (in a straight line) further east. Oakley also travels up while the families go down (q83 gets that right).
6. **Two "cost" beats are raised and then dropped:**
   - rinderpest (L57 to L58);
   - the doctor's view that crowding spread disease (L78). This turns "ek-doosre ka saath" into a disease carrier two lines after the
     script calls it warmth (L75), and ten lines before L88 lists it as the heater.
7. **"Jama anaaj" has no source.** It is one of L88's four pillars and appears on the card, but no line establishes stored grain. Its
   tag, F9, is about straw stacked in trees.
8. **Chapter 3 is 5:56 long (52%) and carries two questions:** how the people who stayed lived, and what happened when the winter failed.
9. **Pasted look lines produce prompt bugs:**
   - q31 (L43) pastes the whole family into a one-man shot of scattering seed, so the model will draw five people sowing;
   - q49 (L74, L112) pastes the house's exterior (slate roof, carved verandah) into an interior shot.
10. **L82's card carries the wrong year.** Its subtitle reads "2,870 kambal bunkaron mein se, Almora, 1911". The figures come from the
    1901 census (S1: "The figures of the 1901 census show ..."), so "1911" is the book's publication year acting as a source tag,
    and it gives the wrong date.
11. **The plan and ledger are out of date:**
    - The plan still describes v1 and v2. It has no v3 framework sheet, loop table or withheld table.
    - The ledger's "Not in this video" still lists chuwa (F14), rinderpest (F58) and the Tibet trade, all of which v3 now uses.
    - Its Gaps note describes narration v3 doesn't have ("the animals' warmth rose to the floor above").
    - Its Contradictions row says the cattle ban is "both told", but v3 tells neither side.
12. **Smaller issues:**
    - "Sau saal pehle" (L117) for 1901, which is 125 years ago.
    - L113, L124 and L125 each hold two sentences, against the rule of one spoken sentence per line.
    - "man-rog" (L58) will be voiced "मनरोग", which a Hindi ear hears as "मन रोग" (illness of the mind).

---

## 5. Fact-check against the source texts

Sources:
- S1 = `dli.csl.2925.txt` (Almora gazetteer, 1911)
- S2 = `GarhwalGazetteer.txt` (1910)
- S3 = `india.history.resource.469.txt` (Atkinson, vol. II)
- S4 = `wbsl.19297.txt` (Atkinson, vol. III)
- S6 = `holyhimalayareli00oaklrich.txt` (Oakley, 1905)
- S7 = `westerntibetbrit00sherrich.txt` (Sherring, 1906)
- S11 = `iia-2022-dhobekar-gupta.pdf`
- S12 = `in.ernet.dli.2015.53201.txt` (Renny, 1850)

Pages are the printed pages near the passage.

| Line | What the script says | Ids | Source and what it says | Verdict |
|---|---|---|---|---|
| L2, L5, L6 | In Riuni, all winter, only one or two old men stay, guarding the others' houses and goods | F45 | S1 p. 83: "in Riuni, for instance, the total cold weather population consists of one or two decrepit old men left to guard the property of the absentees" | Matches. S1 also calls Riuni "one of the more prosperous villages ... on the Ranikhet cart road", with houses costing "as much as Rs. 5,000" (p. 108), and says Riuni's people had Bhabar fields (p. ~216). Neither fact is used. |
| L9, L10 | About 5 lakh people before winter; on 1 March 1901, "sardi ke beech", over 36,000 fewer | F40 | S1 p. 82: 501,938 in the "preliminary census" of autumn 1900, and 465,893 on 1 March 1901 | The numbers match (difference 36,045). "Sardi ke beech" is a stretch: S1 calls the 1 March figure the "spring population", and the lower villages return about mid-March. Say "sardi ke aakhir mein". |
| L11, L24, L25 | One valley keeps 2 in 100; Byans goes from 3,226 to 68 | F41 | S1 pp. 82 to 83 | Matches (68 / 3,226 = 2.1%). |
| L18, L19 | Two big movements every winter | F40, F42 | S1 p. 82: "Two well-defined but quite independent general movements" | Matches. |
| L20, L21 | Bhotias of Johar, Darma and Byans trade with Tibet; they bring wool, salt and borax and sell them in hill villages | F52, F53 | S1 pp. 66 to 68 and 98 to 99. On the way south, villages along the route buy "such salt and wool as they require", and the rest "reaches the plains at Haldwani, Tanakpur, or Ramnagar" | Small stretch: borax isn't sold in the villages. |
| L22, L23, L26, L27 | By mid-November the high villages are under snow; the whole village moves south; women and children wait in camps with the flocks; the men make many trips to the foothill markets | F42 | S1 p. 82 | Matches. |
| L28 | Dharchula becomes the winter base of many Bhotias | F24 | S7 p. 22: "the cold weather rendezvous of very large numbers of Bhotias" | Matches. |
| L29 to L33 | Sherring, 1906: choosing a spot for the Rambang is one of the first jobs in the winter camp; young people sing all night and marriages are arranged; two girls wave a long sheet to invite another village's boys; it can be seen for miles | F54 | S7 pp. 105 to 107 | The descriptions match. Two overreaches: (1) S7 says "The Bhotias of Johar and Niti look down upon the Rambang ... having given it up many years ago", so "in deron" in L29, coming after L20's "Johar, Darma aur Byans", over-generalizes; (2) Sherring's "really a very pretty custom" is about the sheet-waving only, and his view of the Rambang itself is hostile ("very disreputable"). Keeping only his descriptions is acceptable. |
| L38, L41 to L44 | The lower villages go down as the rains end and fever falls; they roughly sow the hill fields first and reap them on return | F43 | S1 p. 83 | Matches. S1 also names the main destination, "the Naini Tal Tarai, but numbers visit the Tanakpur Bhabar". Saying only "Bhabar" is an acceptable simplification. |
| L40, L46 to L50 | "Aap" live in Kali Kumaon; on the road Oakley describes, crowds of families with loads go down in early November | F27, F26 | S6 pp. 29 to 30: Oakley leaves the cart road, crosses "a suspension bridge across the Gola river", climbs a zigzag path, and Bhim Tal is "about seven miles from Kathgodam" | Context slip. Oakley's road is the Kathgodam to Almora bridle path, not the Kali Kumaon to Tanakpur route. Oakley's own lines match (early November, families, household goods, women with "fairly heavy loads"). |
| L51, L52 | Tanakpur: about 5,500 before winter, over 12,000 on 1 March, more than double | F44 | S1 p. 83: 5,515, then 12,812 (police circle) | Matches. |
| L53 | Nearby villagers build shelters of branches together, roofed with grass and leaves | F28 | S3: "usually canton together and construct for themselves temporary sheds of boughs of trees with roofs of thatch or leaves" | Matches. Atkinson says it of herders who take cattle to the Bhabar from October until May. |
| L54 to L56 | Green grass while the hills are dry; a crop; good wages from felling trees; the year's salt, sugar, iron and cloth from Bhabar markets | F25, F27, F46, F29 | S6 p. 23; S1 p. 83 | Matches. The crop in L55 is supported by F43 and F25, not by F27 (tag slip). |
| L57, L58 | "Man-rog", a deadly disease, almost always arrived with cattle returning from the Bhabar | F58 | S1 p. 36: "in almost all cases is imported from the Bhabar by animals returning from their winter grazing grounds. The disease is very deadly" | Matches. Unused on the same page: "usually take effective measures for the segregation of infected animals"; and "a family pursuing its way down a cart-road to its Bhabar cultivation, driving the plough cattle in front, empty or but lightly laden, while the men, women and even the little children bear their household property on their heads". |
| L61 | Even so, most of the district's people stayed in the hills in winter | F40 | S1 pp. 82 to 83 | A fair inference from the counts. S1 itself says only that "a considerable proportion ... spend their cold weather away from home". |
| L68 to L70 | The ground floor is the goth and holds the cattle; the family lives above | F4, F5 | S1 p. 113; S4 (Atkinson 1886: "lower Story (goth) used for housing the cattle ... first floor (majhyalo)") | Matches for Kumaon. The same S1 sentence goes on: "with the growth of more luxurious ideas, a general tendency to build separate sheds for the cattle". |
| L71 to L74 | A 2022 study of old Garhwal houses: animals stay outside in summer and come into the goth in winter; cooking moves downstairs so the upper floor stays warm | F55 | S11 PDF p. 5 (printed p. 16): "On summer days, the cattle are kept outside. However, on winter days, they are kept inside the ground floor space ... this space is used for cooking to keep the upper floors warm in winter times." | The excerpt matches exactly. The context is present-day traditional houses in Garhwal (Uttarkashi; the site plan is Koti-Banal). The 1910 Garhwal gazetteer says "The cowsheds are in most villages also removed from the main habitation. Formerly cattle were stalled in the lower rooms ... This custom is said to have been prohibited by a former Commissioner" (S2 p. 65), and the script doesn't tell this. The study credits the cooking, not the cattle, for the warmth, so L88's "Goth ki garmi ... yahi unka heater tha" goes past it. |
| L76 to L78 | In 1850 an English doctor was sent to Garhwal to investigate a disease; people lived packed together in low, closed houses against the cold; in his view this crowding spread the disease, which locals called mahamari | F56 | S12 pp. 409 to 417. The deputation followed a letter of 22 Dec 1849, and his journal is dated May 1850. He writes of "the necessity of their crowding together for mutual warmth and shelter against the inclemency of the weather", and "Mahamurree, by the name given to it from their own fears" | Matches. It is told as his (miasma) view, which is correct. |
| L86 | The same doctor wrote that this coarse-grain diet wasn't enough for such a cold, damp place | F59 | S12 p. 417: "a poor diet, and not nourishing enough for a cold and moist climate" | Matches. |
| L79 to L81 | The Bhotias were the great weavers; a Bhotia's spindle is always turning; he sets up the loom when the day's march ends | F15, F16 | S1 pp. 63 to 64 | Matches. Unused: the march ends "usually about 9 a.m." |
| L82 | "Gaon mein" the work was mostly women's; 5 of every 6 blanket weavers were women | F17 | S1 p. 64: "Weaving is also the constant occupation of the women and children left behind in the sub-alpine camps". S1 p. 104: 2,412 of 2,870, "often the wives of Bhotia carriers" | The numbers match. The place is wrong: these women were in the camps, not "gaon". The card's "1911" should be the 1901 census. |
| L83 | In Danpur and Johar people wore blankets pinned with brass pins on both shoulders | F18 | S1 p. 113 | Matches. |
| L84 | Fodder was stored in advance; straw bundles went up into nearby trees | F9 | S2 p. 33 | The straw matches. "Chaara pehle se jama hota" needs F8 (S2 p. 26), which isn't tagged. |
| L85 | Mandua every day, with bhat or gahat dal | F10, F11 | S1 p. 58; S2 p. 41 | Matches. |
| L87 | Chir-wood torches gave light on long nights | F21 | S1 p. 25: "Torches are cut out of the living wood" | "For light on long nights" is the writer's gloss. Mild, and common knowledge. |
| L88 | "Jama anaaj" is one of the four things that kept people warm | F9 | none | No row supports stored grain; F9 is straw. |
| L90 | Wheat is sown in October and cut in April | F51 | S1 p. 47 | Matches (the standard upland rotation). |
| L92 to L99 | 1907: the monsoon came late and left early; the autumn crop failed; the wheat didn't sprout; the sky stayed cloudy without rain and people lost heart; rain or snow in January's second week; seed asleep for two months sprouted; hope returned; February and March stayed dry and the tender crop withered | F47 to F49 | S1 pp. 60 to 61 | A close match. The January rain is 1908, which is never said (the date card shows only "1907"). The crop that withered is "the crops sown in January", which "nayi naazuk fasal" renders fairly. |
| L14 (promise) | That winter, no snow turned out worse than snow | F47, F49 | S1 p. 61: "rain held off"; in January, "rain or snow" | Stretch: the record is about rain. Say "baarish aur barf ka na aana". |
| L100 to L103 | The government sent grain, but only to the foot of the hills (Ramnagar, Haldwani, Tanakpur), reasoning that only the truly hungry would make the tiring hot-weather walk down | F50 | S1 pp. 61 to 62 | The reasoning and the places match. Left out: the grain was given on credit through subsidised traders, "the cash value being recoverable in four instalments extending over a period of two years", and the gazetteer calls the scheme a success ("The system worked excellently"). "Sarkar ne anaaj bheja" (L100) reads as free relief. |
| L104 to L108 | Garhwal proverb (peach blossom means hunger); chuwa leaves in the north; dried pumpkin flour | F13, F14, F12 | S2 p. 41 | Matches. The proverb names March and July of every year (normal hunger before the harvest), not famine years. The pumpkin flour follows the scarcity sentence ("Pumpkins are also ..."), so L108's reading is fair. |
| L115 | 734 villages emptied completely between 2011 and 2018 | F38 | S10 (news) | Not re-checked: there is no local copy. |
| L123, L124 | Neem Karoli Baba: seen as a form of Hanuman; reportedly said "there is no baba here" | F57 | The Neem Karoli Baba ledger, rows F9 (established) and F83 (account) | The rows exist and match. "Laakhon log" is in neither row. |

**Lines that say more than their source or misread its context:** L10, L14, L21, L29 to L31, L40 with L46 and L47, L82 (and its card),
L88 and L100 to L103.

**Fact-bearing lines with a weak or missing id:** L36 (F1 is Garhwal's snow line, used for Kumaon), L55, L84, L88 ("jama anaaj") and
L123 ("laakhon").

---

## 6. Visual plan

**How long each picture stays on screen.** A hold is a run of consecutive lines showing the same frame or card, timed from the scratch
narration.

| Measure | v3 | Target |
|---|---|---|
| Holds | 116 (93 stills, 23 cards) | about 172 for a 4.0 s average, about 197 for 3.5 s |
| Average hold | 5.9 s (stills 5.8 s, cards 6.6 s) | Short: 3 to 4 s |
| Median hold | 5.6 s | |
| Longest hold | 15.1 s (L65 to L67, the midroll title card) | never more than 15 s on one image |
| Holds of 8 s or more | 23 (217 s, 31% of the runtime) | |
| Holds of 10 s or more | L48 to L49 q35 (10.4 s); L57 to L58 q82 (11.7 s); L65 to L67 card (15.1 s); L71 to L72 q47 (11.8 s); L123 to L124 card (12.8 s) | |
| Single lines of 8 s or more | L10 (card), L18 (9.6), L29, L31, L47 (9.9), L53, L76, L78, L79, L80, L82, L83, L88, L93, L100 to L101 (9.6), L102, L115, L120 to L121 | |

Average hold by chapter: chapter 1 5.3 s, chapter 2 6.2 s, chapter 3 6.2 s.

**Repeated frames.** Every frame that appears more than once returns as a deliberate callback, which is good:
- q01 (L2 and L35)
- q05 (L6 and L37)
- q10 (L14 and L89)
- q18 (L26 and L110)
- q37 (L53 and L111)
- q41 (L59 and L109)
- q44 (L64 and L120 to L121)
- q49 (L74 and L112)
- q53 (L78 and L86)
- q78 (L114 and L116)

**Look lines (the same person looks the same).** Each recurring person's look line is pasted word for word into every prompt that
shows them:

| Person | Frames |
|---|---|
| The Riuni old man | q04, q05, q81 |
| The Bhotia trader | q13, q15, q17, q54, q56 |
| The 1850 doctor (from behind) | q51, q53 |
| The family | q28, q31, q33 |
| The house | q45, q49 |

Sherring (q20), Oakley (q83) and the doctor are real people and are all shown from behind, which is correct. Prompt bugs:
- q31 pastes the whole family into a one-man shot of sowing. Write "the father of the family (a man in his thirties in a white cap and
  a brown woollen coat) scattering wheat seed ...".
- q49 pastes the house's exterior into an interior shot. Describe the interior only.
- q09 (L13) is the V1/V4 cutaway shot and spoils chapter 3. Replace it with an exterior at dusk: no animals, the ground-floor door shut
  and dark.

**Prompt hygiene.**
- There is one style prefix, identical in all 83 prompts.
- No prompt contains Devanagari, labels, or words like "archival", "photo", "vintage", "sepia", "caption" or "reportedly".
- Periods are given as settings ("around 1901"), never as photography.

**Cards.**
- L82's subtitle "Almora, 1911" is a wrong year that reads like a source tag; make it "Almora zila".
- L18 is a `source` card for "Almora: A Gazetteer, 1911". The catalogue allows it, but it is the one citation left on screen in the
  opening minutes. Replace it with a picture of the two streams of people.
- The midroll card holds for 15.1 s (L65 to L67).

**Not checked:** `art/frames/` is empty, so there is no contact sheet to check faces against the look lines. Only the prompts were checked.

---

## 7. Scorecards

### 7.1 script-base 10-point review: 7.0 / 10

| # | Item | Score | Evidence |
|---|---|---|---|
| 1 | The title is delivered | 0.5 | L1 to L62 answer "kahan" (the camps, L26 to L28; the Bhabar, L38 to L56), and L109 to L112 repeat the answer. But L63 to L88 answer the old title's question, and the climax (L89 to L108, 8:20 to 10:03) is a drought story that answers neither "kahan" nor the cold. |
| 2 | The hook proves the click within 30 s | 1 | L2 to L6 ("Bas log nahi hain"; one or two old men guarding) lead to the title's question at 0:23 (L7), backed by L9 to L11. |
| 3 | The introduction answers the title's questions; context, stakes, payoff | 1 | L8 to L11 give the context and the stakes (36,000 fewer; 2 in 100 left). L12 to L15 give the payoff (the road, the house, the failed winter, the records). L13 over-delivers: it gives away chapter 3. |
| 4 | Simple, spoken language | 0.5 | Most lines are 6 to 14 plain words. But "awaajahi" is an abstract word for migration (L18, L19, L38); "dakshin ki taraf" (L23); translationese in L30, L80 and L102; 20-word lines with a colon (L82, L88); "E S Oakley" and two "Almora"s in L47; about ten place names a plains viewer won't know. |
| 5 | One essence | 0.5 | The essence is where the villages went. 1907 and the hunger montage (L89 to L108) serve a different essence (the winter rain), and the stayers' list (L75 to L87) serves the old title. |
| 6 | The body escalates, joined by open loops | 0.5 | Stakes rise in the second half (comfort, then hunger, then permanent emptiness), and the hinges are good (L57, L60, L89). But chapters 1 and 2 are level explainers after the hook, and the key loop (L64 to L68) was answered by L13. |
| 7 | Every point answers why, what and how, with evidence and pictures | 1 | Every point stands on a named record with its picture written in (L18, L29, L47, L71, L76, L92 to L101). |
| 8 | It is a story | 0.5 | The "somebody" is collective (the villages, "aap", "log"). No character wants something against an obstacle. The contrast between states (autumn against 1 March; then against now) is the film's best story device (L9 to L11, L114 to L119). |
| 9 | Ending planned, midroll ask, closing | 1 | The ending lands warm (L117 to L119). The midroll comes at 50 to 52%, after an open loop (L63 to L67). Then the comment question (L120), like and subscribe (L122), the next video (L123 to L124), the sign-off (L125) and a 20 s end screen. |
| 10 | It is edited | 0.5 | The flow breaks in several places: "aap" at L45 against L70; L13 spoils L68; L78 undercuts L75 and L88; "Gaon mein" against the camps (L82); "jama anaaj" has no source (L88). Most of the scratch reads aloud cleanly. |

### 7.2 Storytelling: 7.1 (fail)

| Dimension | Score | Evidence |
|---|---|---|
| Opening strength | 8 | A date stamp, then a complete Riuni scene by 0:20, the title's question at 0:23, and a three-part promise by 1:05 (L12 to L14). Minus: L13 spoils chapter 3, and L1's census sentence is a dry first image. |
| Curiosity | 7 | Real questions open each part: L7; L35 to L37 (Riuni had little snow, so why did it empty?); L60 to L63 (most stayed, so how did they live?); L89 ("Bas ek shart thi"). But chapter 3's question is the trend's own, and most viewers already know its answer. |
| Story density | 6 | Something new comes every 5 to 15 s, but there are only two full anecdotes (the census mystery and 1907) against the band's 4 to 5. L51 to L56 and L75 to L88 are lists of facts between stories. |
| Anecdote quality | 7 | 1907 (L90 to L103) has all ten steps, with reveals at the ends of sentences (L97, L99). The walk down (L40 to L50) has no turning point or reveal. The Rambang (L29 to L34) is a five-step vignette. |
| Pacing | 7 | The textures vary in chapter 1 and in 1907. One slow patch: the stayers' list after the midroll (L75 to L88, 6:39 to 8:20). |
| Suspense | 7 | Real suspense: where Riuni's people went (L7 to L38, held for 2:53), the 2-in-100 valley (L11 to L25), the one condition (L89 to L92). Fake suspense: the goth, withheld across the midroll after L13 gave it away. |
| Re-hooks | 8 | No gap over 60 s (checker). The hinges are strong: L35, L57, L60, L89. |
| Emotional connection | 6 | The Riuni old men are the only recurring people, with three lines at the two ends (L5, L6, L119). The "aap" family vanishes after L50, and the people of 1907 are just "log". Sourced human moments go unused (S6 p. 30: a son carrying his infirm old father down the road). |
| Spoken-Hindi quality | 7 | Mostly short and natural. Stiff lines: L18, L19, L30, L38, L47, L80, L82, L102. About ten unfamiliar place names. |
| Chapter progression | 7 | Chapters 1 and 2 hand over cleanly (L35 to L38, L60 to L63), and the seeds are paid off (Riuni from L2 at L117; "barf ka na girna" from L14 at L92 to L99). But chapter 3 is 52% of the film and holds two questions. |
| Final payoff | 8 | An honest answer (L109 to L112), and a callback that changes the opening's meaning (L116 to L119: then the emptiness ended in March, now it doesn't). Minus: L113 copies V1's closing thesis shape. |

### 7.3 Research: 7.4 (fail)

| Dimension | Score | Evidence |
|---|---|---|
| Claim traceability | 8 | Every fact line has ids, and every id resolves. Weak tags: L36 (F1 is Garhwal's snow line, used for Kumaon), L55 (the crop is F43 or F25, not F27), L84 (stored fodder needs F8), L88 ("jama anaaj" has no row), L123 ("laakhon" is in no row). |
| Source accuracy | 6 | Most of the 33 checked lines match their excerpts almost word for word. These say more than their source or misread it: L82 (the women weavers were in the camps, not the villages); L100 to L103 (the grain was a loan, and the gazetteer calls the scheme a success); L40 with L46 and L47 (Oakley's road); L29 and L31 (Johar had given up the Rambang); L14 (rain, not snow); L21 (borax wasn't sold in villages); L10 ("spring population", not midwinter); L88 (warmth from the goth). |
| Chronology | 7 | The time jumps are stamped (1901, 1906, 1905, 1850, 1907, 2011 to 2018). But 2022 evidence describes 1901 (L71 to L74, then L88 in the past tense); January 1908 is never named; the L82 card dates 1901 data "1911"; "sau saal" stands for 125 years (L117). |
| Quote provenance | 9 | There are no quotation marks. L98's "Sarkari kitaab ke shabdon mein" renders "hope everywhere revived" without saying it is a translation. L124 is reported speech from an `account` row, attributed to devotees. |
| Reported vs established | 8 | Attribution is natural and comes about once a minute (L15, L18, L29, L47, L71, L77, L86, L98, L124). But L88 states as a fact about 1901 ("yahi unka heater tha") something that rests on a 2022 study and a 1911 "usually". |
| Unsupported specificity | 8 | No invented names or numbers in the narration. Small slips: "laakhon log" (L123); "Gaon mein" (L82); Riuni's people return "March mein" (L117), where S1 p. ~216 says March or April. |
| Missing evidence | 6 | The ledger's gap list is out of date (problem 11 in section 4). A relevant conflict is hidden: L71 cites Garhwal (2022) for cattle in the goth, while the 1910 Garhwal gazetteer says that cowsheds in most villages were separate and that the custom was said to have been banned (S2 p. 65). The main destination (the Naini Tal Tarai, S1 p. 83) is never named. No gap is named in the narration. |

### 7.4 Hard fails

None. Three borderline items to fix before the render:
1. L82's card subtitle "Almora, 1911": a year that reads like a source tag, and it is the wrong date.
2. The midroll card held for 15.1 s (L65 to L67). The 15 s rule is written for images.
3. The L18 `source` card. The catalogue allows it, but it is a citation on screen.

---

## 8. Ranked fixes, most damaging first

**Word budget.** Together these fixes add about 80 words. Cut L16 and L17 (general snow context), L56 (the markets) or L87 (the
torches) to stay near 1,650 words, which is about 11:40 plus the end screen.

### Fix 1. Rebuild chapter 3's answer so it is neither the competitors' payoff nor already spoiled (L13, L64 to L74, L88, L113; pictures q09 and q49)

**Why.** This is the retention hinge: it sits right after the midroll. As written, the viewer gets the reveal V1 and V4 made famous,
which L13 already gave away. The sources hold a better story with real conflict: officials tried to take the cattle out of the house,
and the goth survived anyway.

**Replace and insert these lines:**

| Line | Replacement or insert | Devanagari | Ids |
|---|---|---|---|
| L13 | "Woh ghar hai, jiske ek purane rivaaj ko angrez afsar band karwana chahte the." | "वो घर है, जिसके एक पुराने रिवाज को अंग्रेज़ अफ़सर बंद करवाना चाहते थे।" | F7 |
| L70 | "Parivaar upar sota, aur neeche goth mein gaayein aur bail rehte." | "परिवार ऊपर सोता, और नीचे गोठ में गायें और बैल रहते।" | F4, F5 |
| insert after L70 | "Garhwal mein, kehte hain, ek angrez Commissioner ne is rivaaj par rok laga di thi." | "गढ़वाल में, कहते हैं, एक अंग्रेज़ कमिश्नर ने इस रिवाज पर रोक लगा दी थी।" | F7 |
| insert | "1910 tak wahan zyadatar gaon mein gaushala ghar se alag ban chuki thi." | "1910 तक वहाँ ज़्यादातर गाँवों में गौशाला घर से अलग बन चुकी थी।" | new row: S2 p. 65, "The cowsheds are in most villages also removed from the main habitation." |
| L71 | "Par 2022 mein Garhwal ke purane gharon par ek study hui." | "पर 2022 में गढ़वाल के पुराने घरों पर एक स्टडी हुई।" | F55 |
| L72 | "Garmiyon mein jaanwar baahar rehte hain, par sardi aate hi goth ke andar aa jaate hain." | "गर्मियों में जानवर बाहर रहते हैं, पर सर्दी आते ही गोठ के अंदर आ जाते हैं।" | F55 |
| L73, L74 | keep | | |
| insert after L74 | "Rok lagi, phir bhi aaj tak, sardi mein yeh rivaaj kai gharon mein zinda hai." | "रोक लगी, फिर भी आज तक, सर्दी में ये रिवाज कई घरों में ज़िंदा है।" | F7, F55 |
| L88 | "Aise, bina razai aur heater ke bhi, pahad ki lambi sardi kat jaati thi." | "ऐसे, बिना रज़ाई और हीटर के भी, पहाड़ की लंबी सर्दी कट जाती थी।" | |

**Other changes:**
- **L88's card:** use "Neeche chulha", "Upar parivaar" and "Bhotiyon ki oon". Drop "Goth ki garmi" and "Jama anaaj".
- **L113:** cut it and let L112 close L0. The callback (L114 to L119) is the stronger last word. If a closing line is kept, it must not
  take V1's "not one thing but X" shape.
- **q09:** replace it with an exterior at dusk: the upper verandah faintly lit, the low ground-floor door shut and dark, frost on the
  courtyard. No animals and no cutaway.
- **q49:** describe the interior only: "the upper room of a Kumaon stone house on a winter night, a hill family resting close together
  under dark woollen blankets on a wooden plank floor, a thin line of warm light between the planks from the room below".

This also answers the doubt viewers raised under V4 (the damp and smell of animals below) honestly: the officials thought the same.

### Fix 2. Make 1907 the climax of the title's own logic, and say the grain was a loan (L99 to L108)

**Why.** The ledger already has the bridge between the drought and the migration. In 1889, when the winter rains failed, families with
no Bhabar land had money but no food (F37). Going down to the Bhabar was protection against hunger as well as cold. That makes the
drought story answer the title instead of drifting away from it.

**Steps:**
1. Move L104 and L105 (the peach-blossom proverb) to right after L99.
2. Replace L100, L102 and L103 as shown below.
3. Replace L106 to L108 (chuwa and pumpkin: Garhwal foods eaten every lean year) with the three F37 lines below, placed after L103.
4. Add the credit terms to F50's excerpt: "In all Rs. 2,30,000 worth of grain was thus advanced, the cash value being recoverable in
   four instalments extending over a period of two years."

| Line | Replacement or insert | Devanagari | Ids |
|---|---|---|---|
| L100 | "Sarkar ne anaaj udhaar par dene ka intezaam kiya, par upar gaon tak nahi." | "सरकार ने अनाज उधार पर देने का इंतज़ाम किया, पर ऊपर गाँवों तक नहीं।" | F50 |
| L102 | "Afsaron ka maanna tha ki jo sach mein bhookha hoga, wahi garmi mein itna neeche utrega." | "अफ़सरों का मानना था कि जो सच में भूखा होगा, वही गर्मी में इतना नीचे उतरेगा।" | F50 |
| L103 | "Yaani udhaar ka anaaj bhi tabhi milta, jab aap garmi mein pahad se utarkar apni bhookh saabit karte." | "यानी उधार का अनाज भी तभी मिलता, जब आप गर्मी में पहाड़ से उतरकर अपनी भूख साबित करते।" | F50 |
| replaces L106 to L108 | "Aisi sardi pehle bhi aayi thi, 1889 mein." | "ऐसी सर्दी पहले भी आई थी, 1889 में।" | F37 |
| | "Tab jin parivaaron ke paas Bhabar mein khet nahi the, unke paas paisa toh tha, par khaana nahi." | "तब जिन परिवारों के पास भाबर में खेत नहीं थे, उनके पास पैसा तो था, पर खाना नहीं।" | F37 |
| | "Yaani sardi mein neeche utarna sirf thand se bachna nahi tha, bhookh se bachna bhi tha." (beat `payoff`) | "यानी सर्दी में नीचे उतरना सिर्फ़ ठंड से बचना नहीं था, भूख से बचना भी था।" | F37, F43 |

**Limit:** don't claim that 1907's Bhabar harvest was good; no source says so. S6 p. 23 (the Bhabar watered by canals from the
mountain streams) can explain why Bhabar fields didn't depend on the winter rain, if a line is wanted.

### Fix 3. Give the film a "somebody": make Riuni the thread and use the people Oakley saw (L35 to L51, L117)

**Why.** The real Riuni is more surprising than the script's version. It was a prosperous village, it emptied every winter anyway,
and the record says why. Oakley's road gives the human moment the film lacks. Making "aap" a Riuni family also removes the
Kali Kumaon geography problem: Riuni is "on the Ranikhet cart road" (S1 p. 108), on the same western side of Kumaon as Oakley's road.

| Line | Replacement or insert | Devanagari | Ids |
|---|---|---|---|
| insert after L36 | "Aur Riuni koi gareeb gaon bhi nahi tha." | "और रियूनी कोई ग़रीब गाँव भी नहीं था।" | new row: S1 p. 108 (Mr. Goudge, quoted): "Huts have been replaced by masonry houses, each of which costs Rs. 300 or Rs. 400. In some of the more prosperous villages, such as Riuni on the Ranikhet cart road there are houses which must have cost as much as Rs. 5,000 or more." |
| insert | "Us zamaane mein aam pakka ghar teen-chaar sau rupaye mein banta tha." | "उस ज़माने में आम पक्का घर तीन-चार सौ रुपये में बनता था।" | the same new row |
| insert | "Riuni mein kuch ghar paanch hazaar rupaye tak ke the." | "रियूनी में कुछ घर पाँच हज़ार रुपये तक के थे।" | the same new row |
| L37 | "Toh itna khushhaal gaon, har sardi khaali kyun ho jaata?" | "तो इतना ख़ुशहाल गाँव, हर सर्दी ख़ाली क्यों हो जाता?" | |
| L38 | "Kyunki Riuni ke logon ke khet neeche Bhabar mein bhi the." | "क्योंकि रियूनी के लोगों के खेत नीचे भाबर में भी थे।" | new row: S1 p. ~216 (Barahmandal): "the people of the two Tikhuns, Riuni, Dwarsyun ... also have cultivation in the Bhabar, whither they retreat in October or November after sowing their rabi, reaping it on their return in March or April." |
| L40 | "Ab maan lijiye, aap 1901 mein Riuni mein rehte hain." | "अब मान लीजिए, आप 1901 में रियूनी में रहते हैं।" | |
| L42 | delete (L38 now says it) | | |
| L44 | "Fasal toh March-April mein lautkar hi kategi." | "फ़सल तो मार्च-अप्रैल में लौटकर ही कटेगी।" | |
| insert after L50 | "Chhote bachche saamaan ke saath jaanwaron par bandhe hote." | "छोटे बच्चे सामान के साथ जानवरों पर बँधे होते।" | new row: S6 p. 30, "Chubby infants are also seen tied up and supported on the baggage animals" |
| insert | "Aur kabhi koi jawan apne boodhe baap ko peeth par uthaaye neeche utarta." | "और कभी कोई जवान अपने बूढ़े बाप को पीठ पर उठाए नीचे उतरता।" | the same row: "occasionally one has met a sturdy highlander carrying his infirm old father on his back" |
| L51 | "Kumaon ke poorvi chhor par, Tanakpur ke ilaake mein, sardi se pehle saadhe paanch hazaar log the." | "कुमाऊँ के पूर्वी छोर पर, टनकपुर के इलाक़े में, सर्दी से पहले साढ़े पाँच हज़ार लोग थे।" | F44 |
| L117 | "Sau saal pehle, Riuni ka khaali-pan March-April tak khatam ho jaata tha." | "सौ साल पहले, रियूनी का ख़ालीपन मार्च-अप्रैल तक ख़त्म हो जाता था।" | F45, the new p. 216 row |

**Notes:**
- Show the son carrying his old father from behind or far away, with no clear face. He is the counterpoint to Riuni's old men, who
  stayed behind; that makes L119 land harder.
- S1 uses "Riuni" for both a patti and a village. The p. 83 and p. 108 mentions fit the village; p. 216 speaks of the patti's people.
  "Riuni ke log" covers both.

### Fix 4. Correct the lines that say more than the record (L10, L14, L21, L29, L82 and its card)

**L82: split into two lines.**
- "Deron mein ruki auratein bhi din bhar bunti thin." / "डेरों में रुकी औरतें भी दिन भर बुनती थीं।" Ids: F16. Add the S1 p. 64
  excerpt to its row: "Weaving is also the constant occupation of the women and children left behind in the sub-alpine camps".
- "Zile ke har chhe kambal bunkaron mein se paanch auratein thin." / "ज़िले के हर छह कंबल बुनकरों में से पाँच औरतें थीं।" Ids: F17
  (S1 p. 104: "often the wives of Bhotia carriers").
- Change the card subtitle to "Almora zila"; these are 1901 census figures.
- This also joins chapter 1's camps to chapter 3's blankets.

**Other replacements:**

| Line | Replacement | Devanagari |
|---|---|---|
| L10 | "1 March 1901 ko, sardi ke aakhir mein, dobara gina gaya, toh chhattees hazaar se zyada log kam the." | "1 मार्च 1901 को, सर्दी के आख़िर में, दोबारा गिना गया, तो छत्तीस हज़ार से ज़्यादा लोग कम थे।" |
| L14 | "Aur woh sardi hai, jab baarish aur barf ka na aana, thand se bhi bura nikla." | "और वो सर्दी है, जब बारिश और बर्फ़ का न आना, ठंड से भी बुरा निकला।" |
| L21 | "Wahan se oon, namak aur suhaga laate, aur raaste ke gaon aur neeche ki mandiyon mein bechte." (S1 p. 68) | "वहाँ से ऊन, नमक और सुहागा लाते, और रास्ते के गाँवों और नीचे की मंडियों में बेचते।" |
| L29 | "Ek angrez afsar, Charles Sherring, ne 1906 mein Darma aur Byans ke deron ke baare mein ek pyaari baat likhi." | "एक अंग्रेज़ अफ़सर, चार्ल्स शेरिंग, ने 1906 में दारमा और ब्यांस के डेरों के बारे में एक प्यारी बात लिखी।" |

**Tags:**
- L84: add F8.
- L55: add F43 and F25.
- L36: swap F1 for an Almora source, or drop "jahan barf kam padti thi".
- L123: drop "laakhon" (see Fix 8).

### Fix 5. Tighten chapter 3's list and close its loose beats (L57 and L58, L75 to L88)

- **Cut L78.** The 1850 miasma view turns togetherness into a disease carrier, and nothing follows from it. Keep L76, L77 and L86.
- **L57 and L58: give the cost a consequence from the same page (S1 p. 36), or cut both.** Suggested line after L58: "Isliye log beemar
  jaanwaron ko aksar baaki jaanwaron se alag kar dete." / "इसलिए लोग बीमार जानवरों को अक्सर बाक़ी जानवरों से अलग कर देते।"
- **L58: drop "man-rog"**, because voiced as "मनरोग" it sounds like "मन रोग". Replace with: "Pahad ke jaanwaron ki ek jaanleva bimari,
  lagbhag hamesha Bhabar se laute jaanwaron ke saath aati thi." / "पहाड़ के जानवरों की एक जानलेवा बीमारी, लगभग हमेशा भाबर से लौटे
  जानवरों के साथ आती थी।"
- **L81: use the source's best detail.** "Subah kareeb nau baje tak din ka safar khatam ho jaata, aur phir woh baaki din karghe par
  bunta." / "सुबह क़रीब नौ बजे तक दिन का सफ़र ख़त्म हो जाता, और फिर वो बाक़ी दिन करघे पर बुनता।" (F16: "usually about 9 a.m.")
- **L87 (the torches)** can go if time is needed.

### Fix 6. Cut the long picture holds (roast item 13)

Realistic target: about 40 more frames, which brings the average to about 4.5 s.

| Hold | Now | Change |
|---|---|---|
| L65 to L67, one title card | 15.1 s | Show L65 on the goth-doorway still (q44, already made) and keep the card for L66 and L67, or cut L65. |
| L71 to L72, q47 | 11.8 s | After Fix 1, give each new line its own frame: a Commissioner's camp seen from behind; a separate cowshed next to a house (Garhwal, 1910); cows led into the goth at dusk (today). |
| L57 to L58, q82 | 11.7 s | L57 gets a new frame: cattle climbing back up a spring path from the Bhabar. L58 keeps the sick cow. |
| L48 to L49, q35 | 10.4 s | L49 gets a close insert: a loaded pony with a small child tied on top. Fix 3's two new lines get their own frames. |
| L123 to L124, card | 12.8 s | Show L124 on the Neem Karoli Baba video's own still. |
| Single lines of 8 s or more | | L18, L29, L31, L47, L53, L76, L78, L79, L80, L82, L83, L88, L93, L100 to L101, L102, L115. Shorten them (Fixes 4 and 7 shorten L30, L47, L80, L82 and L102) or give each a second still with a camera move. |

### Fix 7. Spoken Hindi: the stiff lines

| Line | Replacement | Devanagari |
|---|---|---|
| L18 | "1911 ki ek sarkari kitaab batati hai, ki har sardi pahad se logon ki do badi lehrein neeche utarti thin." Replace the source card with a picture. | "1911 की एक सरकारी किताब बताती है, कि हर सर्दी पहाड़ से लोगों की दो बड़ी लहरें नीचे उतरती थीं।" |
| L19 | "Pehli lehar Tibet ki seema ke paas se aati thi, Bhotiyon ki." | "पहली लहर तिब्बत की सीमा के पास से आती थी, भोटियों की।" |
| old L38 wording, if kept after Fix 3 | "Woh doosri lehar ka hissa the, jo neeche ke Kumaon se Bhabar utarti thi." | "वो दूसरी लहर का हिस्सा थे, जो नीचे के कुमाऊँ से भाबर उतरती थी।" |
| L23 | "dakshin ki taraf" becomes "neeche ki taraf" | "दक्षिण की तरफ़" becomes "नीचे की तरफ़" |
| L30 | "Dere mein pahunchte hi, pehle kaamon mein ek tha, Rambang ki jagah chunna." | "डेरे में पहुँचते ही, पहले कामों में एक था, रमबंग की जगह चुनना।" |
| L47 | "Almora mein rehne waale ek angrez padri, Oakley, ne 1905 mein is raaste ka haal likha." This drops "E S" and the second "Almora". | "अल्मोड़ा में रहने वाले एक अंग्रेज़ पादरी, ओकली, ने 1905 में इस रास्ते का हाल लिखा।" |
| L80 | "Bhotia jaanwar haankta ho ya bhedein charata, uske haath mein takli hamesha ghoomti rehti." | "भोटिया जानवर हाँकता हो या भेड़ें चराता, उसके हाथ में तकली हमेशा घूमती रहती।" |
| L102 | see Fix 2 | |

### Fix 8. The closing: remove V1's wording and open the question to the trend's audience (L120, L121, L123)

The trend's audience is mostly plains viewers (see the V1, V2 and V3 comments), and few of them had a goth or Bhabar land. The
question should stay on the title.

| Line | Replacement | Devanagari |
|---|---|---|
| L120 | "Kya aapke gaon mein bhi koi aisa mausam aata tha, jab aadha gaon kahin aur chala jaata tha?" | "क्या आपके गाँव में भी कोई ऐसा मौसम आता था, जब आधा गाँव कहीं और चला जाता था?" |
| L121 | "Neeche comment mein apni kahani likhiye." | "नीचे कमेंट में अपनी कहानी लिखिए।" |
| L123 | "Kumaon ki ek aur kahani: woh sant, jinhe unke bhakt Hanuman ka roop maante hain." | "कुमाऊँ की एक और कहानी: वो संत, जिन्हें उनके भक्त हनुमान का रूप मानते हैं।" |

### Fix 9. Bring the plan and ledger up to date

- **The plan:** write the v3 framework sheet, the loop table, the withheld table and the chapter cards.
- **The ledger:**
  - Rewrite "Not in this video", the Gaps section and the Contradictions row on the cattle ban.
  - Add the new rows listed in section 9.
  - Add the credit terms to F50's excerpt and the camps sentence to F16's.

---

## 9. Sourced material in this folder that the script doesn't use

All of it is in the period texts already saved in `research/sources/`.

- **S1 p. 108:** Riuni as "one of the more prosperous villages ... on the Ranikhet cart road", with houses costing up to Rs. 5,000 when an
  ordinary masonry house cost Rs. 300 to 400.
- **S1 p. ~216 (Barahmandal):** Riuni's people farmed in the Bhabar too. They went down "in October or November after sowing their rabi"
  and returned "in March or April". The Dwarsyun and Riuni people "also own carts" carrying goods between Almora, Ranikhet and the
  plains.
- **S1 p. 36:** a family walking down a cart road to its Bhabar fields, "driving the plough cattle in front, empty or but lightly laden,
  while the men, women and even the little children bear their household property on their heads". Also, the people "usually take
  effective measures for the segregation of infected animals".
- **S1 p. 59 (F37, already in the ledger):** in 1889 the winter rains failed, and families "who had no Bhabar cultivation found themselves
  without food, though by no means without money".
- **S1 p. 61:** in 1907 the hardest-hit people of Pali "could get more remunerative work in the forests", which ties the scarcity back to
  the forest migration in L55.
- **S1 p. 61:** the Ramnagar depot served "Pali ... and the west of Barahmandal, the most seriously affected tract in the whole of the
  district". Riuni is in Barahmandal; see section 10.
- **S1 pp. 61 to 62:** the grain was advanced on credit, "recoverable in four instalments extending over a period of two years", and "The
  system worked excellently".
- **S1 pp. 64 and 104:** the women weavers were left behind in the sub-alpine camps, "often the wives of Bhotia carriers". The Bhotia's
  march ends "usually about 9 a.m."
- **S1 p. 113:** "the mud-huts of the plains are almost unknown". This is a ready-made contrast for a plains audience.
- **S2 p. 65:** in Garhwal, cowsheds "in most villages" were separate from the house; stalling cattle in the lower rooms "is said to have
  been prohibited by a former Commissioner, who also introduced a few rules of elementary sanitation".
- **S6 p. 23:** the Bhabar was watered by canals from the mountain streams, made first by the people and later by the government.
- **S6 p. 30:**
  - infants tied on the baggage animals;
  - "a sturdy highlander carrying his infirm old father on his back";
  - the Bhotia droves on the same road, "the noise of numerous little bells tied to the necks of the animals, the tinkling of which
    sounds pleasantly along the forest roads", and "the peculiar whistling of the drovers". This is a sourced sound motif for the edit.
- **S7 p. 107:**
  - the sheet-waving was also used "in bidding farewell to friends and lovers";
  - the elders' songs, the Bajyu, portray "the formidable vicissitudes of climate and the terrible hardships of mountaineering". This
    would make L34 richer.

---

## 10. What I could not check

- **F38 (734 villages, PTI 2018):** there is no local copy, and I didn't re-read the news report.
- **Riuni:** whether the Riuni of S1 p. 83 is the same place as the prosperous village on p. 108 and the patti on p. ~216. The gazetteer
  uses the name for both a patti and a village.
- **1907 and Riuni:** whether Riuni lay in "the west of Barahmandal", the tract S1 calls the most seriously affected in 1907 to 1908. If it
  did, that would make a strong callback. It is unconfirmed, so don't narrate it.
- **The scratch audio:** I used its timings but didn't listen to it. The risks with "E S Oakley", "Rambang" and "man-rog" are predicted,
  not heard.
- **Faces:** no pictures exist yet (`art/frames/` is empty), so I couldn't do the contact-sheet face check. Only the look lines in the
  prompts were checked.
- **Rambang:** the community's own spelling and pronunciation (often written Rang-bang or Rangbang today) was not checked against a Rung
  source.
- **The Neem Karoli Baba rows:** F9 and F83 were checked in that video's ledger, not in the books behind them.
- **V2 and V3:** I read only their top comments, not their full transcripts.
