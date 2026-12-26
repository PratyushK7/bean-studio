"""Builds script.json from two aligned sources (the pattern of tibet-ek-desh-kaise-gayab-hua/build.py):
  script-hinglish-source.txt  what is shown: cards, subtitles, the script the owner reads (Hinglish, Latin script)
  script-voice-source.txt     what the narrator says: the same lines in Devanagari
Both have the same lines in the same order. Pictures are new ChatGPT stills (art/frames/<key>.png) from the prompts below.
v1 drafted 23 Dec 2026 for the owner: how humans came to be, told through the finds that changed the answer.
Living scientists (Johanson, Paabo, Berger, Pappu, Brown) are never shown by face: backs, hands, far away. Dart, Keith,
Dawson and Mary Leakey died long ago but are also shown from behind or by their hands, so no invented face stands for a real one.
Run: python build.py"""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parent
STYLE = ("Create an image. 16:9 cinematic realistic still for a Hindi science and history documentary. Style: realistic film still, "
         "35mm lens, natural light, shallow depth of field, soft film grain, colour grade of warm ochre earth, dry savanna gold, "
         "volcanic ash grey and deep shadow, with cool blue-green for laboratory and museum scenes. Dignified documentary mood. "
         "No text, no letters, no readable writing, no logos, no watermark, no borders, no halo, no glowing effects, no gore, "
         "no blood, no visible wounds. Scene: ")
# look lines: paste word for word wherever the subject appears (the same subject looks the same in every picture)
LUCY = ("a small upright-walking early human ancestor female, Australopithecus afarensis, about 1.1 metres tall, covered in short "
        "dark brown hair, ape-like face with a low forehead and a projecting jaw, long arms, walking on two legs")
TAUNG = ("a small Australopithecus child of about three or four, covered in short dark hair, ape-like face with round eyes and a "
         "short muzzle")
ERECTUS = ("a tall lean Homo erectus man with dark skin, a heavy brow ridge, a low sloping forehead, a wide nose, long legs, wearing "
           "nothing but a hide wrap at the waist")
NEAN = ("a stocky Neanderthal man with a heavy brow ridge, a large broad nose, a long low skull, a thick reddish-brown beard, "
        "wearing fur hides")
DENNY = ("a thirteen-year-old prehistoric girl in fur and hide clothing, long dark tangled hair, seen from behind or in profile "
         "in shadow, face not clearly visible")
SAPIENS = ("a small band of early modern humans with dark skin, slim builds, short tightly curled hair, carrying spears, "
           "infants and bundles")
DART = "a man in a 1920s three-piece suit with rolled-up sleeves, seen from behind or only his hands, face not visible"
LAB = "a modern clean-room ancient-DNA laboratory with white suits, face masks and hoods, blue-white light"

PICS = {  # key: (what is on screen, prompt body after the style line)
    "h01": ("Four kinds of humans in four landscapes, dusk", "a wide panorama split by nature into four landscapes at dusk: a snowy European valley, a Siberian cave mouth, a tropical island forest and a dry African savanna, a small distant human figure standing in each, all looking toward the same setting sun, extreme wide shot"),
    "h02": ("A lone human silhouette on a ridge at dawn", "a lone human silhouette standing on a rocky ridge at dawn looking over a vast empty valley, mist below, extreme wide shot"),
    "h03": ("A wrist with veins, a DNA model in soft light beyond", "close shot of the inside of a human wrist and forearm with visible veins, an out-of-focus model of a DNA double helix in soft light behind, warm skin tones"),
    "h04": ("A fossil skull on dark cloth under a single lamp", "an ancient fossilised human skull resting on dark cloth under a single warm lamp in a dark room, dust in the beam, close medium shot"),
    "h05": ("A skull and jaw on a velvet stand in a 1912 museum", "a brown-stained fossil skull fragment and an ape-like jaw mounted together on a velvet stand in a glass case in an Edwardian museum hall, gaslight reflections, medium shot"),
    "h06": ("A large eagle's shadow over African woodland", "the shadow of a huge eagle with outstretched wings passing over sunlit dry African woodland and rocky ground, the bird itself high in the bright sky, wide shot"),
    "h07": ("The Narmada river at dawn", "the wide Narmada river in central India at dawn, sandy and stony banks, a lone fisherman's boat far away, mist, wide shot"),
    "h08": ("Clay lamps and palm-leaf manuscripts by a river at dusk", "rows of small clay oil lamps burning on stone steps by a river at dusk, old palm-leaf manuscripts tied with string on a cloth beside them, warm light, medium shot"),
    "h09": ("An excavation trench with a bone and stone tools", "a deep archaeological excavation trench showing coloured layers of earth, a fossil bone and a few stone hand axes half exposed in the lowest layer, brushes and a trowel at the edge, raking light, medium shot"),
    "h10": ("A chimpanzee sitting thoughtfully in a forest", "an adult chimpanzee sitting on a fallen log in a dappled African forest looking thoughtfully into the distance, medium shot"),
    "h11": ("A fossil skull half buried in Sahara sand", "a dark fossilised ape-like skull half buried in wind-rippled Sahara desert sand in northern Chad, low sun, long shadows, close shot"),
    "h12": ("A mother holding a newborn in a dry Sahel village", "a mother in a bright wrapped cloth holding a newborn baby at the door of a mud-walled hut in a dry Sahel village, cracked earth, hot white sky, seen from the side, medium shot"),
    "h13": ("A Victorian study, a hand writing with a quill", "a Victorian study in the 1870s, a hand with a quill pen writing in a large open notebook on a desk, a globe, specimen jars and books, the writing blurred and unreadable, window light, close medium shot"),
    "h14": ("An Edwardian learned society hall, men in frock coats", "a crowded Edwardian lecture hall of a learned society in London in 1912, men in dark frock coats seen from behind watching a speaker beside a covered display case, gaslight, wide shot"),
    "h15": ("A gravel pit beside an English country lane, 1912", "a shallow gravel pit beside a hedged English country lane in Sussex in 1912, wooden sieves, spades and a wheelbarrow, grey summer light, wide shot"),
    "h16": ("A man in a tweed suit kneeling in a gravel pit, from behind", "a man in a tweed suit and a bowler hat kneeling in a gravel pit seen from behind, holding a brown bone fragment up to the light, a workman with a spade nearby, medium shot"),
    "h17": ("Workmen breaking a round brown lump with a spade", "two English labourers of 1912 in flat caps in a gravel pit, one bringing down a spade on a round brown lump of rock, chips flying, seen from the side, medium shot"),
    "h18": ("A big rounded skull with a jutting ape jaw", "a reconstructed fossil skull with a large rounded human-like braincase joined to a heavy jutting ape-like jaw, on a wooden museum workbench with callipers, close shot"),
    "h19": ("A world map on a museum table, a magnifier on Europe", "an old map of the world spread on a museum table with a magnifying glass resting on Europe, the hands and sleeves of gentlemen in dark coats around it, no readable writing, close shot"),
    "h20": ("A dynamite blast in a limestone quarry, 1924", "a dynamite blast throwing up rock and white dust in a limestone quarry in the South African highveld in 1924, workers sheltering behind rocks in the foreground, wide shot"),
    "h21": ("Two wooden crates of rocks at a house porch", "two rough wooden crates full of rock lumps standing on the stone porch of a 1920s house in Johannesburg, a delivery cart in the street, afternoon light, medium shot"),
    "h22": ("A man in a wedding suit opening a crate, from behind", DART + ", in a formal wedding suit with a white collar, leaning over an open wooden crate of rocks in a garden behind a house, wedding guests and a decorated table blurred in the distance, medium shot"),
    "h23": ("A fossil brain cast in a man's hands", "close shot of a man's hands in rolled shirt sleeves holding a pale stone fossil shaped like the cast of a small brain with fine folds on its surface, lamplight"),
    "h24": ("A knitting needle scraping rock from a fossil face", "extreme close shot of a sharpened steel knitting needle scraping hard grey rock from a small fossil face emerging from the stone, a man's fingers, a desk lamp, dust"),
    "h25": ("A small child ancestor walking upright", TAUNG + ", walking upright on two legs through dry grass at the edge of a woodland, morning light, medium wide shot"),
    "h26": ("A journal and three old men's hands at a club table", "a London gentlemen's club table with an open scientific journal, a cup of tea, and the hands of three elderly men in dark suits, the page blurred and unreadable, medium close shot"),
    "h27": ("A small fossil skull beside a chimpanzee skull", "a small fossil child skull placed beside a chimpanzee skull on a dusty museum shelf, a hand pointing between them, close shot"),
    "h28": ("A small fossil skull left in a dusty office corner", "a small fossil skull of a child left on top of a stack of papers in the corner of a dim university office, dust, a slant of afternoon light, medium shot"),
    "h29": ("Scientists in white coats testing a bone, 1953", "three scientists in white coats in a 1953 laboratory seen from behind, one drilling a small sample from a brown bone fragment, glass bottles and a microscope, medium shot"),
    "h30": ("A brown jaw under a microscope lamp", "close shot of a brown-stained ape jaw with teeth under a microscope lamp on a laboratory bench, a drilled hole showing pale white bone inside"),
    "h31": ("File marks on a tooth under a magnifier", "extreme close shot through a magnifying lens of a brown tooth with fine straight file scratches on its flat chewing surface"),
    "h32": ("A magnifier over a small fossil skull's eye sockets", "close shot of a gloved hand holding a magnifying glass over the eye sockets of a small fossil child's skull on a black cloth, cool light"),
    "h33": ("A crowned eagle on a branch", "an African crowned eagle perched on a high branch, crest raised, huge talons gripping the bark, fierce eyes, forest background, close medium shot"),
    "h34": ("An eagle flying to a cliff nest", "an African crowned eagle in flight toward a nest of sticks on a rocky cliff above dry woodland, late afternoon, wide shot"),
    "h35": ("Footprints leading across the savanna at dusk", "the dry African savanna at dusk with a lone acacia tree, a faint line of footprints in the dust leading toward the horizon, wide shot"),
    "h36": ("A dry hot gully in the Ethiopian badlands", "a dry eroded gully in the badlands of Hadar, Ethiopia, under harsh midday sun, grey and tan slopes, heat haze, wide shot"),
    "h37": ("Two men in field hats walking into the badlands, from behind", "two men in 1970s field clothes and wide-brimmed hats seen from behind walking into dry eroded badlands with a canvas bag and a map case, heat haze, wide shot"),
    "h38": ("A small fossil arm bone on a dusty slope", "a small brown fossil arm bone lying exposed on a dusty grey slope, pebbles around it, a shadow of a man in a hat falling across the ground, close shot"),
    "h39": ("A desert camp at night, a tape recorder by a lamp", "a 1970s field camp in the Ethiopian desert at night, canvas tents, a portable cassette tape recorder on a folding table beside a kerosene lamp, people's silhouettes laughing around a fire in the background, medium shot"),
    "h40": ("Lucy at the edge of a woodland", LUCY + ", standing at the edge of a grassy woodland by a river, looking back over her shoulder, morning light, medium wide shot"),
    "h41": ("Lucy walking upright across a grassy plain", LUCY + ", walking upright across a grassy plain among scattered trees, mid-stride, seen from the side, wide shot"),
    "h42": ("Scientists walking back to camp at sunset", "a few field scientists in 1970s khaki walking back to a tented camp across the Tanzanian savanna at sunset, one mid-throw of a dry round ball of elephant dung toward another, playful, seen from a distance, wide shot"),
    "h43": ("A man fallen on grey rock beside animal tracks", "a man in khaki lying sprawled on a flat grey rock surface seen from behind, only his back, shoulder and hands visible, his face hidden, small animal hoof prints pressed into the stone just beyond his hands, evening light, close medium shot"),
    "h44": ("Raindrop pits and tracks in grey volcanic ash", "extreme close shot of a grey volcanic ash surface pitted with tiny raindrop marks and crossed by small bird and antelope prints, raking light"),
    "h45": ("A trail of ancient footprints at an excavation", "a long trail of ancient human-like footprints pressed into a flat grey volcanic stone surface at an excavation, measuring tapes and brushes beside them, raking evening light, wide shot"),
    "h46": ("Rough stone tools on red earth", "a few rough fist-sized stone cores and flakes lying on red earth in Kenya, a fossil hand bone beside them, close shot"),
    "h47": ("Homo erectus carrying a burning branch at night", ERECTUS + ", carrying a burning branch across dark savanna at night, sparks trailing, others behind him, medium wide shot"),
    "h48": ("A boy's skeleton uncovered by a lake shore", "the dark fossil skeleton of a boy being carefully uncovered on a dry riverbank near Lake Turkana, Kenya, by kneeling excavators seen from behind with brushes, harsh sun, wide shot"),
    "h49": ("Homo erectus walking out toward distant hills", ERECTUS + ", leading a small group carrying stone tools across a dry plain toward distant blue hills, seen from behind, extreme wide shot"),
    "h50": ("An excavation below a medieval ruin in Georgia", "an excavation site below the ruins of a medieval stone town on a green hill in Dmanisi, Georgia, white tents and grid lines in the earth, wide shot"),
    "h51": ("A toothless fossil skull and jaw", "a fossil skull and jaw of an old individual with all but one tooth missing and the tooth sockets smoothed over, on a black cloth, close shot"),
    "h52": ("An old Homo erectus man hunched in cold wind", ERECTUS + ", but old and thin with white stubble, sitting hunched against rocks in a cold windy valley, wrapped in a hide, medium shot"),
    "h53": ("A young Homo erectus handing soft food to an old one", ERECTUS + ", young and strong, kneeling to hand pounded soft food on a flat stone to a thin old man of his group wrapped in a hide, cold grey light, medium close shot"),
    "h54": ("Early humans looking down into a green Indian valley", ERECTUS + ", with a small group standing on a ridge looking down into a lush green river valley of the Indian subcontinent, monsoon clouds, extreme wide shot"),
    "h55": ("A Victorian geologist digging near Chennai, 1863", "a Victorian British geologist in a white sun helmet seen from behind digging with Tamil labourers in a laterite gravel bed beside a village field near Chennai in 1863, palm trees, wide shot"),
    "h56": ("Stone hand axes in a museum drawer", "a wooden museum drawer of old stone hand axes and cleavers with faded paper labels whose writing is blurred, dim light, close shot"),
    "h57": ("Early humans shaping hand axes by a South Indian river", ERECTUS + ", sitting by a shallow river in South India striking a quartzite hand axe into shape with a round hammer stone, flakes on the ground, palm trees, medium shot"),
    "h58": ("An empty Narmada riverbank at dusk", "an empty sandy riverbank of the Narmada at dusk, stones and pebbles scattered, footprints of cattle, wide shot"),
    "h59": ("A fossil skull cap on river silt among fossil bones", "a brown fossil human skull cap lying on the surface of river silt among fossil animal bones on the bank of the Narmada, a geologist's hammer and notebook beside it, close shot"),
    "h60": ("A fossil skull cap in an Indian museum case", "a brown fossil human skull cap on a simple stand in a quiet Indian museum case, soft light, close shot"),
    "h61": ("Callipers against a skull cap", "two hands holding steel callipers against a brown fossil human skull cap on a laboratory bench, close shot"),
    "h62": ("Mist over the Narmada at dawn", "mist rising over the Narmada river at dawn, a lone wooden boat, wide shot"),
    "h63": ("A museum diorama of early humans by an East African lake", "a museum diorama of early modern humans by a lake in East Africa behind glass, visitors' reflections faint in the glass, medium shot"),
    "h64": ("A miner holding a skull from a cave wall, Morocco 1961", "a Moroccan miner in 1961 work clothes holding a fossil skull just pulled from the wall of a cave in a barite mine, lamplight, another man in a jacket watching, medium shot"),
    "h65": ("Early modern humans walking along a sea coast", SAPIENS + ", walking along a rocky sea coast at sunrise in single file, waves, seen from behind, extreme wide shot"),
    "h66": ("A colossal volcanic eruption over a tropical island", "a colossal volcanic eruption seen from far away over a tropical island, a vast column of ash rising into the stratosphere, lightning in the cloud, the sea in the foreground, extreme wide shot"),
    "h67": ("A sky darkened by ash over a forest", "a tropical forest under a sky darkened by a huge brown ash cloud, a dim orange sun, wide shot"),
    "h68": ("A grey ash-covered landscape, a dead tree", "a landscape blanketed in grey volcanic ash, a dead tree, a pale sun, silence, wide shot"),
    "h69": ("An excavation wall with a white ash layer and tools", "no people, nobody in frame: an archaeological excavation wall in Andhra Pradesh showing a thick white volcanic ash layer between brown soil layers, small stone tools marked with plain tags above and below it, raking light, medium shot"),
    "h70": ("Early humans meeting Neanderthals at a forest edge", SAPIENS + ", meeting a group of stocky fur-clad Neanderthals at the edge of a pine forest at dusk, both groups wary, seen from a distance, wide shot"),
    "h71": ("A limestone quarry in a German valley, 1856", "a limestone quarry cutting into the cliffs of a wooded river valley in Germany in 1856, two labourers with picks at a small cave mouth, wide shot"),
    "h72": ("Workers shovelling mud and bones down a slope", "two 19th-century labourers shovelling mud and loose bones out of a cave mouth and down a steep slope into the valley, medium shot"),
    "h73": ("A teacher's hands holding a thick skullcap to the light", "close shot of an older man's hands in a black frock coat holding a thick fossil skullcap with a heavy brow ridge up to window light in a cluttered study"),
    "h74": ("An 1856 newspaper on a desk", "an 1856 German newspaper folded on a wooden desk beside a candle and spectacles, the printing blurred and unreadable, close shot"),
    "h75": ("Neanderthals around a fire in an ice age valley", NEAN + ", sitting with his group around a fire at a rock shelter in a snowy ice age valley, knapping a stone tool, medium wide shot"),
    "h76": ("Gloved hands with a tiny bone in a DNA lab", "close shot of gloved hands in " + LAB + " holding a small ancient bone fragment over a sterile tray with a tiny drill"),
    "h77": ("A Neanderthal and a modern human mother with a baby", NEAN + ", sitting beside a slim early modern human woman holding a baby at a fire in a cave, seen at a distance, warm firelight, medium wide shot"),
    "h78": ("Denisova Cave in the Altai mountains", "the mouth of Denisova Cave in a limestone cliff above a river valley in the Altai mountains of Siberia, birch trees, autumn, wide shot"),
    "h79": ("A tiny finger bone in a sample tube", "extreme close shot of a tiny fossil finger bone fragment in a clear sample tube held in gloved fingers, " + LAB),
    "h80": ("A girl's silhouette at a cave mouth in snow", DENNY + ", standing at a cave mouth looking out at a snowy Siberian valley, wide shot"),
    "h81": ("Thousands of bone fragments spilled from sample bags", "thousands of small grey bone fragments spilled from plastic sample bags onto a laboratory table, close shot"),
    "h82": ("A student's gloved hands sorting fragments", "a young woman's hands in gloves sorting tiny bone fragments one by one into a numbered tray at a laboratory bench, a laptop glow, face out of frame, close shot"),
    "h83": ("Denny between two adults by a fire, from behind", DENNY + ", sitting between a stocky fur-clad woman and a tall man by a fire in a cave, all three seen from behind, warm firelight, medium shot"),
    "h84": ("A vast view across Eurasian mountains", "a vast view across Eurasian mountains from snowy peaks to distant blue ranges, a single river winding toward the horizon, extreme wide shot"),
    "h85": ("Tibetan herders walking at high altitude", "Tibetan herders in thick woollen robes walking with yaks across a high plateau at over 4,000 metres, snow peaks, thin bright air, wide shot"),
    "h86": ("A Sherpa climber on a Himalayan ridge, from behind", "a Sherpa climber with a load on a snowy Himalayan ridge seen from behind, prayer flags, deep blue sky, wide shot"),
    "h87": ("A gold medal on velvet", "a gold medal resting on dark velvet in soft light, its surface blurred and unreadable, close shot"),
    "h88": ("A limestone cave in a tropical valley on Flores", "the wide mouth of the Liang Bua limestone cave in a green tropical valley on the island of Flores, Indonesia, excavators' ladders inside, wide shot"),
    "h89": ("An empty rock shelter, cold hearth, snow", "an empty rock shelter in an ice age valley with a cold ring of hearth stones and scattered stone tools, snow falling, wide shot"),
    "h90": ("A Neanderthal alone on a snowy ridge, from behind", NEAN + ", standing alone on a snowy ridge seen from behind, looking at distant smoke of another camp, wide shot"),
    "h91": ("A chimpanzee's hand and a human hand almost touching", "close shot of a chimpanzee's hand and a human hand reaching toward each other, almost touching, soft forest light"),
    "h92": ("Early modern humans spreading across a vast landscape", SAPIENS + ", spread out across a vast green landscape with a river, walking toward distant mountains, extreme wide shot"),
    "h93": ("A lone thread of hearth smoke in a wide valley", "a single thread of hearth smoke rising from a small camp in a wide empty valley at dusk, extreme wide shot"),
    "h94": ("Many hands placed together", "many hands of people of different ages and skin tones placed together in a circle, close shot, warm light"),
    "h95": ("The fossil skull in Sahara sand at dawn", "a dark fossilised ape-like skull half buried in wind-rippled Sahara desert sand at dawn, the first light touching it, close shot"),
    "h96": ("A child running across a sunlit field", "a child running freely across a sunlit green field toward the horizon at golden hour, seen from behind, wide shot"),
    "h97": ("Fossil skulls of different human kinds in a row", "a row of fossil human skulls of different shapes and sizes on a long dark shelf, from small ape-like to modern, soft museum light, medium shot"),
    "h99": ("A small fossil child's skull in a museum case", "a small fossil child's skull with round eye sockets on a stand in a quiet university museum case in Johannesburg, soft light, close shot"),
    "h100": ("Denny alone by a cave fire, from behind", DENNY + ", sitting alone by a small fire deep in a cave, seen from behind, warm firelight on the rock walls, medium shot"),
    "h101": ("The Piltdown bust beside a small upright skeleton cast", "a museum table with a plaster bust of a big-skulled, ape-jawed 'dawn man' reconstruction beside the small partial skeleton cast of a tiny upright hominin, the two in sharp contrast, soft museum light, medium shot"),
    "h102": ("A 2 cm bone fragment on a gloved fingertip", "a tiny grey bone fragment about two centimetres long resting on a gloved fingertip under a bright laboratory lamp, face out of frame, extreme close shot"),
    "h103": ("A tiny bone fragment in a labelled glass vial", "a tiny grey bone fragment inside a small labelled glass vial standing alone on a dark laboratory shelf, a single soft light, close shot"),
    "h104": ("A pale ash band in Indian riverbank earth", "no people: a high eroded riverbank in central India showing a thin pale grey band of ancient volcanic ash running between thick brown earth layers, soft morning light, medium shot"),
    "h105": ("A gold medal beside lab notebooks", "a plain round gold medal in an open dark velvet case beside stacked laboratory notebooks and DNA sequencing printouts with unreadable marks, cool light, close shot"),
    "h106": ("A fossil skull cap in a museum storage drawer", "a brown fossil human skull cap resting on foam in an open wooden museum storage drawer, dim cool light, a plain tag with no readable writing, close shot"),
    "h98": ("The Potala Palace at dusk", "the Potala Palace, a vast white and red fortress-palace on a rocky hill above the Lhasa valley, at dusk under a cold sky, extreme wide shot"),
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
    if '"' in text: return [text]
    return re.split(r"(?<=[.?!])\s+(?=\S)" if latin else r"(?<=[।?!])\s+(?=\S)", text)


# overlays on pictures (v6, 25 Dec 2026, from the English hits): the place of a find, bottom left, and key numbers as they
# are said. Keyed by the start of the Hinglish line; "word" is the spoken (Devanagari) word the number lands on.
LABELS = {
    "Baarah saal baad, South Africa ke Taung": "Taung, Dakshin Africa · 1924",
    "Us daur ki ek khopdi Chad": "Chad, Africa",
    "Ab chaliye November 1974": "Hadar, Ethiopia · 1974",
    "Phir 1976 mein Tanzania ke Laetoli": "Laetoli, Tanzania · 1976",
    "Georgia ke Dmanisi": "Dmanisi, Georgia",
    "Saal 1863, Madras ke paas": "Attirampakkam, Tamil Nadu · 1863",
    "Kareeb chauhattar hazaar saal pehle Indonesia": "Toba, Sumatra",
    "Neanderthal ki haddiyaan duniya ne pehli baar": "Germany · 1856",
    "Phir Siberia ki Denisova gufa": "Denisova gufa, Siberia",
    "Flores ke ek metre ke insaan": "Flores, Indonesia · 2003",
}
POPS = {
    "Aapke sharir mein": {"word": "चालीस", "text": "40,000", "sub": "saal pehle"},
    "Saath hazaar saal pehle dharti par": {"word": "साठ", "text": "60,000", "sub": "saal pehle"},
    "Saintees lakh saal pehle": {"word": "सैंतीस", "text": "37 lakh", "sub": "saal purane kadam"},
    "Iska dimaag kareeb baarah sau cc": {"word": "बारह", "text": "1,200 cc", "sub": "dimaag"},
    "2017 tak kitaabon mein": {"word": "लाख", "text": "2 lakh", "sub": "saal: purana jawab"},
    "Isi khoj ke liye Pääbo ko 2022": {"word": "नोबेल", "text": "Nobel", "sub": "2022"},
    "Sattar lakh saal, jwalamukhi": {"word": "सत्तर", "text": "70 lakh", "sub": "saal"},
}

def main():
    show, say = rows("script-hinglish-source.txt"), rows("script-voice-source.txt")
    if len(show) != len(say): raise SystemExit(f"sources out of step: {len(show)} shown lines, {len(say)} spoken lines")
    lines = []
    for n, ((chapter, f), (_, g)) in enumerate(zip(show, say), 1):
        text, kind, asset, facts, beat, extra = f
        l = {"text": text, "kind": kind}
        if chapter: l["chapter"] = chapter
        if kind == "still":
            keys = [k.strip() for k in asset.split("+")]
            l["frame"] = f"frames/{keys[0]}"
            l["visual"], l["prompt"] = PICS[keys[0]][0], STYLE + PICS[keys[0]][1]
        else:
            card = json.loads(asset); l["card"] = card
            pr = card.get("props", {})
            words = (pr.get("text") or pr.get("title") or pr.get("big") or pr.get("word") or " · ".join(pr.get("items", []) if isinstance(pr.get("items"), list) else [])
                     or (f"{pr['num']:,} {pr.get('unit', '')} ({pr.get('sub', '')})" if "num" in pr else "")
                     or " · ".join(pr.get("labels", [])) or " / ".join(pr.get("left", []) + pr.get("right", [])) or pr.get("part", ""))
            l["visual"] = f"{card['type']} card: {words}"
        if facts: l["facts"] = [x.strip() for x in facts.split(",") if x.strip()]
        if beat: l["beat"] = beat
        for kv in extra.split():
            k, v = kv.split("="); l.setdefault(k, []).append(v)
        a = split(text, True) if kind == "still" else [text]
        b = split(g[0], False) if kind == "still" else [g[0]]
        if len(a) != len(b): raise SystemExit(f"source line {n}: {len(a)} Hinglish sentences but {len(b)} Devanagari ones: {text}")
        for i, (pa, pb) in enumerate(zip(a, b)):
            x = dict(l, text=pa, say=pb)
            if i: x.pop("chapter", None); x.pop("opens", None)
            if i < len(a) - 1: x.pop("closes", None); x["cont"] = True
            lines.append(x)
    for key, lab in LABELS.items():
        hit = [x for x in lines if x["text"].startswith(key)]
        assert len(hit) == 1 and hit[0]["kind"] == "still", f"label: {key}"
        hit[0]["label"] = lab
    for key, pop in POPS.items():
        hit = [x for x in lines if x["text"].startswith(key)]
        assert len(hit) == 1 and hit[0]["kind"] == "still" and pop["word"] in hit[0]["say"], f"pop: {key}"
        hit[0]["pop"] = pop
    doc = json.loads((P / "script.json").read_text(encoding="utf-8")) if (P / "script.json").exists() else {}
    doc.update({
        "title": "इंसान कैसे बना? | जब धरती पर चार तरह के इंसान थे | पूरी कहानी",
        "alt_titles": ["Insaan kaise bana?", "इंसान कहाँ से आया? | Human Evolution की पूरी कहानी"],
        "channel": "jadtak", "language": "hi-Latn (Hinglish on screen, Devanagari to the voice)", "band": "standard", "target_minutes": 17,
        "question": "Insaan aakhir bana kaise, kahan se aaya, aur baaki saare insaan kahan chale gaye?",
        "answer": "Kisi ek din mein nahi, aur bandar se bhi nahi: kareeb saath-sattar lakh saal pehle Africa mein hamara raasta chimpanzee se alag hua; pehle pair badle (37 lakh saal pehle ke kadam), phir haath (33 lakh saal ke auzaar), phir dimaag aur aag; kai tarah ke insaan Africa se nikle aur Bharat tak aaye (15 lakh saal); hamari prajaati 3 lakh saal pehle Africa mein bani, 50-70 hazaar saal pehle Bharat ke raaste duniya mein phaili, doosre insaanon se mili, unke saath bachche hue, aur woh sab mit gaye.",
        "gain": "Hum dharti ke aakhri bache hue insaan hain, aur Africa ke bahar ke lagbhag har insaan ke andar un insaanon ka hissa hai jo ab nahi rahe; Bharat is safar ka raasta tha.",
        "ledger": "insaan-kaise-bana-ledger.md", "references": ["V1", "V2", "V3", "V4"], "end_screen": 20,
        "status": "v6 (25 Dec 2026): v5 plus what the English hits do (Homo stupidus and the subway, what their DNA does in you, the Covid stretch), labels and number pops; v5 rebuild (24 Dec 2026): the investigation engine, after the owner found v4 too boring, waiting for the owner; where-it-began lane; the end screen recommends the Tibet video (if it is out first)",
        "sources": ["C. Darwin, The Descent of Man (1871; 2nd ed. 1874 read)", "J. S. Weiner, The Piltdown Forgery, 1955",
                    "Abstracts: Brunet 2002, Berger 2006, Petraglia 2007, Green 2010, Krause 2010, Reich 2010, Pappu 2011, Huerta-Sanchez 2014, Higham 2014, Harmand 2015, Sutikna 2016, Slon 2018",
                    "Wikipedia: Taung Child, Raymond Dart, Piltdown Man, Lucy, Laetoli, Turkana Boy, Dmanisi hominins, Attirampakkam, Narmada Human, Jebel Irhoud, Neanderthal 1, Denisovan, Denny, Homo floresiensis, Youngest Toba eruption, Jwalapuram, EPAS1, Svante Paabo, Recent African origin, Sahelanthropus"],
        "lines": lines})
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    used = sorted({l["frame"].split("/")[1] for l in lines if l.get("frame")})
    (P / "art").mkdir(exist_ok=True)
    (P / "art/frames-prompts.json").write_text(json.dumps({k: STYLE + PICS[k][1] for k in used}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["say"].split()) for l in lines), "spoken words;", len(used), "pictures")


if __name__ == "__main__":
    main()
