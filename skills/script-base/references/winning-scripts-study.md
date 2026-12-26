# How winning scripts hold together: a study of 56 hits (26 Dec 2026)

**Why this study exists.** The owner, on 26 Dec 2026, about the insaan-kaise-bana v6 script:
> "the script is moving a lot and is not even clear that what the video is about and what are we understanding it is just
> stating the facts line by line jumping to here and there and feels very disconnected"

The owner asked for at least 50 winning videos on any topics, to find the formula for every script, not only this one.

**What was studied:**
- 56 documentary and explainer hits, 2.6M to 114M views each.
  - 52 were fetched for this study: 43 English and 9 Hindi.
  - The other 4 are the human-evolution hits studied on 25 Dec.
- For each one:
  - the timed transcript;
  - the chapters;
  - YouTube's "most replayed" heatmap;
  - the hook, the ending and the replay peaks, gathered into a digest.
- Thirteen were read in full, beat by beat.
- The raw material is gitignored, in `channels/jadtak/research/reference-transcripts/_raw/winning/`:
  - `digest.md` (per video: hook, chapters, replay peaks with what was said, ending);
  - `text/` (timed transcripts);
  - `metrics.json`.
- Other people's words stay out of git. The quotes below are short, for analysis only.

## The videos

| Channel | Video | Views | Min | Type |
|---|---|---|---|---|
| Veritasium | Why Are 96,000,000 Black Balls on This Reservoir? | 113.6M | 12 | science |
| OverSimplified | WW2 (Part 1) | 106.4M | 14 | history |
| Kurzgesagt | The Coronavirus Explained & What You Should Do | 89.7M | 9 | science |
| Veritasium | These are the asteroids to worry about | 81.1M | 20 | science |
| OverSimplified | The Cold War (Part 1) | 76.1M | 16 | history |
| Veritasium | Why It Was Almost Impossible to Make the Blue LED | 58.1M | 34 | science story |
| LEMMiNO | Cicada 3301: An Internet Mystery | 43.8M | 18 | mystery |
| Vsauce | Is Earth Actually Flat? | 38.8M | 11 | science |
| Dhruv Rathee | The Apollo 11 Moon Landing Mystery (Hindi) | 38.1M | 25 | mystery |
| CGP Grey | The Better Way to Board a Plane | 37.7M | 8 | argument |
| Dhruv Rathee | Daily Life in North Korea (Hindi) | 37.0M | 36 | explainer |
| Dhruv Rathee | Mystery of Titanic (Hindi) | 36.9M | 18 | mystery |
| Kento Bento | The Incredible Japanese Prison Break | 35.0M | 25 | true story |
| RealLifeLore | How the Universe is Way Bigger Than You Think | 33.3M | 9 | science |
| Kurzgesagt | Why Black Holes Could Delete The Universe | 32.6M | 10 | science |
| Dhruv Rathee | The Greatest Survival Story in Human History (Hindi) | 31M | 39 | true story |
| LEMMiNO | The Vanishing of Flight 370 | 30.4M | 25 | mystery |
| Dhruv Rathee | How Japan Became a Superpower (Hindi) | 28M | 28 | history |
| PBS Eons | Why Megalodon (Definitely) Went Extinct | 28.1M | 11 | evolution |
| CGP Grey | The Rules for Rulers | 26.2M | 18 | argument |
| LEMMiNO | The Search For D. B. Cooper | 24.7M | 29 | mystery |
| Nitish Rajput | 26/11 Mumbai Attack Planning (Hindi) | 24M | 42 | true story |
| Vox | The rise of Xi Jinping, explained | 23.5M | 22 | explainer |
| Internet Historian | The Failure of Fyre Festival | 21.2M | 11 | true story |
| Mustard | What Happened To The Nautilus? | 21.0M | 17 | history/tech |
| Fern | The Kids Who Hacked The CIA | 20.6M | 23 | true story |
| The B1M | Why New York's Billionaires' Row Is Half Empty | 20.4M | 29 | explainer |
| PBS Eons | The Invisible Barrier Keeping Two Worlds Apart | 19.7M | 9 | evolution |
| Real Engineering | The Insane Engineering of the A-10 Warthog | 19.2M | 16 | engineering |
| Nitish Rajput | Untold Story of Major Mohit Sharma (Hindi) | 17.4M | 33 | true story |
| Sam O'Nella | Timothy Dexter: The Dumbest Rags-to-Riches Story | 17.1M | 9 | history story |
| ColdFusion | Three Men Lost in Space: Apollo 13 | 17.1M | 24 | true story |
| Vox | Something weird happens when you keep squeezing | 16.9M | 12 | science |
| Vox | What's inside this crater in Madagascar? | 15.4M | 25 | explorer |
| Economics Explained | MIT Has Predicted that Society Will Collapse in 2040 | 14.5M | 18 | explainer |
| Mustard | What Happened To The Antarctic Snow Cruiser? | 14.3M | 12 | history/tech |
| Fern | The Only Nazi Hitler Feared | 13.4M | 19 | true story |
| ColdFusion | Theranos: Silicon Valley's Greatest Disaster | 13.0M | 25 | business story |
| Wendover | China's Geography Problem | 12.7M | 11 | explainer |
| Wendover | The Economics of Airline Class | 12.2M | 12 | explainer |
| Nitish Rajput | How East India Company Captured India (Hindi) | 11M | 34 | history |
| PBS Eons | How Humans Became (Mostly) Right-Handed | 9.6M | 10 | evolution |
| Thoughty2 | Meet the Richest Man Who Ever Lived | 9.4M | 15 | history story |
| exurb1a | We're the Last Humans Left | 8.7M | 8 | evolution |
| Be Smart | Why Are We The Only Humans Left? | 8.2M | 8 | evolution |
| PBS Eons | When We Met Other Human Species | 8.1M | 14 | evolution |
| MagnatesMedia | The Disturbing History of Coca-Cola | 7.7M | 34 | business story |
| PolyMatter | Zimbabwe's Currency Crisis | 7.6M | 12 | explainer |
| Bloomberg | Why Is Everyone Leaving New Zealand? | 6.7M | 12 | explainer |
| Business Casual | How Rockefeller Built His Trillion Dollar Oil Empire | 5.7M | 9 | business story |
| Historia Civilis | The Bronze Age Collapse | 5.6M | 24 | history |
| StudyIQ | Why a 70-Year-Old American Runs and a 60-Year-Old Indian Can't Stand (Hindi) | 5.3M | 16 | explainer |
| Business Casual | Lamborghini: Never Insult a Tractor Tycoon | 4.5M | 13 | business story |
| Asianometry | Why the Soviet Computer Failed | 4.2M | 19 | history/tech |
| Barely Sociable | The Book Tied To 75,000 Disappearances | 4.2M | 28 | mystery |
| Stefan Milo | Where are all the Denisovans? | 2.6M | 35 | evolution |

## The one thing every hit does: a spine

Topic, length and style vary widely. The hits run from science to true crime, and from the zany OverSimplified to the
deadpan LEMMiNO. Yet every one is built on a **spine**: one question, born from a contradiction, asked aloud early, and
answered step by step. Each step is caused by the step before. The spine has five parts.

### 1. One question, asked aloud, that the whole video answers
- Half of the hits ask it as a spoken question in the first 90 seconds. The rest promise one specific payoff instead.
  - Shade balls (0:18): "contrary to what you may have heard, their main purpose is not to reduce evaporation. So what
    are they really for?" The viewer's own follow-up questions come next (why black? safe? cost?). The video answers
    them in that order, and its chapters are those answers.
  - Megalodon (1:35): "So, what happened to the largest shark in history?"
  - Xi Jinping (1:20): "So how did he go from being banished in his country to taking complete control of it?"
  - Crater (1:07): "I wanted to try to answer one question: why did these people move to such an incredibly isolated
    place?"
  - Wallace line (0:59): four questions, answered in order.
  - Nitish, 26/11: "Attack ke baare mein toh hamein pata hai. Lekin actual mein iski shuruaat kahan se hui thi?"
  - StudyIQ: "Aaj hum dekhenge ki in dono baaton mein se kaun si baat sach hai, aur data aakhir kya kehta hai."
  - Promises: Mustard, "as days turn to weeks, the expedition will go horribly wrong". ColdFusion, "this is the story of
    how it all came crashing down".
- The title's question, the hook's question and the ending's answer are **the same question**. No hit poses one question
  in the title, another in the hook, and answers a third at the end.

### 2. The question comes out of a contradiction
Nobody asks a question in a vacuum. The hits make the viewer feel a gap first:
- **A belief against the fact:**
  - shade balls aren't for evaporation;
  - economy class isn't how airlines make money;
  - Kansas is flatter than a pancake;
  - an "unsinkable" ship sank in under three hours.
- **Two states far apart:**
  - a boy whose life Mao ruined becomes the new Mao;
  - Japan where experts taught people to eat wood and mice, then the world's third-largest economy 23 years later;
  - the USSR launched Sputnik, yet had 10,000 computers to America's 1.3 million.
- **A paradox:**
  - New Zealand is "suspiciously perfect", "and yet everyone knows someone who's left";
  - a line that is "both real and not real" (Wallace).

### 3. One controlling idea that every fact ties back to
This is what makes a script feel connected instead of listed. Each fact arrives as a consequence of one idea:
- **Dhruv Rathee's Titanic: "unsinkable".** Planted in the first minute, it then explains:
  - why there were only 20 lifeboats;
  - why the safety drill was cancelled;
  - why the first lifeboat left with 28 people in 65 seats;
  - why the ship kept full speed through seven warnings.

  The last line plays on it: "shayad yeh unsinkable Titanic II banne se pehle hi doob gaya."
- **Megalodon: "the biggest shark ... defeated by the greatest".** Size helped it, "until it wasn't." Every section is
  about size: why it grew, why size stopped paying, and why the whale boom followed its death.
- **Xi Jinping: Mao's pattern.** Mao's 1945 resolution made his thought unchallengeable. Xi's 2021 resolution does the
  same, and the viewer recognises the pattern.
- **CGP Grey's Rules for Rulers: "No man rules alone; the keys to power".** One idea, applied to every case.
- **Bronze Age Collapse: "And then the Sea Peoples came."** The same line returns three times as a refrain, while the
  deeper causes pile up underneath it.

### 4. One clock
The story moves along a single timeline, or in a single direction through space:
- **The Titanic runs on a wall clock:** 11:39, 11:40, 12:00, 12:20, 1:00, 2:05, 2:20.
- **Megalodon stays in deep time:** 23 million years ago, then 8 million, then 2.6 million. The world of science enters
  once, for the 2016 test.
- **Vox's squeezing video goes straight down:** "Let's go on a journey straight down".
- **RealLifeLore zooms steadily out.**
- **Kurzgesagt follows the virus through the body.**
- **Flashbacks are announced, never sprung:**
  - Xi: "Xi Jinping's connection to Mao formed long before Xi was even born";
  - Fern: the CIA call, then "a 15-year-old kid in his room".

### 5. The ending answers the question in a sentence, then hands it to the viewer
- **Megalodon** recaps the whole answer in one sentence, then turns it forward: the great white could become the next
  Megalodon.
- **Rules for Rulers:** "You cannot escape structures of power."
- **Bloomberg on New Zealand:** "a reason to stay, or at least a reason to come back".
- **Nitish Rajput on Major Mohit Sharma:** "Sawaal yeh hai ki hum unko hero banate kyun nahi hain?"
- **Dhruv Rathee's North Korea:** two lessons for "aap".
- **Dhruv Rathee's Japan:** "If you want one lesson from this video, be stubborn like the Japanese people."
- **Nitish Rajput's East India Company** ends on its opening line: a bookend.

## How the body climbs: the ladder

The body is a ladder of sub-questions. Each one is asked aloud, answered, and its answer raises the next. This is what
"connected" means in practice.

- **Spoken question transitions** link the rungs:
  - Megalodon: "So how and why did it get so huge?", then "So, if that wasn't the problem, then what was?"
  - Xi: "So what was Xi doing all this time?", then "But why?"
  - Bronze Age: "Every attempt to resist them failed. Why? In order to understand this, we need to talk about Bronze Age
    warfare."
- **Causal chains, not lists.** Megalodon's size chain is a run of "as X grew, so did Y": mountains, then sediment, then
  algae, then fat marine mammals, then bigger sharks. The prey chain is "fewer X meant fewer Y": diatoms, then krill,
  then whales.
  - OverSimplified is the most name-dense video studied: 109–128 named things per 10 minutes, three times our density.
    Yet it never feels like a list, because every name arrives through "but" or "so" (but 10.8, so 8.1 per 1,000 words).
    The number of facts is not the problem. Facts with no cause between them are.
- **Teach the mechanism just in time, with an everyday picture.** When the answer needs a concept, the narrator stops,
  says so, teaches it simply, and returns:
  - Vox: "This is a good stopping point in the story to talk about how power in the Chinese Communist Party works."
  - Dhruv: the crow's nest is "lookout point keh sakte ho". Bow, stern and keel are shown on a photo.
  - Veritasium's LED: energy levels are seats in a hockey stadium, and the conduction band is the balcony.
  - Kurzgesagt: the event horizon is a river before a waterfall.
  - Vox: a million atmospheres is an oil tanker balanced on a phone.
  - RealLifeLore: the Moon is 160 days away by car at 100 km/h.

  **These moments are where the replays are.** Veritasium's 9:27, "you can see why the first visible LEDs were red and
  then green, and why blue was so hard", is its top peak (1.00).
- **Answer the viewer's doubt out loud.** Dhruv: "Aap shayad sochoge, ek barf ka tukda metal ko kaise kaat sakta hai?
  Fridge ki barf se metal nahi kategi. Lekin ek ped se takra kar metal ki gaadi bhi chaknachoor ho jaati hai."
- **Mysteries: test a hypothesis, reject it, find a better one.**
  - Megalodon: "it couldn't follow its prey into cold water". A named scientist tests it in 2016 and rejects it.
    Competition and the prey crash take its place.
  - Bronze Age: the Sea Peoples, then an oddity ("Egypt won, but never recovered. There has to be more to the story"),
    then trade, earthquakes and drought, then the systems-collapse synthesis. It ends with an honest "we may never
    know".
- **Plant early and pay off later.** This is the single most replayed device:
  - Dhruv's Apollo 11 (13:09, peak 1.00): "is cheez ki baat maine video ke shuru mein kari thi". The ascent-engine switch
    broken in the opening scene stops the take-off.
  - Nitish's Mohit Sharma (21:43, peak 1.00): the tea-for-two-terrorists scene from the cold open, told in full.
  - Megalodon: the competitor's tooth marks are on the same little whale from the opening scene.
  - Titanic: "video ke shuru mein maine bataya tha, is jahaz ko unsinkable maana jaata tha."
- **Promise a count and deliver it in order.**
  - LED: "one engineer who ... made three radical breakthroughs". The video then follows crystal, p-type and
    brightness.
  - StudyIQ: "uske chaar bade kaaran hain", then "pehla kaaran ...".

  The viewer always knows where they are and how much is left.
- **Synthesis: put the pieces together aloud.** StudyIQ's top peak (10:35, 1.00): "Ab in chaaron ko ek saath rakhiye, aur
  poori picture aapko clear ho jayegi." Bronze Age: five crises multiplying each other, "and then the Sea Peoples came."
- **Evidence lives inside the story, as an object or a voice:**
  - "we know who the predator was, because it left a tooth in the whale's body";
  - the King of Ugarit's last letter: "Our city is sacked. May you know it!";
  - photos ("this is a photo of Xi senior being restrained by the Red Guards").

  The hits rarely say "according to". The thing itself is shown.

## How they open (the first 60–90 seconds)

They take a concrete moment, show the contradiction in it, ask the question aloud, and make the promise. Five openings
recur:
1. **The most dramatic moment, then rewind:**
   - Fern: the call to the CIA director;
   - Nitish: Mohit Sharma making tea for two terrorists;
   - Kento Bento: lock-picking at 5:30 a.m.;
   - Dhruv: the switch breaking on the Moon.
2. **A scene that holds the evidence:**
   - Megalodon: a little whale, a predator below, a tooth left behind;
   - Eons, right-handedness: a Neanderthal's teeth scratched by their own scraper.
3. **The viewer's own life:**
   - StudyIQ: reels of 70-year-old foreigners running, while our 60-year-olds complain of their knees;
   - Dhruv, North Korea: "aap kaise kapde pehente ho ... yeh bhi sarkaar batati hai", and a screenshot of your phone
     sent to the government.
4. **An object or demonstration:**
   - Vox: a syringe of water that won't compress;
   - Veritasium: a transparent LED that still glows red.
5. **A preview of revelations:**
   - Nitish, 26/11: Adani stopped for coffee; Headley met Mahesh Bhatt's son in a gym; two school friends in the US;
   - LEMMiNO's archival montage.

## Hindi specifics (Dhruv Rathee, Nitish Rajput, StudyIQ)
- **The question in plain Hinglish:**
  - "Lekin actual mein iski shuruaat kahan se hui thi?";
  - "Kya Titanic 3.5 ghante bach paayega?";
  - "Kaisa lagega doston, agar main kahun ...".
- **"Lekin" carries the joins, with "kyunki" and "isliye" behind it.**
  - Dhruv's videos use "lekin/par" 20–27 times per 1,000 words, "kyunki" 1.4–2.9 and "isliye" 0.3–1.3.
  - StudyIQ: "kyunki" 3.7, "yaani/matlab" 8.9.
  - "Aap" is heavy in explainers (StudyIQ 11.4, Dhruv's North Korea 8.4) and light in stories (Titanic 1.7, Apollo
    1.3).
- **Maps and photos named as they're shown:** "naqshe par dekhiye, exactly yahan", "is photo mein aap dekh sakte hain".
- **Explicit callbacks:** "video ke shuru mein maine bataya tha ...".
- **A short lesson at the end, addressed to "aap".** Dhruv: be stubborn like the Japanese; determination makes the
  impossible possible; never hand power over your life to authority.
- **A clock, and dramatic irony:** the viewer knows the switch is broken, or the ship will sink, before the characters
  do.

## Why insaan-kaise-bana v6 felt disconnected

The diagnosis, measured against the hits:

1. **Three questions, none of them the spine.**
   - The title asks "insaan kaise bana?".
   - The hook asks "baaki teen kahan gaye?".
   - The frame says "yeh kahani ek gumshudgi ki tafteesh hai".
   - The ending answers a fourth: "Toh insaan bana kaise? Kisi ek din mein nahi...".
2. **The hook's question goes unanswered for 15 minutes.** The first three chapters don't touch it: Piltdown, Taung,
   Lucy, Laetoli, Dmanisi, Attirampakkam, Narmada, Toba. It returns at 15:13 ("Toh ab aakhri sawaal") and is answered
   with "Scientists aaj bhi pakka nahi jaante".
3. **The chapter labels promise evidence for a case they don't argue.** "Pehla saboot: ek jhooth" is evidence of what?
   Piltdown speaks to brain-first versus walk-first, not to where the other three humans went. A frame is only as good
   as the logic under it.
4. **Two clocks mixed together.**
   - The order of discovery: 1856, 1863, 1871, 1912, 1924, 1953, 1974, 1976, 1982, 2003, 2010, 2017, 2018, 2020.
   - The order of deep time: 70 lakh, 37 lakh, 33 lakh, 18 lakh, 15 lakh, 3 lakh, 74 hazaar, 50 hazaar, 40 hazaar years
     ago.
   - The script swaps between them almost every line. The viewer can't tell whether a date is when something lived or
     when it was dug up.
5. **No controlling idea.** "Pehle pair, phir dimaag" (walking came before the big brain) and "Toumaï, jeene ki ummeed"
   were both there, but used once as facts, not as the thread every beat ties to.
6. **Facts are put side by side, not caused.**
   - 9 spoken lines start with "Phir" ("and then"), and 7 with "Aur".
   - "Kyunki" appears 0.4 times per 1,000 words, against 0.6–3.7 in the nine Hindi hits (median about 2).
   - "Isliye" appears 0.0 times, against 0.1–1.3.
   - "Aap" is not the difference: it runs 1.3–11.4 in the Hindi hits. Story videos sit low (Titanic 1.7) and explainers
     high (StudyIQ 11.4), against our 1.9.
7. **Mechanisms are asserted, not taught.**
   - "Africa ke bahar ke logon mein Neanderthal ka DNA nikla. Yaani hamare purvaj Neanderthals se mile" is one line. It
     never shows how DNA is read from a bone, or what "2% of you" means.
   - Deep time has no everyday picture.
   - The teaching moments, where the hits earn their replays, are missing.

## The formula, as a checklist

**Before any line is written, fill the spine sheet. The owner approves it before the script is written.**
```
Question (the title's, one sentence, ends in ?):
Contradiction that births it (belief vs fact / A vs B / paradox):
Answer in one or two sentences (what the viewer will understand at the end):
Controlling idea (the thread every beat ties back to; the last line plays on it):
Clock (deep time / calendar / a wall clock / one direction in space) and the announced flashbacks:
Protagonist the viewer follows (a person, a species, an object, "aap"):
Ladder: 4 to 7 rungs, each: sub-question asked aloud -> answer -> the new question it raises
  (each rung must need the one before it; if two rungs can swap places, it's a list)
Teaching stops: which concept, where, and its everyday picture
Plants and payoffs: what the first minute plants, and where it pays off ("yaad hai ...")
Promised count, if any ("teen mod", "chaar kaaran"):
Synthesis line (all the pieces together):
Ending: the one-sentence answer, the controlling idea's last turn, the hand-off to aap (lesson or question)
Cast: every named person, place and date; cut any that serve no rung
```

**After the draft, run the connection audit:**
- The hook's question, the title's question and the ending's answer are the same question.
- Every section opens with its question aloud and closes on an answer that raises the next.
- Every line links to the one before by cause ("kyunki", "isliye", "toh", "yaani", "lekin") or by a question. Lines
  starting "Phir" or "Aur" are rare (about 1 in 15).
- One clock. Every date is either deep time or calendar time inside one story, never both in turn.
- Every concept the answer needs is taught with an everyday picture, and the viewer's doubt is answered aloud.
- The first minute's plant pays off by name.
- The synthesis line and the hand-off to the viewer are both there.
