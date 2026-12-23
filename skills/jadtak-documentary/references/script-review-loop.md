# The ChatGPT review loop: score the script independently, then rewrite

The owner's rule (20 Dec 2026): finalise the script only, with nothing produced from it. Then:
- open ChatGPT through neo;
- have it score the script without bias;
- rewrite the weak sections from its review;
- repeat until the score is 9.5 or more.

The script must hook and keep viewers to the end, using psychology. The worked example is
`videos/pahad-ki-shaadi-100-saal-pehle/review/`: prompt-v1…v11, score-v1…v10, and the versioned sources.

## The loop

1. **Write the Hinglish source first** (`script-hinglish-source.txt`). Don't write the Devanagari voice source until the
   loop ends, so only one version gets converted.
2. **Build the prompt:**
   `python ~/.claude/skills/jadtak-documentary/scripts/review_prompt.py <video> v<N> --title "<title>"`.
   - It numbers every line and shows the cards.
   - It tells the scorer the channel's fixed rules (no invented names, dialogue, events or scenes; composite people are
     allowed; the midroll and closing are required), so the scorer judges storytelling within them.
   - Without those rules in the prompt, every review marks the story down for "no name, no dialogue", which the channel
     forbids anyway.
3. **Send it to a fresh chat each time.** A follow-up in the same chat anchors on the earlier review and flatters the
   changes. In neo (one `run` call, page = your ChatGPT tab):
   ```js
   const p = browser.page(ID); await p.goto('https://chatgpt.com/');
   const find = async (re) => { const s = await p.snapshot({mode:'interactive'}); const l = s.text.split('\n').find(x => re.test(x)); return l && l.match(/ref=(e\d+)/)[1]; };
   await p.click(await find(/button "Add files and more"/));
   const r = await p.click(await find(/button "Add photos & files/));      // r.fileChooserOpen
   await p.upload(null, ['C:\\...\\review\\prompt-vN.txt']);
   await p.waitForText('prompt-vN', {timeout: 15000});
   await p.click(await find(/textbox "Ask ChatGPT"/));
   await p.insertText('The attached file holds your full instructions and the script. Follow the instructions in it exactly and score the script.');
   await p.waitForTime(1500); await p.click(await find(/button "Send"(?! \[disabled)/));
   ```
   - Attaching the file keeps 14k characters out of the tool call.
   - If the file picker hangs the tab (23 Dec 2026: every later action on ChatGPT timed out), paste the prompt as text
     instead. A small Python script reads the prompt file, puts it into the `run` code as a JSON string
     (`page.insertText(<json>)`, then click "Send") and calls neo through `tools/neo.py`, passing the MCP session id as
     `session` so it can use your tab. That keeps the text out of the tool call too. Use unique placeholders such as
     `@@TEXT@@`, because the prompt itself contains words like TEXT.
   - Then wait until the "Stop" button is gone (poll a snapshot every ~9 s, under 60 s per run).
   - Read the reply with `p.read()`, sliced from "ChatGPT said". Pull out the lines that match `/\d(\.\d)?\s*\/\s*10/`
     plus the "weakest" and "structural" sections, so the reply doesn't flood the context.
4. **Save each review** as `review/score-vN.md`: the chat link, the overall and category scores, and the points it made.
   Back up the source as `script-hinglish-source.vN.txt` before rewriting.
5. **Rewrite.**
   - Take its structural change seriously.
   - Take a line rewrite only when it keeps every fact exact; check each one against the ledger. Reviewers sometimes
     round a fact ("three years" for 33 months) or drop a qualifier ("kam se kam").
   - A new fact needs a ledger row before it goes in.
6. **Noise:** the same script scores about ±0.5 apart in different fresh chats. From the point where the changes get small,
   send each version to two fresh chats at once (two tabs) and use the average.

## What moved the score (pahad-ki-shaadi, 7.0 → 8.45)

- **One person, followed through the whole video** (5.8 → 7.6 on story). Use a composite, said openly: "Record mein aisi
  hazaaron ladkiyon ka zikr hai. Lekin kisi ka naam nahi. Sirf unki keemat. Aaj inhi record se, ek aisi hi ladki ki zindagi
  jod kar dekhenge." Every section is a stage of that person's life (her price, her wedding, "shaadi ya sauda", her bond,
  another life, the reckoning). Every fact answers a question about her ("kya woh akeli patni thi?").
- **One central question with real stakes, asked once,** not three promises: "Uski keemat ek baar chukaayi gayi. Par kya
  woh zindagi bhar usi keemat se bandhi rahi?" Then answer it in the last lines.
- **The first line is the shock, made concrete:** a price as years of a labourer's wages beats a price in rupees.
- **The darkest fact belongs at the midpoint as a question,** not near the end: "shaadi aur sauda ke beech line kahan
  thi?" It changes how the viewer reads everything after it.
- **The midroll comes after a finished reveal,** with a short loop after it. Never put it right after promising the
  heaviest part.
- **Reveals stated as absences land harder:** "Lekin is shaadi mein ek cheez nahi hone waali thi. Saat phere."
- **Room around the heaviest lines:** short separate lines ("Sau ladkiyan, har saal. Aur kisi ka naam nahi.").
- **Put the viewer in the person's place once, at the climax:** "Ab sochiye, aap woh ladki hain, aur aapka pati guzar gaya
  hai."
- **The callback is the climax:** "Record ne uska naam kabhi nahi likha. Bas uski keemat likhi, ek mare hue sikke mein."
- **Cut what doesn't serve the person:** the Scottish bagpipe, the raja's tax, the Tola ghost, the roof wedding. Each was
  true and interesting, and each was flagged as a detour.
- **Vary the openers:** a reviewer notices when every line starts with Par / Aur / Toh.

## Retention psychology we use, and what we don't

Use:
- open loops paid off late (the dead coin from 0:40 to the last minute);
- the central question restated at each turn;
- contrast (dowry against bride price, the lower villages against the Bhotia valleys);
- concrete numbers turned into rewind cards;
- second person at the peak;
- pattern interrupts (one-word lines like "Nahi.");
- an emotional low before the end;
- a callback ending.

Don't:
- fake cliffhangers or promises the video doesn't keep ("aage jo hua woh chaunka dega");
- invented scenes or dialogue;
- stretching a fact for drama.

They break the channel's rules, and viewers who notice leave, which costs more retention than the trick gains.

## The ceiling

- The pahad-ki-shaadi loop plateaued at 8.0–8.5 after the structure settled: v8 8.5, v9 8.2, v10 8.3 and 7.8, v11 8.5 and
  8.4.
- The lowest category stays "story" (7.4–7.6), because the composite person cannot act or choose. The prompt also says a 10
  "would beat the best competitor video".
- Past this point the reviews start recommending the structure the script already has, so further rounds are noise.
- When that happens, report the scores to the owner, with the reason. Ask whether to keep going, relax a rule (for example
  a clearly labelled reconstructed scene), or accept. Don't claim a 9.5 the scorer didn't give.

## Checking that it is really better (the owner asked, 20 Dec 2026)

Absolute scores drift. Prove an improvement with a **blind head-to-head**:
- Give one fresh chat two drafts labelled A and B, never v1 or v11. The upload's file name is visible to the scorer, so use
  `drafts-ab.txt`, not `compare-v11-v1.txt`.
- Ask: which would you watch longer, and where would you leave each one; section by section; what the weaker draft does
  better; the verdict and its confidence.

What the first run showed:
- v11 beat v1 only 9.0 to 8.8. It was better on story, emotion and pacing, worse on the first 30 seconds, curiosity hooks
  and historical texture.
- That chat suggested bringing back v1's best curiosities. v12 did it, tied to the girl. It dropped to 7.8, and v11 beat
  it in a blind A/B with high confidence ("more encyclopedic, less cinematic").
- So focus beats texture: add a curiosity only if it moves the person's story forward.
- **The owner overruled that (21 Dec 2026).** Even after the new opening, v11 "feels so plain, not interesting like other
  channels' scripts". ChatGPT scores structure; it underrates the sensory, told-from-inside writing that the niche's big
  videos live on.
  - Never let the score strip out texture. The texture has to be told as a scene, not listed. v12 failed because its
    curiosities were bolted on as facts.
  - The owner's own reaction outranks any score. Ask the scorer specifically about immersion: "can you see, hear and feel
    the scene?"
  - Use the writing rules in SKILL.md step 7, "Tell it from inside".
- One A/B's advice can contradict the next. Decide by repeated tests (alternate which draft is A), not by one chat's
  suggestion.

**ChatGPT as the writer, not only the critic** (a full revamp from a brief with the ledger facts as the only facts):
- It produced an essay: twice the length, bookish Hindi, lecture lines, a garbled fact, and the format ignored.
- It scored 7.45 against v11's 8.45, and lost the blind A/B.
- So use ChatGPT to criticise and suggest line rewrites. Write the script yourself, and check every suggested line against
  the ledger.
