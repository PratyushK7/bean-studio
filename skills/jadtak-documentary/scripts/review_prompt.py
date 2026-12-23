"""Writes <video>/review/prompt-<version>.txt: an independent scoring prompt for ChatGPT with the numbered narration and what
is on screen, read from script-hinglish-source.txt. Upload the file to a fresh ChatGPT chat through neo (see
references/script-review-loop.md); never paste a score yourself.
  python review_prompt.py <video folder> <version> --title "<the video's title>" [--audience "<who clicks it>"]"""
import argparse, json
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("version"); ap.add_argument("--title", required=True)
ap.add_argument("--audience", default="Hindi viewers who click '100 saal pehle log kaise...' history videos, and people from Uttarakhand")
ap.add_argument("--minutes", default="about 11")
a = ap.parse_args()
P = Path(a.video)
out, n = [], 0
for raw in (P / "script-hinglish-source.txt").read_text(encoding="utf-8").splitlines():
    if not raw.strip() or raw.startswith("#"): continue
    if raw.startswith("@CH|"): out.append(f"\n[SECTION: {raw[4:]}]"); continue
    f = [x.strip() for x in raw.split("||")]
    n += 1
    screen = ""
    if len(f) > 2 and f[1] in ("card", "map"):
        c = json.loads(f[2]); pr = c.get("props", {})
        screen = f"  [on screen: {c['type']} card: " + "; ".join(f"{k}={v}" for k, v in pr.items() if k != "head") + "]"
    out.append(f"{n}. {f[0]}{screen}")
script = "\n".join(out).strip()
prompt = f"""You are a ruthless, independent YouTube script editor who has studied what keeps Hindi viewers watching documentary channels (Dhruv Rathee, Nitish Rajput, RAAAZ by Kunal, Rishi Docs, "100 saal pehle" history channels). You did not write this script and have no reason to be kind. Score it as a viewer on a phone who will leave the moment they're bored.

The channel: Jad Tak, Hindi documentaries told as stories, every fact from cited records (period documents, papers, books, museum records). Narration is in Hinglish (shown here in Latin script); the final video is {a.minutes} minutes, one AI still or a code-made card per line. The title will be: "{a.title}". The audience: {a.audience}. The channel's videos have lost about 31% of viewers by 0:17 and half by 0:50, so the first 30 seconds matter most.

The channel's fixed rules, which you must score within (don't mark the script down for obeying them; judge how well it tells a story inside them): it never invents a name, a line of dialogue, an event or a scene. A person it follows may be an openly composite figure built from the records, so they cannot be given a name, words or private decisions the records don't contain. Every fact must come from the records. A mid-video subscribe ask and a short closing (comment question, next video, like and subscribe) are required by the channel.

Score each of these from 0 to 10 (decimals allowed), with the line numbers that justify the score:
1. Hook (the first 30 seconds): does the first line stop the scroll in 5 seconds, and do the next lines prove the click and make leaving feel like a loss?
2. Curiosity architecture: open loops, delayed reveals, promises paid off late; is there always an unanswered question pulling the viewer forward?
3. Escalation: does each section feel bigger than the last, with no flat stretch longer than about 45 seconds?
4. Retention psychology: stakes, contrast, pattern interrupts, specific numbers, "you" framing, emotional peaks and valleys, payoff timing.
5. Story: is there a somebody who wants something against an obstacle, or does it read like a list?
6. Spoken language: simple, natural Hinglish a 12-year-old follows, said the way people talk, with no bookish or awkward lines?
7. Emotion: does it make the viewer feel (surprise, unease, sadness, warmth), with a real emotional low and a landing at the end?
8. Ending: does the final answer land, does the callback satisfy, and are the comment question, subscribe asks and next-video pitch natural?
9. Title delivery and focus: does every section answer the title, with no detours?
10. Rewatch and share value: moments people screenshot, quote or send to family.

Then give:
- OVERALL: one number out of 10 (not an average if one weakness drags the video down).
- The 8 weakest lines or stretches, by line number, each with what's wrong and a concrete rewrite in the same Hinglish style. Don't invent facts: rewrites may only reorder, sharpen or cut what the script already says.
- The single biggest structural change that would raise retention.
Be specific and harsh; a 10 means it would beat the best-performing competitor video on this topic. Plain text, no tables.

SCRIPT:
{script}
"""
(P / "review").mkdir(exist_ok=True)
(P / f"review/prompt-{a.version}.txt").write_text(prompt, encoding="utf-8")
print(n, "lines;", len(prompt), "chars ->", P / f"review/prompt-{a.version}.txt")
