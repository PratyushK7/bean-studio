"""Builds script.json from two aligned sources (the pattern of neem-karoli-baba-hanuman-ansh/build_v7.py):
  script-hinglish-source.txt  what is shown: cards, subtitles, the script the owner reads (Hinglish, Latin script)
  script-voice-source.txt     what the narrator says: the same lines in Devanagari, as Sarvam reads it most reliably
Both have the same lines in the same order. Pictures are new ChatGPT stills (art/frames/<key>.png) from the prompts below.
Run: python build.py"""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parent
STYLE = ("Create an image. 16:9 cinematic realistic still for a Hindi documentary. Style: realistic film still, 35mm lens, natural light, "
         "shallow depth of field, soft film grain, muted colour grade with deep forest greens, earthy browns and warm cream highlights, "
         "one small warm amber light source. Quiet, respectful, dignified documentary mood. No text, no letters, no logos, no watermark, "
         "no borders, no halo, no glowing effects, no added religious symbols. Scene: ")
HOUSE = "a traditional two-storey Kumaon hill house with thick dry-stone walls, a grey slate roof and a carved wooden verandah along the upper floor"
BHOTIA = "a Bhotia trader of the Kumaon Himalaya in a long coarse grey-brown woollen coat, woollen trousers and a woollen cap"

PICS = {  # key: (what is on screen, prompt body after the style line)
    "p01": ("A Kumaon hill village at night in falling snow, slate roofs white, one window lit",
            "a small Kumaon hill village at night in deep winter around 1910, " + HOUSE.replace("a traditional", "traditional").replace("house", "houses") + ", fresh snow on the roofs, snow falling, one small window glowing amber, dark oak and deodar forest behind, wide shot, cold and silent"),
    "p02": ("The upper room at night: a family asleep under thick woollen blankets by a small ember hearth",
            "the upper floor room of " + HOUSE + " at night around 1910, a hill family asleep close together under thick dark coarse woollen blankets on a wooden plank floor, a small clay hearth with glowing oak embers, low wooden ceiling beams, medium wide shot, warm and still"),
    "p03": ("The goth below: hill cows and a bullock lying on straw, breath in the cold air, light between the planks above",
            "the low dark stone ground-floor cattle room of a Kumaon hill house at night, two small hill cows and a bullock lying on straw, their breath visible in the cold air, rough wooden ceiling planks above them with a thin line of amber light from the family room showing between the planks, medium shot, intimate and quiet"),
    "p04": ("Hill women cutting autumn grass with sickles on steep terraces, bundles beside them",
            "Kumaoni hill women in long full skirts, blouses and head scarves cutting golden autumn grass with sickles on steep terraced slopes in October around 1920, tied bundles of grass beside them, snow peaks faint in the distance, wide shot, clear autumn light"),
    "p05": ("Bundles of dry grass stacked in the forks of trees beside a stone house; straw wound round a tall pole",
            "large bundles of dried grass and straw stacked high in the forks of bare trees beside a Kumaon village stone house in early winter, and a tall wooden pole with straw wound thickly around it, late afternoon light, medium wide shot"),
    "p06": ("A high Himalayan valley buried in snow, a small stone village half under it",
            "a remote high Himalayan valley completely buried under deep snow in winter, a small stone village with flat roofs half buried, no paths visible, heavy grey sky, wide shot, isolated and silent"),
    "p07": ("A two-storey Kumaon stone house: slate roof, long wooden verandah upstairs, a low dark cattle doorway below",
            HOUSE + " around 1920, a low dark doorway to the cattle room at ground level, an outside stone staircase to the upper floor, a paved courtyard, oak trees, clear winter morning light, medium wide shot"),
    "p09": ("A Bhotia trader walking behind pack sheep and goats, spinning wool on a hand spindle as he walks",
            BHOTIA + " around 1910, walking on a mountain path behind a line of pack sheep and goats carrying small twin saddle bags, spinning wool on a hand spindle as he walks, high mountains behind, medium shot, steady rhythm"),
    "p10": ("A Bhotia man weaving a thick woollen blanket at a simple loom beside a mountain camp",
            BHOTIA + " sitting at a simple wooden loom outside a small tent on a mountain meadow in the late morning around 1910, weaving a thick grey-brown woollen blanket, pack sheep resting nearby, medium shot, absorbed in work"),
    "p11": ("Bhotia women and a girl spinning and weaving wool on the verandah of a stone house",
            "Bhotia women and a young girl of the Kumaon Himalaya spinning and weaving wool on the verandah of a stone house in a high village around 1910, skeins of wool, a half-finished blanket on a loom, soft daylight, medium shot"),
    "p12": ("A hill man's shoulder wrapped in a coarse woollen blanket fastened with a large brass pin",
            "close-up of a hill man's shoulder wrapped in a thick coarse woollen blanket fastened with a large brass pin, Kumaon Himalaya around 1910, his face out of frame, snow on the ground behind, natural light, close shot"),
    "p13": ("A plain hill meal: dark finger-millet rotis and thick dal on a brass plate beside an ember hearth",
            "a simple meal on a brass plate in a Kumaon hill kitchen around 1920, dark brown finger millet rotis, a bowl of thick dark lentil soup, a little ghee, beside a clay hearth with glowing embers, close shot, warm"),
    "p14": ("Thin pumpkin slices drying in the winter sun on a stone roof, a woman's hands arranging them",
            "thin slices of pumpkin laid out to dry in the winter sun on a flat slate roof in a Kumaon village around 1920, a woman's hands arranging them, snow peaks far behind, medium close shot, bright and crisp"),
    "p15": ("Hands lowering grain wrapped in pale birch bark into a pit in the earth",
            "hands lowering a bundle of grain wrapped in pale papery birch bark into a pit dug in the earth beside a stone house in a high Himalayan village, close shot, practical, soft daylight"),
    "p16": ("A torch of resinous pine wood burning at night outside a hill house doorway, snowy steps lit",
            "a burning torch of resin-rich pine wood held up at night outside a hill house doorway, lighting snowy stone steps, the holder's face out of frame, close shot, flickering amber light"),
    "p17": ("A family close around a big glowing oak log on an open hearth on a winter evening",
            "an open hearth with a large glowing oak log in a Kumaon stone house on a winter evening around 1920, a hill family sitting close around it, faces softly lit by the fire, a copper water pot, medium shot, warm"),
    "p18": ("A high stone village at the start of winter, doors shut, the last family leading loaded animals down the path",
            "a high Himalayan village of stone houses at the start of winter around 1910, doors closed and shuttered, the last family leading loaded sheep and goats down the path out of the village, first snow on the slopes above, wide shot, quiet farewell"),
    "p19": ("A big winter camp of Bhotia families by a wide river in a lower valley, tents, sheep and smoke",
            "a large winter camp of Bhotia families beside a wide river in a lower Himalayan valley around 1905, many tents and low stone shelters, sheep and goats, smoke rising from cooking fires, women and children, wide shot"),
    "p20": ("Families walking down a steep mountain road in November, women carrying heavy loads, cattle behind",
            "a long line of Kumaoni hill families walking down a steep mountain road in early November around 1905, men walking ahead, women carrying heavy loads of household goods on their backs, children, cattle following, wide shot, morning light, determined"),
    "p21": ("The Bhabar at the foot of the hills: branch-and-thatch shelters, cattle on green grass, hills behind",
            "the flat forested Bhabar plain at the foot of the Kumaon hills in winter around 1905, temporary shelters of tree branches roofed with thatch and leaves, cattle grazing on green grass, smoke from cooking fires, the blue hills rising behind, wide shot, warm sun"),
    "p22": ("A foothill winter market: salt, jaggery, iron tools and cotton cloth on traders' stalls",
            "a winter market in the foothills around 1910, hill men in woollens buying salt from sacks, lumps of jaggery, iron tools and bolts of cotton cloth at traders' stalls, medium wide shot, busy"),
    "p23": ("A Himalayan black bear walking through dry winter forest at the foot of the hills",
            "a Himalayan black bear walking through dry sal forest at the foot of the hills in winter, wide shot, natural light"),
    "p24": ("The Uttarayani fair at Bageshwar on a winter morning: crowds, stalls, ponies, the river confluence, an old temple",
            "a large winter fair at Bageshwar on the stony banks where two rivers meet in January around 1910, crowds of hill people in woollens, stalls, ponies, sheep and goats, an old stone temple, wide shot, bright winter morning"),
    "p25": ("A Bhotia trader's goods at the fair: yak tails, furs, wooden bowls, a pony behind",
            "a Bhotia trader's display at a hill fair around 1910, white yak tails, furs, turned wooden bowls laid on a blanket, a pony tied behind, medium close shot"),
    "p26": ("Village children with necklaces of little fried sweets calling crows on a winter morning",
            "Kumaoni village children around 1920 wearing necklaces strung with small fried sweets, calling to crows on a slate roof at sunrise on a winter morning, medium shot, joyful"),
    "p27": ("A great crowd of hill men gathered on the river bank at the confluence in 1921, a flag in front",
            "a huge crowd of Kumaoni hill men in woollen coats and caps gathered on the stony river bank where two rivers meet at Bageshwar on a winter day in 1921, a plain flag carried in front, an old stone temple behind, wide shot, solemn determination"),
    "p28": ("Cloth-bound registers falling from men's hands into a cold mountain river",
            "bundles of cloth-bound ledger registers falling into a cold clear mountain river from the hands of village headmen standing on the stony bank, close shot, splash, winter light"),
    "p29": ("A hill villager carrying an official's heavy trunk up a mountain path, a rope across his forehead",
            "a Kumaoni hill villager carrying a heavy travelling trunk on his back up a steep mountain path around 1915, a rope strap across his forehead, an Englishman's pony and servant ahead on the path, medium shot, strain"),
    "p30": ("A peach tree in pink blossom beside a stone house in March; an empty grain basket at the door",
            "a peach tree in pink blossom beside a Kumaon stone house in March, an empty woven grain basket upturned at the doorway, thin late winter light, wide shot, quiet unease"),
    "p31": ("An empty Kumaon village today: old stone houses, broken doors, weeds, the dark doorway of a goth",
            "an abandoned Kumaon hill village in the present day, old two-storey stone houses with slate roofs, wooden doors broken, weeds and young trees growing through the courtyards, the dark low doorway of a ground-floor cattle room, no people, overcast light, wide shot, melancholy"),
    "p32": ("Families and cattle climbing back up a mountain path in spring, red rhododendron in bloom",
            "Kumaoni hill families with their cattle and loads walking back up a mountain path in spring around 1905, red rhododendron trees in bloom, wide shot, hopeful morning light"),
    "p33": ("An old man alone in an emptied hill village in winter, guarding the shut houses",
            "a frail old Kumaoni man wrapped in a coarse woollen blanket sitting alone on the stone steps of a shut two-storey stone house in an emptied lower-hill village in the dry winter around 1901, every other door closed, no smoke from any roof, bare trees, pale winter sun, wide shot, deep loneliness"),
    "p34": ("Dry hill terraces under a heavy overcast sky, bare brown soil where wheat should be",
            "steep Kumaon hill terraces in early winter under a heavy grey overcast sky, the soil dry and bare where the wheat should have come up, a hill farmer standing at the edge of his field looking up at the clouds, his face turned away, wide shot, anxious stillness"),
    "p35": ("Thin green wheat shoots breaking through damp soil on a hill terrace after snow",
            "close view of thin green wheat shoots breaking through dark damp soil on a Kumaon hill terrace after a light snowfall, patches of melting snow between the rows, soft winter morning light, close shot, fragile hope"),
    "p36": ("Sacks of grain stacked at a foothill depot, hill men queuing with papers in the heat",
            "sacks of grain stacked under a tin-roofed shed at a dusty market town at the foot of the Kumaon hills in spring 1908, tired hill men in worn woollens queuing with folded papers in their hands, hazy heat, medium wide shot, weary"),
    "p37": ("A census clerk with a ledger counting a hill family outside their stone house",
            "an Indian census clerk in a dark coat and cap writing in a large ledger while a Kumaoni hill family stands outside their two-storey stone house with a slate roof in the autumn of 1900, the father giving names, children beside him, terraced fields behind, medium wide shot, matter of fact"),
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
            l["frame"] = f"frames/{asset}"
            l["visual"], l["prompt"] = PICS[asset][0], STYLE + PICS[asset][1]
        else:
            card = json.loads(asset); l["card"] = card
            pr = card.get("props", {})
            words = pr.get("text") or pr.get("title") or pr.get("big") or pr.get("word") or " · ".join(pr.get("items", [])) or "map"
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
        "title": "100 saal pehle pahadon mein log bina razai aur heater ke sardi kaise kaatte the?",
        "alt_titles": ["100 साल पहले पहाड़ों में लोग बिना रजाई-हीटर के सर्दी कैसे काटते थे?",
                       "जब सर्दी में पूरे गाँव ख़ाली हो जाते थे: 100 साल पहले का पहाड़"],
        "channel": "jadtak", "language": "hi-Latn (Hinglish on screen, Devanagari to the voice)", "band": "short", "target_minutes": 11,
        "question": "100 saal pehle pahadon mein log bina razai aur heater ke sardi kaise kaatte the?",
        "answer": "Kumaon aur Garhwal ke log October se taiyari karte, jaanwaron ke upar wali manzil mein rehte, Bhotiyon ki buni oon odhte aur mandua, daal aur sukhaye kaddu par jeete. Jahan barf jeet jaati, wahan ke gaon November mein khaali ho jaate, aur bahut se parivaar sardi neeche Bhabar mein bitaate.",
        "gain": "Pahad ka sabse bada jugaad sardi se ladna nahi, uske raaste se hat jaana tha.",
        "ledger": "pahad-ki-sardi-100-saal-pehle-ledger.md", "references": ["V1", "V2", "V3", "V4"], "end_screen": 20,
        "status": "v2 draft for the owner's approval (8 Dec 2026; v1 in script.v1.json)",
        "sources": ["H. G. Walton, Almora: A Gazetteer, 1911", "H. G. Walton, British Garhwal: A Gazetteer, 1910",
                    "E. T. Atkinson, The Himalayan Districts of the North-Western Provinces, vols II and III, 1884 and 1886",
                    "G. W. Traill, Statistical Sketch of Kumaon, 1828", "E. S. Oakley, Holy Himalaya, 1905",
                    "C. A. Sherring, Western Tibet and the British Borderland, 1906",
                    "Coolie-Begar movement (Wikipedia, citing S. Pathak 1991 and Tribune, Amar Ujala, Dainik Jagran)",
                    "Ghughutiya Festival (Wikipedia; Outlook Traveller)", "PTI, 734 villages depopulated, 9 Dec 2018"],
        "lines": lines})
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    used = sorted({l["frame"].split("/")[1] for l in lines if l.get("frame")})
    (P / "art").mkdir(exist_ok=True)
    (P / "art/frames-prompts.json").write_text(json.dumps({k: STYLE + PICS[k][1] for k in used}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["say"].split()) for l in lines), "spoken words;", len(used), "pictures")


if __name__ == "__main__":
    main()
