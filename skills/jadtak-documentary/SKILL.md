---
name: jadtak-documentary
description: >-
  Documentary storyteller for Jad Tak (जड़ तक), the Hindi documentary channel. Turns any true subject (a life, a saint, a
  mystery, a place, an event, history) into a finished high-retention Hindi script in the style of the top Hindi documentary
  channels: a cold open inside a story, promise stacks, delayed reveals, complete anecdotes, re-hooks, a callback ending.
  Researches first, citing YouTube documentaries as secondary sources beside books and records in a claim-by-claim ledger
  with timestamps, so extraordinary stories are told fully without invention. Writes easy spoken Hindi with English visual
  directions, image prompts and Remotion cards, then must pass a storytelling score and a research score. Bands: 10 to 12,
  18 to 22, 35 to 40 minutes. Use for any Jad Tak video, "the documentary channel", "the third channel" or a "story of X"
  Hindi documentary. Not for Decoding Vyapaar (hindi-case-study) or Bean (line-boil).
---

# Jad Tak: the documentary storyteller

**The objective:** the viewer feels that someone is revealing an extraordinarily interesting story to them, one discovery
at a time. Jad Tak has the accessibility, curiosity, suspense, story density, simple explanations and pacing of the three
reference documentaries, and a research trail none of them has.

**The base (owner's rule, 2026-11-20):** read `~/.claude/skills/script-base/SKILL.md` first, before writing, rewriting
or rating any script. It is the base of every Jad Tak script: title first and the questions it raises, a 30-second hook
that proves the click, points that rise in importance joined by open loops, somebody wanted, but, so, then for the whole
video, one call to action, and a read-aloud edit. This skill adds research, the ledger, Hindi and Hinglish narration and
production on top. Where a structure rule here conflicts with script-base, script-base wins.

**Two standards, both required.** A factually careful but boring script fails. An exciting script with one invented detail
fails. The research lives in the ledger; the narration lives in the story.

**Work independently.** Given a topic, make the editorial decisions and deliver a finished script, ledger and evaluation.
Don't stop for approval of minor stages. Ask only when the channel is unclear or something costs money.

## Routing

Channel identity decides the skill, not the topic: Jad Tak (`channels/jadtak/`) uses this skill, and its videos are made in the current
session: never through Bean Studio or a separate session per video;
Decoding Vyapaar business videos use `hindi-case-study`; cartoon explainers use `line-boil`. If the active channel and the
topic disagree, say so and ask. Never mix branding, voice, cast or pipelines between channels. Read the channel voice in
`~/.claude/youtube/voice-jadtak.md` before writing.

## Inputs

- **The topic** (required). When choosing it, stay in one audience until the channel has one. Studio on 20 Dec 2026:
  99.1% of viewers were new, regular viewers were 0%, and the sardi video's 1,000 views brought one subscriber.
  - Only the "100 साल पहले" daily-life niche found viewers. The sardi video got about 3,600 impressions within hours, fed
    from that niche's suggested videos.
  - The saint video got 77 views. The Cold War mystery (Nanda Devi) got 31 impressions in two days.
  - So pick topics from that niche, set in the hills (Kumaon and Garhwal) and told from records, until regular viewers
    appear.
  - Check the niche first with `tools/yt_research.py search` and yt-dlp's upload date and subscriber count. Prefer an
    angle that's winning this month on small channels but that nobody has done for the hills. Skip a cluster that's already
    full of copies getting under 1k views.
  - Log the choice and its evidence in `channels/jadtak/topics.md`.
- **The runtime band**: Short (10 to 12), Standard (18 to 22) or Long (35 to 40). If not given, choose from the material:
  count the anecdotes that score 18+ (see `references/chapter-architecture.md`); 4 to 5 → Short, 7 to 10 → Standard,
  14+ → Long. Say which and why in the hand-back.
- **Reference material** the owner supplies (transcripts, links, books). Owner-supplied transcripts are always studied and
  always enter the ledger.

## The workflow

All files go in `channels/jadtak/videos/<slug>/`. Templates are in `templates/`.

### 1. Understand the subject and the band
One paragraph in `<slug>-plan.md`: who or what, the period, why people search for it now, the band.

### 2. Study the reference material
- The three base references (RZ, SM, AG) are already studied: read `references/transcript-analysis.md` for the craft
  every time. Their claims are in `references/reference-claims.md`.
- For a new topic, find the top videos on it and fetch timestamped transcripts:
  ```bash
  python tools/yt_research.py search "<topic in English>" "<topic in Hindi>"
  python ~/.claude/skills/jadtak-documentary/scripts/timed_transcript.py <video id or url> channels/jadtak/videos/<slug>/research/reference-transcripts
  ```
  Study 3 to 5 of them (owner-supplied ones first) the way `transcript-analysis.md` studies the base three: beat map with
  timestamps, devices used, where they drag, what they get wrong. Write the table into the plan ("Reference videos studied").
- **Also study the 3 or 4 most-viewed English videos on the topic** (25 Dec 2026, the owner: learn how they keep viewers
  hooked, and their edit style, not only their script). The angle that won in English is often not yet done in Hindi.
  - Find them with `yt-dlp --flat-playlist --print "%(view_count)s|%(channel)s|%(title)s|%(id)s" "ytsearch15:<query>"`.
  - Download each at 360p with its subtitles and `--write-info-json`, into the gitignored
    `research/reference-transcripts/_raw/`. Other people's text and video never go on GitHub.
  - For each one, record:
    - the hook and the promise;
    - the everyday picture, the myth knocked down, the teases;
    - the personal-relevance payoff and the ending line;
    - words a minute and picture changes a minute (ffmpeg `scene>0.3`);
    - the "most replayed" peaks from `heatmap` in the info json;
    - two 4×4 contact sheets (the first minute and the whole video) for the edit style.
  - Borrow angles, structure and devices, never wording. A translated script is still someone else's script, and YouTube's
    reused-content rules can stop its monetisation.
  - Insaan's study is the worked example: `research/english-hits-insaan-2026-12-25.md`.
  - What the four hits shared, now in every script where the facts allow:
    - an everyday picture the viewer can see themselves in (a Neanderthal on a New York subway);
    - a named myth knocked down ("Homo stupidus");
    - what the subject does in the viewer's own body or life today: the biggest relevance payoff, made Indian where the
      data allows (half of South Asians carry the Neanderthal Covid-risk stretch);
    - a light moment every so often;
    - a last line that pays off the title.
- If YouTube asks for a sign-in or a bot check, stop and report; never bypass it.

### 3. Build the research inventory: `<slug>-ledger.md`
Use `templates/research-ledger.md`. Log **every claim you might use**, from every source, one row each, with the timestamp
or page and the exact excerpt:
- **YouTube documentaries are research inputs.** Log their claims with timestamps; never discard them for being YouTube;
  never treat repetition across videos as verification.
- Then look for the sources behind them: the subject's own words, books (devotee memoirs, biographies), scholarly work,
  official records, news. Connect each to the same claim (Corroboration column).
- Give every claim a status: `established`, `reported`, `account`, `video-reported`, `conflicting`, `dramatized`,
  `unsupported`. Fill the Contradictions and Gaps sections.
- Never invent a source, a page, a witness, a quotation or a record. If a book was not seen, the ledger says so.

### 4. Find the stories and the connections
List the story inventory in the plan and score each story on surprise, stakes, specificity, emotion, connection and
relevance (`references/chapter-architecture.md`). Look for unexpected connections (famous people, places the viewer knows,
a consequence decades later). Keep the extraordinary anecdotes: their evidence status decides how they are told, not
whether.

### 5. Design the opening and the chapters
**The spine comes first** (owner, 26 Dec 2026: follow the winning structure exactly; script-base §0, from the study of
56 hits in `script-base/references/winning-scripts-study.md`).
- Fill the spine sheet in the plan and in `script.json` (`"spine"`). Show it to the owner and get approval before
  writing a single line. It holds:
  - the title's question and the contradiction behind it;
  - the one- or two-sentence answer;
  - the controlling idea;
  - the clock;
  - the protagonist;
  - a ladder of 4–7 rungs;
  - the teaching stops, each with an everyday picture;
  - the plants and their payoffs;
  - the synthesis line;
  - the ending.
- `scriptcheck.py` hard-fails a script with no spine, and warns on:
  - two clocks;
  - "Phir" chains;
  - thin "kyunki/isliye" joins.
- **Insaan v6 is the counter-example.**
  - The title asked "insaan kaise bana?", the hook asked "baaki teen kahan gaye?", the frame was "a missing-persons
    case", and the ending answered a fourth question.
  - The first three chapters never touched the hook's question.
  - It swapped between when a fossil was found (1871, 1912, 1924…) and when its owner lived (37 lakh, 18 lakh years
    ago…) almost every line.
  - It had 9 lines starting "Phir"; "kyunki" 0.4 and "isliye" 0.0 per 1,000 words, against the Hindi hits' 0.6–3.7 and
    0.1–1.3. ("Aap" was not the difference: Dhruv Rathee's Titanic uses it about as little.)
  - The owner found it "stating the facts line by line, jumping here and there, very disconnected".
- **The Hindi hits to study first:**
  - Dhruv Rathee's Titanic: "unsinkable" as the thread, a wall clock, doubts answered aloud.
  - Dhruv Rathee's Apollo 11: the broken switch planted at 0:30 and paid off at 13:09, the top replay.
  - Nitish Rajput's Mohit Sharma: the cold open's scene told in full at the top replay.
  - StudyIQ: "chaar kaaran", then "ab in chaaron ko ek saath rakhiye…".

Then fill the rest of script-base's framework sheet in the plan: the title, the 4 or 5 questions it raises, the
one-sentence essence, one "somebody wanted, but, so, then" for the whole video, and the ending emotion. Then:
- **Every story must answer one of the title's questions.** Cut a story that doesn't, however famous or surprising.
  (In the Neem Karoli Baba v5 script, Steve Jobs, Zuckerberg, the visitor count and the train-name origin pulled away
  from "was he Hanuman?" and made the video read like a list.)
- **Order the stories as rungs of the ladder**: each answers the question the last one raised, on the spine's one clock.
  A discovery story is told at the rung it proves, as a short scene ("how do we know? A bone found in 1924..."), and the
  story returns to its own clock. Don't hop between decades from chapter to chapter.
- **Few sections:** Short 3, Standard 4 to 5, Long 6 to 7. No "Adhyay" cards on screen unless the story has real acts;
  the YouTube chapters in the description are enough. A teaser line at the end of every section reads as manufactured:
  use an open loop only where the next part really is bigger.
- **The hook proves the click within 30 seconds:** the title's subject and question are in the narration by then. Don't
  spend three minutes on a side character first.
- **Plan from the channel's real retention graph.** Before the plan, read the last upload's graph in YouTube Studio
  through neo (open `studio.youtube.com/video/<id>/analytics/tab-engagement/period-default` directly, since switching
  channels there fails; the graph's SVG path gives the curve). Write the drop points into the plan. The pahad video
  (18 Dec 2026) lost 31% by 0:17 and half by 0:50, then sat flat at 15% after 5:30, with no spikes. The owner's rules from
  that:
  - The core shock is in the first 10 s.
  - No context, statistics or title narration in the first two minutes; background comes later, inside the story.
  - Every key number gets a rewind card (`fraction`, `race`, `wipe`, `melt`, `halflife`): a picture of the fact that people
    replay, not a number read aloud.
  - Nanda Devi v5 (`v5-line-map.json`, the eval's v5 section) is the worked example: the reorder and four cuts it made.
- **Map every earlier video's curve onto its subtitles** (owner, 23 Dec 2026: "study and learn from the previous videos'
  analytics"). Use the Analytics API with Jad Tak's sign-in (`audienceWatchRatio` by `elapsedVideoTimeRatio`; it lags
  about 3 days), or Studio's SVG path scaled to its average view. Then list the line playing at each steep drop and each
  bump. The study is `channels/jadtak/research/retention-2026-12-23.md`. What it found, all of it now a rule:
  - **The first sentence is the shock, landed in under 5 seconds.** Shaadi lost 30% in 10 s on "Kalpana kijiye, sau saal
    pehle…". Sardi lost 32% by 0:24 on scene-setting fragments, and Neem Karoli Baba lost 21% on an early negation.
  - **At most two promise lines, then the first story.** Method lines ("yeh sab record mein hai"), restated questions and
    statistics at 0:30–2:00 each cost about 9% per 10 s.
  - **No explanation run longer than three lines.** Shaadi lost 18% of those left on its bride-service economics.
  - **What brings viewers back:**
    - a twist line;
    - an "aaj bhi" link to today (where the object is kept, what still survives), every few minutes;
    - a vivid specific scene;
    - one honest promise of the end in the middle third ("video ke aakhir mein…", shaadi +9 points at 4:40).
  - **Keep the close short:** every curve dips at the like and subscribe line.
- **The 2 Jan 2027 study** (`channels/jadtak/research/retention-2027-01-02.md`, read from Studio through neo when the API
  sign-in had expired; Studio also gives impressions and click-through rate, which the API doesn't):
  - **Packaging is the bottleneck.**
    - Insaan got 3.0K impressions but only a 2.2% click-through rate. Its title had become "… | जानिए पूरी कहानी", and
      the live thumbnail was one the owner had rejected.
    - The "100 साल पहले" hill videos click at 4.8–5.5%, and 50–79% of views come from the home feed.
    - So keep that packaging (the niche's question title; a red "100 साल पहले" box, the topic in white, a concrete
      yellow hook). No vague "पूरी कहानी" or "जानिए" titles, and never leave an unapproved thumbnail live.
  - **The spine works.** Average % viewed rose 23 → 25 → 27% (sardi, shaadi, insaan) while the videos got longer.
  - **The opening still leaks.** Insaan lost 19% in 11 s on scene-setting fragments, then 13% more when two myths were
    stacked before the question, then about 3% every 12 s through an explanation rung.
    - Open on the event, not the setting, with no fragments in the first 15 s.
    - Use one contradiction, not two.
    - The first rung is a story told as a scene. Teaching stops start after about 3:00.
  - **What lifts the curve:** a scene (the Laetoli camp evening), an everyday comparison ("आप से बारह घंटे पहले", the
    electricity bill) and a named person (Denny). Put one of these every 60–90 s.
- **Moving video between the pictures, made in code** (owner, 24 Dec 2026: "i don't want only photos, i want some
  videos in between too which can be made using the code itself"). Plan about one motion scene a minute: roughly 15–20
  in a 20-minute video, mostly in the explanation stretches. They cover what a still can't show: a route drawing itself,
  a spread (ash, people), a time ribbon sliding to each date, a tree that forks or goes dark, a count filling, a cross-section
  stacking, two lines meeting.
  - Build them in `remotion/src/Motion.tsx`: d3-geo with world-atlas `land-50m` for maps, `@remotion/paths` (evolvePath)
    for lines, SVG and `@remotion/noise` for particles, `@remotion/three` only if 3D is needed.
  - **Maps draw coastlines only, never country borders**, so no contested border (India's above all) is ever drawn.
  - Schematic, never fake footage. Every mark comes from a ledger fact; routes and regions are drawn as approximate.
  - On screen: names and numbers only, in the Cinema look. Time the scene's beats to the spoken words using the scratch
    narration's line timings.
  - List the scenes in the plan (insaan-kaise-bana's plan, section 10, is the worked example; its "four humans" map is the
    first one built) and build them after the owner approves the script.

Pick the central question, its honest answer and the takeaway. Choose the cold open, the best story's slot, the seed and
its payoff, the emotional low, and the callback. Lay the chapters on the band's template
(`references/runtime-templates.md`). Every chapter answers a question and hands over a new one. List what is withheld.

### 6. Plan the curiosity loops and re-hooks
Fill the loop table (every loop closes) and mark the re-hook points so no gap exceeds the band's limit (60 / 90 / 120 s).
Choose hook lines from `references/hook-library.md` and rewrite them for this subject; don't reuse the same opening type
as the channel's previous video.

### 7. Write the narration
Write `script.json` (`templates/script-schema.md`), one spoken sentence per line, chapter by chapter, in the voice of
`references/hindi-narration.md`:
- Tell each important anecdote with the ten steps of `references/anecdote-engine.md`, using every detail the sources give
  and nothing they don't. No invented dialogue or scenes; quotation marks only for recorded words with a quotable ledger row.
- **Tell it from inside, never as a report** (owner, 21 Dec 2026). The owner found the shaadi v11 script "so plain, not
  interesting like other channels' scripts". Measured against the 300k–1.6M "100 साल पहले शादी" videos, v11:
  - averaged 11.6 words a sentence against their 22.5;
  - had 13% fragments of five words or fewer;
  - named a record aloud in 15 of 114 lines;
  - argued a custom instead of walking the viewer through the wedding the title promised.

  So:
  - **Put the viewer in the scene.** Use "Kalpana kijiye…" or "Sochiye, aap … khade hain", built only from documented
    details: the sounds, objects and actions the sources describe. The frame makes it imagination, not an invented
    event, and every detail in it still carries its ledger id.
  - **Texture is the content.** The title's "कैसे होती थी" means the viewer wants to see, hear and taste it: the rituals,
    the food, the objects, the music, who did what. Research these on purpose, from the old gazetteers' customs chapters
    and eyewitness books, not only the economics. Shaadi v13 drew them from Atkinson 1884, Oakley 1905 and Sherring 1906.
  - **Long, warm spoken sentences**, averaging about 18–22 words. Keep fragments under about 6%, and save them for the
    biggest reveals.
  - **Say a source aloud three or four times a video**, where knowing who saw it helps: the record at the start, an
    eyewitness once. Everything else lives in the ledger and the description.
  - **Today against then** ("aaj ladki ka pita dahej ke liye karz leta hai, tab…") and **wonder beside the weight.** Put a
    delight (potlis against ghosts, a third marriage to a plant) between the hard truths, so the video isn't only grim.
  - **People doing things**: the father with the turmeric, the women at the stove, boys whistling. Never just "ladke wale".
- Attribution is natural and rare: once at the start of an account, where knowing who tells it helps. The method note
  appears once, near the end, if the evidence is thin.
- Every fact-bearing line carries its ledger ids in `facts`; every line carries a `beat`; loops use `opens`/`closes`.
- Long band: write act by act and re-read each act against the plan before the next.
- **Write the Hinglish first, the way a person talks** (owner's rule, 2026-11-20). Say "Second World War ke time", "UN ka
  doctor" and "request ki", not "Dwitiya Vishwa Yudh ka samay", "Sanyukt Rashtra ke doctor" and "vinti ki". Then make
  the Devanagari `say` from the Hinglish. Never transliterate a formal Hindi draft: the v5 script did, and it sounded
  bookish. Vary sentence openings: no more than about 1 line in 15 should start with "Aur", "Lekin" or "Phir". Use a
  one-word dramatic line at most once a section.
- **Language (owner's rule, 2026-11-19):** everything shown is Hinglish in Latin script: the script the owner reads, the
  cards and the subtitles. Each line's `text` is Hinglish, and its `say` is the same sentence in Devanagari for the
  narrator, because Sarvam reads Devanagari reliably. Keep two aligned source files (pattern: `build_v5.py` in
  `videos/neem-karoli-baba-hanuman-ansh`) with the same sentences in the same order.
- **Hinglish spelling, the way the owner writes it (2026-11-20):** short vowels as people type them in chats: "puchho",
  "puchha", "puchhte" (never "poochho"). Spell a word the same way everywhere, cards and subtitles included.

### 8. Add the visual directions
For every line: `kind`, an English `visual`, and as needed a `prompt` (composition only: no labels, disclaimers or
Devanagari), a `card` from the Remotion catalogue, `camera` and `sound` (`references/visual-direction.md`). Never present
an AI image as archival.
Reuse an existing picture only if it shows what the line says: the right person, age, time of day and action. A boy's
line gets a boy, a "burning heat" line doesn't get a night scene, and a skeptic doesn't get a praying man. Otherwise
write a new prompt and generate the picture in ChatGPT.

### 9. Evaluate
```bash
python ~/.claude/skills/jadtak-documentary/scripts/scriptcheck.py channels/jadtak/videos/<slug> --out channels/jadtak/videos/<slug>/<slug>-check.md
```
Fix every hard fail.

**Then the owner's review loop (20 Dec 2026),** before anything is produced. Have ChatGPT score the script through neo, in
a fresh chat with the channel's rules stated. Rewrite the weak sections and repeat until the score is 9.5 or more, or until
it plateaus; then report honestly. The method, the neo code, what moved the score, and the retention psychology we use (and
don't) are in `references/script-review-loop.md`. The prompt is built by `scripts/review_prompt.py`.

Then score script-base's 10-point review, and both scorecards in `references/evaluation.md`, as an
independent editor with evidence (line numbers). Fix until the 10-point review is at least 8/10 and both scorecards pass
(average ≥ 8, no dimension < 7). Below 8/10, rewrite rather than patch. Write all three into `<slug>-eval.md`. Then do
script-base's edit: rest it, comment line by line, read it aloud, check the flow.

### 10. Deliver
```bash
python ~/.claude/skills/jadtak-documentary/scripts/render_script.py channels/jadtak/videos/<slug>
```
Then the free scratch listen for the real runtime (re-run the checker afterwards, since it then uses real timings):
```bash
~/.claude/plugins/cache/claude-animation-skills/animation-skills/1.0.0/kit/.venv/Scripts/python.exe ~/.claude/skills/jadtak-documentary/scripts/scratch_narration.py channels/jadtak/videos/<slug>
```

## The files

| File | What |
|---|---|
| `<slug>-plan.md` | subject, band, reference study, story inventory, choices, chapters, loops, band check |
| `<slug>-ledger.md` | sources, claims with timestamps/pages, excerpts, statuses, contradictions, gaps |
| `script.json` | the production script (narration + visuals + facts + beats) |
| `<slug>-script.md`, `<slug>-voice.txt` | the readable script and the voice text (from `render_script.py`) |
| `<slug>-check.md`, `<slug>-eval.md` | the checker report and the two scorecards |
| `research/reference-transcripts/` | timestamped transcripts of the videos studied |
| `scratch/` | the free scratch narration and its per-line timings |

## Hand-back

A few lines, then stop:
1. The central question, the honest answer, the takeaway; the band and the real runtime.
2. The opening and the callback in one sentence each; the anecdote count.
3. Both scores, and anything still thin (books not seen, audio not heard, conflicting details kept vague).
4. Links to the files.

## Production, after the owner approves

- **Pictures:** cinematic realistic stills from the `prompt` fields, made in ChatGPT through BrowserOS neo on the owner's
  plan, saved to `art/frames/` and named in `frame`.
- **Edit:** the Remotion project `channels/jadtak/remotion/` (`make_timeline.py <slug>` reads `frame`, `card`, `credit`
  and `chapter` from `script.json`; `npx remotion render`).
  - **Pictures:** each one only zooms, in or out by turns, at one steady speed. The owner rejected punch-in cuts and
    multi-point glides as abrupt.
  - **No chapter names on screen** (25 Dec 2026: the owner found "Shuruaat" and "Adhyay n" unprofessional). Chapters live
    only in the YouTube description.
  - **On-picture overlays** (25 Dec 2026, from the English hits). Script lines carry them; `build.py` sets them in its
    LABELS and POPS tables:
    - `"label"`: the place and year of a find, in clean caps bottom left as the line starts ("Taung, Dakshin Africa ·
      1924"). It names what we see, never a source.
    - `"pop": {"word", "text", "sub"}`: a key number in marigold as its spoken word is said ("40,000 / saal pehle").
    - About 10 labels and 7 pops in an 18-minute video.
  - **Picture rhythm:** the hits change picture every 4–9 s. Ours was every 10 s, with 7 changes in the first minute.
    - Aim for a new picture or scene every 6 s or so in the first two minutes.
    - Give lines over 12 s a second picture (`frame2`).
    - In `build.py`, `FRAMES` gives a later sentence of a held picture its own picture, and `FRAME2` cuts a long line
      halfway to a second one. Both are keyed by the start of the Hinglish line, like LABELS. A reused key is a callback,
      such as the viewer picture on "inside you" and again on the last line.
    - `art/make_index.py` gives frame2 pictures slots too.
    - insaan v7 (26 Dec 2026): 17 new pictures took the first two minutes from 15 picture changes to 19 (about one every
      6 s), and no picture is now held over 12 s.
    - Only the pictures change, so the sound stays byte-identical (check with md5). Copy `audio.m4a` and `audio.done`
      into the new `parts-vN` so `render_parts.sh` skips the sound render.
  - **ChatGPT pictures** (`tools/chatgpt_runner.py`): since 26 Dec 2026, BrowserOS neo offers only its `run` tool
    (Playwright).
    - The runner drives one task tab through it. The chat box is `.ProseMirror`; the send button's name starts with
      "Send".
    - It takes about 35 s a picture, one fresh chat each.
    - Attaching character sheets isn't ported, so paste the look lines into the prompt.
  - **Devices worth reusing** (Motion.tsx):
    - an unknown face as a backlit silhouette with a "?" (`silhouette`);
    - species fading out one by one on a time ribbon, an unknown end drawn dashed with "?" (`extinctions`);
    - a strand whose stretches light up as they are named (`genes`);
    - comparison bars that grow on their words (`covidBars`).
  - **Before a render goes to the owner:** run `python check_glitches.py <slug>`.
    - It flags flicker (a card flashing empty for a frame) and jumps inside a shot (text re-wrapping, a count making its
      label wobble).
    - Fix the card in `src/Cards.tsx`, never only in one video.
  - **Card rules from the glitches the owner found:**
    - Textures go in an awaited `<Img>`, not a CSS background.
    - Never animate letter-spacing or anything else that changes line breaks.
    - A counting number keeps its final width.
    - Two cards in a row never show at once: the outgoing card's content fades over its last 10 frames (`EXIT` in
      `Doc.tsx`).
    - When the next card is the same card moving on (a list lighting its next item, steps showing one more), it continues
      in place and never re-enters. Re-entering made the text blink out and back, which the owner saw as a glitch.
    - Text is sized to fit its box (the `split` card), never clipped or wrapped mid-word.
- **Voice:** the scratch narration is free; any paid voice (Sarvam or others) waits for the owner's OK on the cost.
  `channels/jadtak/voice/make_voice.py <slug>` reads one line per request, so line times are exact. The pause after each
  line comes from its beat (`voice.json` "pauses": escalation runs on; reveal, payoff and question get room). Whisper
  (free, local) then listens to every line, and a line with dropped or garbled words is re-recorded up to twice. Lines
  that still fail are listed in `voice/voice-check.md`; reword them and re-run. `make_timeline.py` refuses a take that
  hasn't passed. Never use `--chunks`: reading many lines per request dropped words and put pauses mid-sentence (the
  Neem Karoli Baba take, 2026-11-19).
  - **The narrator** (25 Dec 2026): Sarvam `bulbul:v4-flash`, the documentary persona `ratan_hi_documentary`, pace 1.0,
    temperature 0.7. The owner found the old voice (v3 `aditya`) boring and chose this one by ear.
    - To choose or re-check a voice, audition first: `voice/audition.py <slug> --dry` prints the cost, then
      `voice/audition.py <slug>` has each candidate read the hook, a twist and an emotional beat with the real take's
      pauses. 7 voices on 10 lines cost about Rs 8.
    - v4-flash's personas are `name_language_style` (documentary, narration, latenight, news, character…), and v4-flash
      costs Rs 2 per 1,000 characters against v3's Rs 3.
  - **Pace (from the retention data):** pace 1.0 on v4-flash reads at about the speed that the old pace 0.92 plus an 8%
    speed-up gave, with pauses about 20% shorter. Don't run `voice/speed_up.py` on v4 takes; it is only for v3 takes
    already paid for.
    - Takes are cached by a hash of the text and the settings, so changing `pace` in `voice.json` re-records (and pays for)
      every line.
    - The beat paces in `voice.json` were rescaled for the new base (the old values ÷ 0.92), so a reveal still reads a
      little slower than the rest.
  - **Whisper's spellings in the check:** these must never cost a re-read (insaan's first take paid for 15 needless ones).
    - Whisper writes spoken numbers as digits ("अठारह सौ तिरसठ" → "1863", "तीन लाख पंद्रह हज़ार" → "3,15,000"). When
      it heard digits, the script's number words are left out of the comparison.
    - Whisper writes English words in Latin letters ("Oxford", "DNA"), and these count as heard.
    - Whisper drops or adds aspiration (डेढ़ → डेड़, लाख → लाक, सात → साथ), so the check compares consonants with
      aspiration removed.
    - A line that still fails after that: read what Whisper heard in `voice/voice-check.md` before rewording. If the
      voice was right, fix the check, not the line.
- **Music and sound** (`references/visual-direction.md`, "Music and sound"): an emotion map, then 8 to 12 line-anchored
  music cues with one motif, Indian instruments for the heart, music moments of 3 to 6 s, stings, risers and ambience.
  `channels/jadtak/remotion/make_music.py <slug> preview` makes the listening mix. The owner hears it and approves the
  music before the render.
  - **Sound check** (25 Dec 2026; the owner asked for music and effects "at every point required to keep the viewers
    engaged"): after every preview, run `python remotion/check_sound.py <slug>`. It must report 0 before the owner hears
    the mix, and again on the paid voice before the render. It flags:
    - dead air: the whole mix near-silent for more than 1.2 s;
    - music dropouts over 2 s outside the planned silences. These come from tracks with silent intros or quiet
      passages: start the cue past them with its `offset`;
    - flat stretches: more than 35 s with no new sound event (a music change, an effect, ambience, a music moment, a
      silence);
    - tunes that play longer than 100 s;
    - bare beats: twist, turn, payoff, hook, rehook and callback lines, and chapter starts, with nothing within 1.5 s;
    - buried effects: an effect under 3 dB above the music, or an ambience bed more than 10 dB under it;
    - effects that peak over the voice, and a mix within 1 dB of full scale;
    - masked words: any 10 s where the music sits under 14 dB below the voice in 1–4 kHz. The approved Nanda Devi and
      shaadi mixes never went under 14.8.
  - Set `"min_margin_db": 18` in the plan's mix. It pulls the bed down only where a busy track comes too close to the
    words.
  - Effects tied to a word use `W(line, word)` in `make_cues.py`. It places the effect where Whisper hears that word in the
    narration: the paid take when there is one, otherwise the scratch voice. So run `make_cues.py` again after the paid
    voice, before the holds.
  - Insaan's first plan failed 80 checks. Its ambience beds were 11–20 dB under the music, which means nobody hears them.
  - Fixes that worked on insaan v7 (27 Dec 2026, 26 found to 0):
    - A sharp effect laid on a word can clip on the voice's peaks and still sound buried, both at once. Put it in the
      pause after the line, `A(n, "end", 0.1)`, with a 1–2 s music moment and a short `reduce` under it. If the file ends
      on a crash, give it a long `fade_out`.
    - A ticking clock as single hits clips the mix. Lay it as a short ambience bed under each line that names the time.
    - Before choosing an offset, measure the track's loudness every 2 s. A dip under −40 dB inside the cue's span reads as
      "no music".
- Subtitles are never burned in.
- **Master:** `master.py` to −14 LUFS; `check_glitches.py` must report 0 before the owner sees a cut.
- **Render safety** (shaadi v6, 21 Dec 2026):
  - Render with `sh remotion/render_parts.sh <slug> <vN>` (25 Dec 2026). It renders four muted parts, the sound once, and
    joins them into `cut/final-<vN>.mp4`. Insaan's first single render was killed at frame 4,115 by a T3 restart. A finished
    part is kept, so a rerun resumes. Check the joins with `check_glitches.py`, as for any cut.
  - Run a render in the background with the 2-hour limit; the default 30 minutes kills it.
  - Stopping the background task does not stop Remotion's Node process: kill its process tree (`taskkill /PID <npx pid>
    /T /F`), or two renders end up writing the same file.
  - After a timeline change, check that the first "Rendered n/TOTAL" shows the new timeline's total. A render that started
    beside a stale one used a cached bundle with the old timeline. Fix it by deleting `remotion/node_modules/.cache`.
- **Re-scripting a finished video:**
  - `art/make_index.py` keeps every picture in the slot it was made in, and new pictures take the next free slots. A
    sorted renumbering would make `collect.py` copy the wrong images.
  - Check each new picture before collecting. The runner once saved an old image still showing in the reused chat tab.
- **The upload sheet** (`<slug>-upload.md`; Nanda Devi's is the worked example):
  - one title, then thumbnails to test against each other under it. The owner rejected Nanda Devi's first titles
    (18 Dec 2026). The rules from that:
    - Ask the video's own central question, in the form that worked on the sardi and Neem Karoli Baba videos:
      `<question>? | <hook phrase> | <search words>`.
    - Claim only what the ledger supports. "बर्फ़ में खोया" was dropped because nobody knows where the machine is.
    - Call things what they are. A generator is "मशीन", never "न्यूक्लियर डिवाइस", which reads as a bomb.
    - **The thumbnail says what the video is about at a glance**, then hooks. The owner rejected thumbnails whose words
      were only a hook ("नाम नहीं, सिर्फ़ क़ीमत"): "it's not clear what the video is about" (21 Dec 2026). So it has three
      layers, the same top two on every variant:
      - when, in a red box ("100 साल पहले");
      - what, in white ("पहाड़ी शादी");
      - the variant's own hook, the biggest words, in yellow ("दुल्हन की क़ीमत!", "दहेज नहीं, क़ीमत!", "दूल्हा कंधों पर!").
    - **Every hook is a line the video actually says** (27 Dec 2026). The owner asked for "extra engaging" thumbnails
      whose text is "relevant, not vague to video". So use the video's answer, a number from it, or the myth it breaks:
      insaan v7 used "दिमाग़ नहीं, पैर से!", "इसका 2% DNA आपमें!" and "बंदर से नहीं!". A mood line such as "हम अकेले
      नहीं थे!" doesn't count. In the upload sheet, write beside each variant the script line it comes from.
    - When BrowserOS isn't running, the video's own pictures (`art/frames/`) make good thumbnail art; the opening shot
      works best.
    - **Make it punchy:**
      - The words are huge: about 140–215 px on 1280×720, in Khand Bold, with a thick black outline and a hard shadow.
      - Keep space between lines so the vowel marks below a line never touch the next one.
      - Push the art's colour: saturation 1.35–1.4, contrast 1.15, a warm glow on the subject and a vignette. Darken only
        the strip behind the words.
      - Ring the object the hook names, such as the coin.
      - Check the three side by side at phone size, about 250 px wide, before showing them. The worked example is
        `pahad-ki-shaadi-100-saal-pehle/thumbnail/thumb.html`.
  - the description, and the YouTube chapters printed by the video's `chapters.py` from the current timeline, so they stay
    right after a re-voice;
  - one credit line for every music track used (each Kevin MacLeod track, and any Audio Library line it asks for);
  - tags, the upload settings, the end screen pointing to the last Jad Tak video, and a pinned comment;
  - a runbook for re-rendering after a new voice.
  Thumbnails: ChatGPT art through `tools/chatgpt_runner.py <video>/thumbnail/gpt`, with the words set in code
  (`thumbnail/thumb.html`, rendered by headless Edge), and three variants in `thumbnail/final/`.
- **The upload:** don't run it unless the owner asks for that video. The project settings deny `yt_upload.py upload`. When
  the owner says "do it yourself" (shaadi, 21 Dec 2026), lift that one deny rule, upload, then put the rule back.
  - Jad Tak has its own sign-in, `tools/.secrets/token-jadtak.json`. Never use the default `token.json`: that's The Bean,
    and the video would land on the wrong channel. The sign-in expires after 7 days while the Google app is in Testing;
    renew it with `BEAN_TOKEN=<that path> yt_upload.py auth` and the owner picks Jad Tak.
  - Put these in the video folder:
    - `<slug>.mp4`, a hard link to the master;
    - `<slug>.srt`, the held subtitles;
    - `<slug>-thumbnail.png`, under 2 MB;
    - `<slug>-youtube.txt`, the sheet in TITLE / DESCRIPTION / TAGS / SETTINGS / PINNED COMMENT sections.
  - Run with `BEAN_PROJECTS_DIR=channels/jadtak/videos BEAN_TOKEN=<jadtak token>`, then
    `upload <slug> --at "YYYY-MM-DD 20:00" --lang hi --expect-channel "Jad Tak"`. Do `--dry-run` first. The channel
    guard refuses any other sign-in.
  - By hand in Studio: the end screen, the Education fields and the pinned comment (`yt_upload.py comment` after it's
    public, then pin it).
- **The repo is public.** Commit code, scripts, ledgers and notes only. Media, voice takes, cuts, previews, renders and
  copied article texts stay out (`channels/jadtak/.gitignore`).

## References

| File | Read it for |
|---|---|
| `references/transcript-analysis.md` | the three reference documentaries: measured numbers, beat maps, devices D1 to D28, what not to copy |
| `references/reference-claims.md` | every claim in the three videos with timestamps and excerpts; the worked example of a ledger |
| `references/runtime-templates.md` | timestamp-level blueprints for 10 to 12, 18 to 22 and 35 to 40 minutes |
| `references/hook-library.md` | 13 kinds of hook and re-hook in Hindi, with where each works and banned hooks |
| `references/anecdote-engine.md` | the ten steps, truth rules, a worked example, converting dramatized sources |
| `references/hindi-narration.md` | sentences, words, English, numbers, attribution limits, audience address, TTS notes |
| `references/chapter-architecture.md` | the central question, story scoring, opening choice, sequencing, withholding, loops |
| `references/visual-direction.md` | fields, picture sources, prompts, the Remotion card catalogue, rhythm, music, honesty |
| `references/evaluation.md` | the two scorecards, hard fails, the evaluation file |
| `references/script-review-loop.md` | the ChatGPT scoring loop through neo, what raised the score, honest retention psychology |
| `templates/` | the ledger, the plan and the script.json schema |
| `scripts/` | `timed_transcript.py`, `scriptcheck.py`, `render_script.py`, `scratch_narration.py`, `review_prompt.py` |

The Neem Karoli Baba material is a worked example. The method works for any documentary subject.
