"""Builds script.json from two aligned sources (the pattern of pahad-ki-sardi-100-saal-pehle/build.py):
  script-hinglish-source.txt  what is shown: cards, subtitles, the script the owner reads (Hinglish, Latin script)
  script-voice-source.txt     what the narrator says: the same lines in Devanagari, as Sarvam reads it most reliably
Both have the same lines in the same order. Pictures are new ChatGPT stills (art/frames/<key>.png) from the prompts below.
Real people of the story who lived recently (Kohli, McCarthy, Wangyal) and the public figures of 1964 to 1978 are never given a
face: seen from behind, in silhouette, or hidden by goggles and hoods (visual-direction.md).
Run: python build.py"""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parent
STYLE = ("Create an image. 16:9 cinematic realistic still for a Hindi documentary. Style: realistic film still, 35mm lens, natural light, "
         "shallow depth of field, soft film grain, muted colour grade with deep forest greens, earthy browns and warm cream highlights, "
         "one small warm amber light source. Quiet, respectful, dignified documentary mood. No text, no letters, no logos, no watermark, "
         "no borders, no halo, no glowing effects, no added religious symbols. Scene: ")
# look lines: paste word for word wherever the person or object appears (the same person looks the same in every picture)
KOHLI = ("an Indian naval officer and mountaineer in his thirties, a Sikh with a full dark beard in a dark blue turban and a heavy "
         "olive-green down parka, seen from behind")
KOHLI_OLD = "a very old Sikh man in a white turban and a grey cardigan, seen from behind"
MCCARTHY = "a tall lean American climber in his thirties in a red down jacket and a black wool cap, seen from behind"
WANGYAL = "a Ladakhi climber in his twenties in a dark blue down suit, his face hidden by a wool balaclava and dark snow goggles"
CLIMBERS = "mountaineers of 1965 in bulky down suits, wool balaclavas and dark snow goggles that hide their faces"
SHERPAS = "Sherpa porters of 1965 in thick wool sweaters, quilted jackets and wool caps"
DEVICE = ("a squat dull-grey metal generator the size of a beach ball with short radiating cooling fins, strapped to a wooden "
          "pack frame")
RIDGE = "the steep snow and rock south-west ridge of Nanda Devi"

PICS = {  # key: (what is on screen, prompt body after the style line)
    # cold open: 16 October 1965
    "k01": ("Kohli at advance base in the storm, shouting into a walkie-talkie", KOHLI + ", standing by a large rock at advance base camp in a snowstorm in October 1965, shouting into a bulky walkie-talkie, canvas tents and the white mountain behind, medium shot"),
    "k02": ("The summit of Nanda Devi swallowed by a white blizzard", "the summit of Nanda Devi swallowed by a white blizzard, only the dark edge of the ridge visible through blowing snow, wide shot, menace"),
    "k03": ("Camp Four's tent half buried, two climbers, the generator pack beside them", "a small canvas tent at a high camp on Nanda Devi half buried in a blizzard, " + CLIMBERS + " huddled in its doorway, " + DEVICE + " beside them in the snow, medium wide shot"),
    "k04": ("The finned generator on its pack frame in the snow", DEVICE + ", lying in fresh snow at a high camp, ice crusting its fins, close shot, ominous"),
    "k05": ("A gloved hand holding a 1960s walkie-talkie in the snow", "close view of a bulky 1960s walkie-talkie held in a gloved hand, snow on its casing, its long antenna bent in the wind, close shot"),
    "k06": ("Kohli lowers the radio and looks up at the hidden summit", KOHLI + ", lowering a walkie-talkie and looking up toward the hidden summit in the blowing snow, medium wide shot, a heavy decision"),
    "k07": ("Advance base at dusk in the storm, a lone figure by a rock with a radio", "the advance base camp below Nanda Devi in a snowstorm at dusk, a lone small figure by a rock holding a radio, the mountain lost in cloud above, wide shot, fateful"),
    "k08": ("Climbers rushing down fixed ropes in a blizzard", CLIMBERS + ", descending a steep snow slope fast on fixed ropes in a blizzard, leaning into the wind, wide shot, escape"),
    "k09": ("A bare, wind-scoured ledge high on the mountain, nothing on it", "a bare wind-scoured ledge of ice and rock high on Nanda Devi, nothing on it, fresh snow streaming off the edge, wide shot, emptiness"),
    "k10": ("A Washington cocktail party, 1964", "an elegant Washington cocktail party in 1964, men in dark suits and women in evening dresses, glasses of whisky, cigarette smoke, warm lamplight, wide shot, every face soft and out of focus"),
    "k11": ("A Sherpa's hands cupped around a warm metal capsule", "close view of the weathered hands of a Sherpa porter cupped around a short dull metal capsule, faint vapour rising from it in the cold, snow behind, close shot"),
    "k12": ("Raini today, houses above the Rishiganga gorge", "present-day Raini village in Chamoli, Uttarakhand: stone and slate houses clinging to a steep slope above the Rishiganga gorge, terraced fields, the snow peaks of the Nanda Devi range behind, overcast, wide shot, quiet unease"),
    # Ch 1: the plan
    "k13": ("Indian soldiers of 1962 on a snowy ridge, seen from behind", "Indian soldiers of 1962 in woollen greatcoats on a bleak snowy Himalayan ridge, seen from behind, looking across a misty border valley, wide shot, defeat and cold"),
    "k14": ("A 1964 intelligence office: hands spreading a map of the Himalaya under a lamp", "a dim intelligence office in 1964, a desk lamp over a large relief map of the Himalaya and Tibet with no readable writing, a man's hands in shirt sleeves spreading it flat, close-medium shot, tense"),
    "k15": ("An Air Force general with a drink, seen from behind, talking to a bearded climber", "a stout American Air Force general of the 1960s in dress uniform, seen from behind, holding a cocktail glass and talking with a lean bearded man in a tweed jacket who is also seen from behind, both faces turned away from the camera, at a crowded Washington cocktail party, the guests around them soft and out of focus, warm lamps, medium shot from behind the two men"),
    "k16": ("The mountaineer-photographer with his camera, seen from behind", "a lean bearded American mountaineer and photographer in his thirties in a tweed jacket, seen from behind, holding a camera by a tall window at night, medium shot"),
    "k17": ("The view from Everest's summit deep into Tibet", "the view from the summit of Everest across the Tibetan plateau, endless brown and white ranges fading into haze, a climber's gloved hand in the foreground, wide shot, vast"),
    "k18": ("A government corridor at night, a man in a hat walking to a lit door", "a corridor of a 1960s government building at night, a man in a suit and hat walking toward a lit office door, seen from behind, long shadows, medium wide shot, secretive"),
    "k19": ("A thin antenna on a lone snowy summit above the clouds", "a lone Himalayan summit ridge above the clouds in deep snow, a thin metal antenna mast standing alone in the snow, no people, wide shot, cold blue light"),
    "k20": ("The Voyager probe in deep space", "the Voyager space probe with its large white dish antenna drifting in deep black space, the faint band of the Milky Way behind, wide shot"),
    "k21": ("Kohli at an office window in Delhi, 1965", KOHLI.replace("a heavy olive-green down parka", "a white naval uniform") + ", standing at the window of a government office in Delhi in 1965, a file in his hand, medium shot"),
    "k22": ("Tiny climbers on Everest's summit ridge, 1965", "Indian climbers of 1965 in down suits and goggles on the summit ridge of Everest, tiny figures against a deep blue sky, wide shot, triumph"),
    "k23": ("Kanchenjunga at dawn", "the massive Kanchenjunga massif at dawn, pink light on its snow summits, the Sikkim hills in blue shadow below, wide shot, majestic and forbidding"),
    "k24": ("Climbers dressed as scientists unpacking weather instruments", "American mountaineers of 1965 posing as scientists, unpacking wooden crates of weather instruments and thermometers at a mountain camp, their faces turned away, medium shot"),
    "k25": ("Nanda Devi rising above a ring of snow peaks", "Nanda Devi, the twin-summited Himalayan peak, rising sharp and white above a ring of other snow peaks, clouds at its base, late afternoon light, wide shot, mythic"),
    "k26": ("The Rishiganga gorge into the Nanda Devi Sanctuary, a tiny climber", "the deep gorge of the Rishiganga leading into the Nanda Devi Sanctuary, sheer rock walls and a ring of white peaks, one tiny climber for scale, wide shot, forbidding"),
    "k27": ("A closed file on a desk, a man in a suit walking out", "a 1965 meeting room, a file closed on a desk, a man in a dark suit walking out of the door, seen from behind, an empty chair, medium shot, dismissal"),
    # Ch 2: 16 October 1965
    "k28": ("A helicopter setting climbers down on a high meadow below Nanda Devi", "a small 1960s helicopter setting down on a high snowy meadow below Nanda Devi in September 1965, " + CLIMBERS + " ducking under the rotor wash with crates, wide shot"),
    "k29": ("A sick climber in a tent at a high camp", "inside a small orange canvas tent at a high camp in 1965, a climber lying in a sleeping bag with his gloved hand over his eyes, another holding a metal mug, grey light, medium shot, altitude sickness"),
    "k30": ("Roped climbers on a knife-edge snow ridge", "a narrow knife-edge snow ridge of Nanda Devi with a line of roped climbers far below the summit, sheer drops on both sides, wide shot, danger"),
    "k31": ("Sherpas climbing a snow slope with tall loads", SHERPAS + ", climbing a steep snow slope in single file with tall loads on wooden frames tied with rope, wide shot"),
    "k32": ("Sherpas reaching for a crate of metal capsules", SHERPAS + ", gathered around a small open wooden crate holding seven short metal capsules, two of them reaching for it at once, medium shot, eager"),
    "k33": ("Sherpas asleep in a tent, huddled around the generator", "night inside a canvas tent at a high camp in 1965, " + SHERPAS + " asleep huddled close around a small finned metal generator in the middle, the light of one candle lantern, frost on the tent walls, medium shot, tender and uneasy"),
    "k34": ("A Sherpa holding a capsule to his chest, looking up at the mountain", "a single Sherpa porter of 1965 in a wool cap sitting in the snow outside his tent, holding a short metal capsule against his chest, looking up at the mountain, medium wide shot, innocent"),
    "k35": ("The old Kohli in his Delhi study, seen from behind", KOHLI_OLD + ", sitting in his study in Delhi in the evening, shelves of mountaineering books and a painting of a Himalayan peak on the wall, medium shot, memory"),
    "k36": ("A notebook on a sleeping bag in a tent, lit by a headlamp", "a weathered notebook and a pencil lying on a sleeping bag in a tent lit by a headlamp, frost crystals on the canvas, the page too dark to read, close shot"),
    "k37": ("Climbers and porters along the ridge, tents on a narrow ledge", CLIMBERS + " and " + SHERPAS + ", spread along " + RIDGE + " in October 1965, tents pitched on a narrow ledge, heavy packs, grey sky, wide shot"),
    "k38": ("Wangyal huddled in deep snow near the summit ridge", WANGYAL + ", huddled in deep snow near the summit ridge of Nanda Devi in a blizzard, gripping a rope, medium shot"),
    "k39": ("Climbers wading through thigh-deep snow", CLIMBERS + ", wading through thigh-deep snow on a steep ridge in a blizzard, medium shot, exhaustion"),
    "k40": ("A rope vanishing into a whiteout, a silhouette two metres away", "a fixed rope disappearing into a total whiteout on a Himalayan ridge, a single climber's silhouette barely visible two metres away, medium shot"),
    "k41": ("McCarthy walking into base camp under a heavy pack", MCCARTHY + ", walking into advance base camp under a heavy pack in a snowstorm, medium wide shot"),
    "k42": ("Kohli and McCarthy facing each other in silhouette by a rock", KOHLI.replace(", seen from behind", "") + ", and " + MCCARTHY.replace(", seen from behind", "") + ", facing each other a few steps apart by a rock at base camp in the blowing snow, both dark silhouettes against the white with no faces visible, medium shot, tense"),
    "k43": ("The generator pack resting against a rock", DEVICE + ", the whole pack resting against a rock at a high camp, a coil of rope beside it, medium close shot"),
    "k44": ("Climbers pushing boxes and the generator into a small ice cave", CLIMBERS + ", pushing wooden boxes and " + DEVICE + " into a small ice cave on a narrow ledge at a high camp in a blizzard, medium shot"),
    "k45": ("Metal stakes in the ice, orange nylon rope lashed round the boxes", "close view of metal stakes driven into ice and orange nylon rope lashed tight around wooden boxes inside a small ice cave, snow blowing in, close shot"),
    "k46": ("Nanda Devi's ridge under winter cloud, no tents", "the upper ridge of Nanda Devi under heavy winter cloud, snow plastered over everything, no tents, no people, wide shot, closed"),
    "k47": ("An empty base camp under deep winter snow", "a frozen Himalayan valley below Nanda Devi in deep winter, the peak in cloud, an empty base camp site buried under snow, wide shot, waiting"),
    "k48": ("Climbers going back up the ridge in May under a blue sky", CLIMBERS + ", climbing back up " + RIDGE + " in May 1966 under a clear blue sky, the summit bright above, wide shot, hope"),
    # Ch 3: never found
    "k49": ("A fresh scar where the ledge sheared away", "a fresh scar of bare rock and broken ice where a whole ledge has sheared away from the face of Nanda Devi, a sheer drop below, wide shot, shock"),
    "k50": ("A few scraps of wire in hard snow", "close view of a few short scraps of wire sticking out of hard snow on a high mountain ledge, close shot, loss"),
    "k51": ("A winter avalanche pouring down the face", "a huge winter avalanche pouring down the face of Nanda Devi in a cloud of snow, wide shot, overwhelming power"),
    "k52": ("Deep inside a blue glacier, a crevasse falling into darkness", "deep inside a blue Himalayan glacier, layered ice and a dark crevasse falling away into blackness, wide shot, mystery"),
    "k53": ("Nanda Kot across a valley", "Nanda Kot, a broad snow-capped Himalayan peak with a flat icy shoulder near its summit, seen across a deep valley, clear morning, wide shot"),
    "k54": ("A small station on an ice shelf: generator, antenna, boxes", "a small monitoring station on a flat ice shelf near a Himalayan summit in 1967: a finned metal generator, a short antenna and two metal boxes in the snow, " + CLIMBERS + " finishing the work, wide shot"),
    "k55": ("An antenna tip just poking out of deep snow", "the tip of a short metal antenna just poking out of deep fresh snow on a flat ice shelf, the rest buried, grey sky, close-medium shot, silence"),
    "k56": ("Climbers digging into the snow on the ice shelf", CLIMBERS + ", digging into deep snow with ice axes and shovels on a flat ice shelf near a summit in 1968, medium shot"),
    "k57": ("A dome-shaped cave melted in the snow, the generator in its middle", "a round dome-shaped cave melted inside deep snow, smooth wet walls, and in the middle a finned metal generator with faint steam rising from it, daylight falling through the hole above, medium shot, eerie"),
    "k58": ("Nanda Devi under a starry night sky", "Nanda Devi under a cold night sky full of stars, the peak a pale silhouette, wide shot, a silent secret"),
    "k59": ("A 1978 street protest in Delhi with blank placards", "a crowd of Indian protesters on a Delhi street in 1978, men in kurtas and women in saris holding blank placards and raising fists, dusty light, wide shot, anger"),
    "k60": ("India's Parliament in uproar, 1978, from the back", "the interior of India's Parliament in 1978, rows of members in white kurtas and Gandhi caps on green benches, several standing and shouting, wide shot from the back of the chamber, uproar"),
    "k61": ("An elderly statesman in a Gandhi cap rising to speak, seen from behind", "an elderly Indian statesman in a white Gandhi cap and a white kurta, seen from behind, standing to speak in Parliament in 1978, rows of members facing him, medium shot"),
    "k62": ("The empty Nanda Devi Sanctuary in evening light", "the Nanda Devi Sanctuary in silence, a ring of snow peaks above empty meadows, no people, soft evening light, wide shot, forgotten"),
    # Raini, 2021
    "k63": ("A village woman spreading fertiliser on a terrace above the gorge", "a Garhwali village woman in a shawl, seen from behind, spreading fertiliser by hand on a small terraced field on a steep slope above a river gorge, February morning, wide shot"),
    "k64": ("A giant wedge of rock and ice breaking off a mountainside", "a giant wedge of rock and ice breaking away from a Himalayan mountainside high above a narrow gorge, dust exploding, wide shot"),
    "k65": ("A surge of water, mud and boulders through the Rishiganga gorge", "a roaring surge of grey water, mud, ice and boulders thundering through the narrow Rishiganga gorge, wide shot, terror"),
    "k66": ("Villagers on a hillside shouting and waving toward the valley", "Garhwali villagers on a steep hillside in winter clothes shouting and waving their arms toward the valley below, seen from behind, wide shot, panic"),
    "k67": ("Terraces and riverbank buried in grey mud and boulders", "terraced fields and a riverbank buried under grey mud and boulders after a flash flood in the Rishiganga valley, broken trees, wide shot, grief"),
    "k68": ("A huge crack across a glacier", "a huge crack running across a Himalayan glacier and the rock above it, meltwater streaks, wide shot, fragile"),
    "k69": ("An old farmer on his terrace looking up at the peaks, seen from behind", "an old Garhwali farmer in a woollen jacket and cap, seen from behind, standing on his terrace looking up at the snow peaks above Raini, wide shot, thoughtful"),
    "k70": ("An empty tent at night, a ring pressed in the snow where men slept", "an empty canvas tent at a high camp at night, frost on the walls, a ring pressed into the snow floor where people had slept close together, medium shot, absence"),
    "k71": ("Old load frames and tumplines against a stone wall", "old wooden load frames and woven head straps of Sherpa porters leaning against a stone wall in a Himalayan village, no people, medium shot, forgotten"),
    "k72": ("A red down jacket hanging alone on a hook", "a faded red down jacket hanging alone on a hook in a dim American house, light through a window, medium shot, quiet"),
    "k73": ("Climbing medals and a mountain painting in a quiet hallway, an empty chair", "a glass-fronted chest of climbing medals and a painting of a Himalayan peak in a quiet Delhi hallway in the evening, an empty chair, medium shot, farewell"),
    # the answer and the callback
    "k74": ("The white glacier at the foot of Nanda Devi fading into mist", "the white glacier at the foot of Nanda Devi stretching into mist, no people, wide shot, unanswerable"),
    "k75": ("The Alaknanda roaring through a Garhwal gorge", "the Alaknanda river roaring through a deep Garhwal gorge toward the plains, white water, wide shot, life"),
    "k76": ("A melting glacier snout today, a river pouring out", "the snout of a melting Himalayan glacier today, grey ice cliffs dripping, a river pouring out from beneath it, wide shot"),
    "k77": ("The finned generator half out of melting ice", "a finned metal generator half emerging from melting grey ice on a glacier, water trickling around it, close-medium shot, ominous"),
    "k78": ("A closed government door at dusk, one lit window", "the closed heavy door of a government building at dusk, a single lit window above, no people, medium shot, silence"),
    "k79": ("A villager crouching on a melting glacier, reaching toward a finned object", "a Garhwali villager in a woollen jacket, seen from behind, crouching on a melting glacier and reaching toward a strange finned metal object half buried in the snow, wide shot"),
    "k80": ("A hand on the finned object, the snow melted round it", "close view of a bare weathered hand resting on a finned metal object in the snow, the snow around it melted into a small wet ring, faint vapour rising, close shot"),
}


def rows(path):
    out, chapter = [], None
    for raw in (P / path).read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"): continue
        if raw.startswith("@CH|"): chapter = raw[4:].strip(); continue
        f = [x.strip() for x in raw.split("||")] + [""] * 6
        out.append((chapter, f[:6])); chapter = None
    return out


def split(text, latin):
    # one spoken sentence per line (quotes stay whole)
    if '"' in text: return [text]
    return re.split(r"(?<=[.?!])\s+(?=\S)" if latin else r"(?<=[।?!])\s+(?=\S)", text)


def main():
    show, say = rows("script-hinglish-source.txt"), rows("script-voice-source.txt")
    if len(show) != len(say): raise SystemExit(f"sources out of step: {len(show)} shown lines, {len(say)} spoken lines")
    lines = []
    for n, ((chapter, f), (_, g)) in enumerate(zip(show, say), 1):
        text, kind, asset, facts, beat, extra = f
        l = {"text": text, "kind": kind}
        if chapter: l["chapter"] = chapter
        if kind == "still":
            keys = [k.strip() for k in asset.split("+")]   # "k37 + k38": a long line cuts halfway to a second picture (frame2)
            l["frame"] = f"frames/{keys[0]}"
            l["visual"], l["prompt"] = PICS[keys[0]][0], STYLE + PICS[keys[0]][1]
            if len(keys) > 1:
                l["frame2"] = f"frames/{keys[1]}"
                l["visual2"], l["prompt2"] = PICS[keys[1]][0], STYLE + PICS[keys[1]][1]
        else:
            card = json.loads(asset); l["card"] = card
            pr = card.get("props", {})
            words = (pr.get("text") or pr.get("title") or pr.get("big") or pr.get("word") or " · ".join(pr.get("items", []))
                     or (f"{pr['num']:,} {pr.get('unit', '')} ({pr.get('sub', '')})" if "num" in pr else "")
                     or " → ".join(pr.get("labels", [])) or pr.get("whole") or pr.get("sub")
                     or " · ".join(" ".join(s) for s in (pr.get("left", []), pr.get("right", []))))
            l["visual"] = f"{card['type']} card: {words}"
        if facts: l["facts"] = [x.strip() for x in facts.split(",") if x.strip()]
        if beat: l["beat"] = beat
        for kv in extra.split():
            k, v = kv.split("="); l.setdefault(k, []).append(v)
        a = split(text, True) if kind == "still" else [text]
        b = split(g[0], False) if kind == "still" else [g[0]]
        if len(a) != len(b): raise SystemExit(f"source line {n}: {len(a)} Hinglish sentences but {len(b)} Devanagari ones")
        for i, (pa, pb) in enumerate(zip(a, b)):
            x = dict(l, text=pa, say=pb)
            if i: x.pop("chapter", None); x.pop("opens", None)
            if i < len(a) - 1: x.pop("closes", None); x["cont"] = True   # the line goes on: a short pause, not the beat's
            lines.append(x)
    doc = json.loads((P / "script.json").read_text(encoding="utf-8")) if (P / "script.json").exists() else {}
    doc.update({
        "title": "Nanda Devi par khoya CIA ka nuclear device: 1965 ka mission aur aaj tak ka rahasya",
        "alt_titles": ["60 साल से हिमालय की बर्फ़ में खोया है CIA का न्यूक्लियर डिवाइस",
                       "नंदा देवी पर CIA ने क्या छोड़ा था? 1965 का वो तूफ़ान"],
        "channel": "jadtak", "language": "hi-Latn (Hinglish on screen, Devanagari to the voice)", "band": "short", "target_minutes": 11,
        "question": "Nanda Devi par CIA ka nuclear device kaise kho gaya, aur woh aaj kahan hai?",
        "answer": "16 October 1965 ke barfeele toofan mein, climberon ki jaan bachaane ke liye Kohli ne plutonium se chalne wala generator Camp Four par baandh kar chhodne ka hukm diya, aur May 1966 tak woh poori ledge hi avalanche mein gaayab ho chuki thi. 1967 aur 1968 ki khoj mein bhi woh nahi mila; sabse sambhav yahi hai ki woh apni garmi se glacier mein gehre dhans gaya, aur koi nahi jaanta ki woh theek kahan hai.",
        "gain": "Woh machine bomb ki tarah phat nahi sakti, aur Ganga ke paani ko uska khatra bahut kam hai; asli dar yeh hai ki pighalte glacier ek din use kisi ke haath tak pahuncha sakte hain, abhi bhi garam.",
        "ledger": "nanda-devi-nuclear-device-ledger.md", "references": ["V1", "V2", "V3", "V4"], "end_screen": 20,
        "status": "v5 retention pass (owner asked 18 Dec 2026 for changes from the analytics)",
        "sources": ["J. Gettleman, H. Kumar, A. Chang, P. Robles, How Did the C.I.A. Lose a Nuclear Device?, The New York Times, 13 Dec 2025",
                    "M. S. Kohli, Indian Police Journal, Oct-Dec 2012, and M. S. Kohli and K. Conboy, Spies in the Himalayas, 2002 (both through The Wire, Dec 2025)",
                    "P. McGarr, War on the Rocks, 3 Feb 2026",
                    "MEA weekly briefing, 9 Jan 2026 (Swarajya, 10 Jan 2026)"],
        "lines": lines})
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    used = sorted({l[f].split("/")[1] for l in lines for f in ("frame", "frame2") if l.get(f)})
    (P / "art").mkdir(exist_ok=True)
    (P / "art/frames-prompts.json").write_text(json.dumps({k: STYLE + PICS[k][1] for k in used}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["say"].split()) for l in lines), "spoken words;", len(used), "pictures")


if __name__ == "__main__":
    main()
