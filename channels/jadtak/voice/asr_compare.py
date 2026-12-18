"""Compares what the narrator said with the script, word by word, and writes voice/asr/report.md: every sentence where
the voice dropped, swapped or garbled words, and every long pause inside a sentence.
Input: one or more Whisper passes from asr_check.py (voice/asr/words*.json). Whisper itself skips stretches now and
then, so a word counts as missing only when no pass heard it. Single missing words are listed apart, "check by ear":
Whisper mishears some Hindi words on its own.
  python asr_compare.py <slug> [script.json]   (the script the take was made from; default the video's script.json, its "say" text)"""
import difflib, json, re, sys, unicodedata
from pathlib import Path

V = Path(__file__).resolve().parents[1] / "videos" / sys.argv[1]
lines = json.loads(Path(sys.argv[2] if len(sys.argv) > 2 else V / "script.json").read_text(encoding="utf-8"))["lines"]
passes = sorted((V / "voice/asr").glob("words*.json"))


def norm(w):
    w = unicodedata.normalize("NFC", w).replace("़", "")            # nukta: ज़ = ज
    w = re.sub(r"[^\wऀ-ॿ]", "", w)
    w = re.sub(r"[ािीुूृेैोौंँः्ॉॅ]", "", w)                              # consonant skeletons: Whisper's vowel spellings vary
    return w.lower()


def ratio(a, b): return difflib.SequenceMatcher(None, a, b).ratio()


sw = []
for i, l in enumerate(lines):
    for tok in l.get("say", l["text"]).replace("—", " ").split():
        p = re.findall(r"[,।?!:\"“”]+$", tok)
        if norm(tok): sw.append({"line": i, "tok": tok.strip("\"“”"), "n": norm(tok), "punct": p[0] if p else ""})


def align(f):
    """{script word index: heard word} for one Whisper pass"""
    hw = [{"tok": w["w"].strip(), "n": norm(w["w"]), "s": w["s"], "e": w["e"]}
          for s in json.loads(f.read_text(encoding="utf-8")) for w in s["words"] if norm(w["w"])]
    got = {}
    for tag, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [x["n"] for x in sw], [x["n"] for x in hw], autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(a1 - a0): got[a0 + k] = hw[b0 + k]
        elif tag == "replace":
            for k in range(a0, a1):
                j = max(range(b0, b1), key=lambda j: ratio(sw[k]["n"], hw[j]["n"]))
                if ratio(sw[k]["n"], hw[j]["n"]) >= 0.6: got[k] = hw[j]
    return got, hw


res = [(f.name, *align(f)) for f in passes]
heard_any = set().union(*(set(g) for _, g, _ in res))
name, main, hw = max(res, key=lambda r: len(r[1]))                       # the fullest pass gives times and context
held = next((g for n, g, _ in res if n == "words.json"), main)           # pauses are judged on the take as edited (words.json)


def ts(x): return f"{int(x // 60)}:{x % 60:05.2f}"


rows, ear, pauses = [], [], []
by_line = {}
for k, x in enumerate(sw): by_line.setdefault(x["line"], []).append(k)
for i, ks in by_line.items():
    miss = [k for k in ks if k not in heard_any]
    runs, cur = [], []
    for k in miss:
        if cur and k != cur[-1] + 1: runs.append(cur); cur = []
        cur.append(k)
    if cur: runs.append(cur)
    for r in runs:
        a = next((main[k]["e"] for k in range(r[0] - 1, -1, -1) if k in main), 0)
        b = next((main[k]["s"] for k in range(r[-1] + 1, len(sw)) if k in main), a + 3)
        got = " ".join(h["tok"] for h in hw if h["s"] >= a - 0.01 and h["e"] <= b + 0.01)
        said = " ".join(sw[k]["tok"] for k in r)
        (rows if len(r) >= 2 else ear).append((i + 1, a, said, got or "(nothing)", lines[i].get("say", lines[i]["text"])))
    for k in ks:
        if k + 1 < len(sw) and sw[k + 1]["line"] == i and k in held and k + 1 in held and not sw[k]["punct"]:
            gap = held[k + 1]["s"] - held[k]["e"]
            if gap > 0.55: pauses.append((i + 1, held[k]["e"], f'{sw[k]["tok"]} … {sw[k + 1]["tok"]}', gap))

out = ["# What the voice said vs the script", "",
       f"{len(sw)} script words; passes: " + ", ".join(f"{n} ({len(g)} matched)" for n, g, _ in res) +
       f"; heard in at least one pass: {len(heard_any)}. Times are from {name}.", "",
       "## Sentences with dropped or garbled words (2+ words in a row no pass heard)", "",
       "| line | time | missing | heard there | sentence |", "|---|---|---|---|---|"]
out += [f"| {a} | {ts(t)} | {s} | {h} | {full} |" for a, t, s, h, full in rows]
out += ["", "## Long pauses inside a sentence (over 0.55 s where the script has no punctuation)", "", "| line | time | where | gap |", "|---|---|---|---|"]
out += [f"| {a} | {ts(t)} | {w} | {g:.2f} s |" for a, t, w, g in pauses]
out += ["", "## Single words to check by ear (Whisper may have misheard)", "", "| line | time | script | heard |", "|---|---|---|---|"]
out += [f"| {a} | {ts(t)} | {s} | {h} |" for a, t, s, h, _ in ear]
# where the edit thinks each line starts vs where its first word is actually heard (the take as edited)
tf = V / "voice/narration-held-lines.json"
if tf.exists() and held is not main or (tf.exists() and name == "words.json"):
    T = json.loads(tf.read_text(encoding="utf-8")); off = []
    for i, ks in by_line.items():
        k = next((k for k in ks[:2] if k in held), None)
        if k is None or i >= len(T): continue
        d = held[k]["s"] - T[i]["start"]
        if abs(d) > 0.5: off.append((i + 1, T[i]["start"], d, lines[i].get("say", lines[i]["text"])))
    out += ["", f"## Lines whose timing is off ({len(off)}): the picture change and any planned pause land in the wrong place", "",
            "| line | edit says | off by | sentence |", "|---|---|---|---|"]
    out += [f"| {a} | {ts(t)} | {d:+.1f} s | {x} |" for a, t, d, x in off]
    print(len(off), "lines with timing off by more than 0.5 s")
(V / "voice/asr/report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len({r[0] for r in rows}), "sentences with dropped/garbled words;", len(pauses), "pauses inside sentences;", len(ear), "single words to check")
