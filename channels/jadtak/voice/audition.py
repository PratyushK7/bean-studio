"""A short audition of Sarvam voices on a few lines of one script (PAID, but only a few rupees: --dry prints the cost first).

    python audition.py <slug> --dry                 characters and cost, no request
    python audition.py <slug>                       every candidate below -> videos/<slug>/voice/audition/<name>.mp3
    python audition.py <slug> model/speaker[@temp] ...   only these candidates (e.g. bulbul:v4-flash/ratan_hi_documentary@0.9)

Each line is read on its own with the beat pauses and beat pace of the real take (make_voice.py), so a candidate sounds as
it would in the video. Every candidate reads at pace 1.0 (the real take's 0.92 sped up 8% by speed_up.py comes to about the
same), so only the voice differs. Requests are cached like make_voice.py's, so a rerun pays only for new candidates."""
import json, sys
from pathlib import Path
from make_voice import HERE, ROOT, chunk_wav, ff, pause_after, trimmed

# the hook, the Piltdown reveal and Denny's parents: a cold open, a twist and an emotional beat
LINES = [1, 2, 3, 5, 6, 33, 34, 118, 119, 120]
CANDIDATES = [
    "bulbul:v3/aditya",                         # the channel voice until now (Jad Tak and Decoding Vyapaar)
    "bulbul:v4-flash/ratan_hi_documentary",
    "bulbul:v4-flash/anand_hi_documentary",
    "bulbul:v4-flash/ratan_hi_latenight",
    "bulbul:v4-flash/advait_hi_character",
    "bulbul:v4-flash/anand_hi_news",
    "bulbul:v4-flash/ratan_hi_customer_expressive",
]
PRICE = {"bulbul:v3": 3.0, "bulbul:v4-flash": 2.0}      # rupees per 1,000 characters, pay as you go (Dec 2026)


def parse(c):
    model, rest = c.split("/"); speaker, _, temp = rest.partition("@")
    return {"model": model, "speaker": speaker, "pace": 1.0, "temperature": float(temp or 0.7)}


def main():
    slug = sys.argv[1]; V = ROOT / "channels/jadtak/videos" / slug
    conf = json.loads((HERE / "voice.json").read_text(encoding="utf-8")); P = conf["pauses"]
    lines = json.loads((V / "script.json").read_text(encoding="utf-8"))["lines"]
    cands = [a for a in sys.argv[2:] if "/" in a] or CANDIDATES
    said = [lines[n - 1].get("say", lines[n - 1]["text"]) for n in LINES]; chars = sum(map(len, said))
    cost = sum(chars * PRICE[parse(c)["model"]] / 1000 for c in cands)
    print(f"{len(LINES)} lines, {chars} characters x {len(cands)} candidates: about Rs {cost:.0f} (less for any already cached)")
    if "--dry" in sys.argv: return
    out = V / "voice/audition"; cache = out / "chunks"; cache.mkdir(parents=True, exist_ok=True)
    for c in cands:
        base = parse(c); parts = []
        try:
            for n, text in zip(LINES, said):
                l = lines[n - 1]
                cfg = {**base, "pace": round(base["pace"] * P["pace"].get(l.get("beat", ""), conf["voice"]["pace"]) / conf["voice"]["pace"], 3)}
                parts += [trimmed(chunk_wav(cache, text, cfg)), pause_after(lines, n - 1, P)]
        except SystemExit as e:                       # a speaker the model doesn't have: say so and go on to the next
            print(f"  {c}: {e}"); continue
        lst = cache / "list.txt"; sil = {}
        with lst.open("w", encoding="utf-8") as f:
            for p in parts:
                if isinstance(p, float):
                    if p not in sil:
                        sil[p] = cache / f"sil-{p:.2f}.wav"
                        ff("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{p:.2f}", str(sil[p]))
                    p = sil[p]
                f.write(f"file '{Path(p).as_posix()}'\n")
        name = c.replace("bulbul:", "").replace("/", "-").replace("@", "-t")
        ff("-f", "concat", "-safe", "0", "-i", str(lst), "-ar", "24000", "-ac", "1", "-c:a", "libmp3lame", "-q:a", "2", str(out / f"{name}.mp3"))
        print(" ", out / f"{name}.mp3")


if __name__ == "__main__": main()
