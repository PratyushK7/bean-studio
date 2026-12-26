"""Builds script.json from two aligned sources (the pattern of tibet-ek-desh-kaise-gayab-hua/build.py):
  script-hinglish-source.txt  what is shown: cards, subtitles, the script the owner reads (Hinglish, Latin script)
  script-voice-source.txt     what the narrator says: the same lines in Devanagari
Both have the same lines in the same order. Pictures are new ChatGPT stills (art/frames/<key>.png) from the prompts below.
v1 drafted 23 Dec 2026 for the owner: how humans came to be, told through the finds that changed the answer.
v7 (26 Dec 2026) is written on the owner-approved spine (insaan-kaise-bana-spine-v7.md): seven steps, one clock.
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
    "h40": ("Lucy at the edge of a woodland", "a small early upright-walking ape-like ancestor, Australopithecus afarensis, natural-history museum reconstruction, about 1.1 metres tall, the whole body thickly covered in long dark brown fur like a chimpanzee, ape-like face with a low forehead and a projecting jaw, long arms, walking on two legs, at the edge of a grassy woodland by a river, seen from behind in three-quarter view, looking back over its shoulder, morning light, wide shot"),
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
    "h53": ("A young Homo erectus handing soft food to an old one", ERECTUS + ", young and strong, kneeling to hand pounded soft food on a flat stone to a thin old man of his group wrapped in a hide, on open rocky ground in a cold windy valley, no fire, no smoke, no hut, nobody else, cold grey light, medium close shot"),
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
    "h107": ("Neanderthals and modern humans across a misty river", "at a distance across a misty river valley at dawn, a small group of stocky Neanderthals in fur hides on one bank and a slim band of early modern humans with spears on the other, watching each other across the water, extreme wide shot"),
    "h108": ("A young woman watching her phone in a dim room", "a young Indian woman in a dim room at night seen from the side, her face softly lit by the glow of the phone she is watching, the screen not visible, quiet mood, medium close shot"),
    "h109": ("An empty glass case in a Victorian museum", "an empty glass display case in a Victorian museum hall in the 1870s, a bare velvet stand inside with nothing on it, gaslight reflections on the glass, medium shot"),
    "h110": ("A fossil skull beside a footprint cast", "a fossil skull and a plaster cast of an ancient footprint lying side by side on a dark museum table under a single lamp, close shot"),
    "h111": ("A toothless fossil skull", "an ancient toothless fossil human skull with a smooth healed jaw, resting on dark cloth in a laboratory, soft cool light, close shot"),
    "h113": ("A fossil skull kept as a keepsake in a mine office", "an old fossil human skull kept as a keepsake on a wooden shelf in a 1960s mining company office in Morocco, a miner's helmet and a desk lamp beside it, close shot"),
    "h114": ("Bones and a skull cap thrown in quarry rubble, 1856", "fossil bones and a brown skull cap half buried in a heap of rubble and mud at the foot of a limestone quarry slope in 1856, a discarded wooden shovel beside them, close shot"),
    "h115": ("A professor writing beside a fossil skull cap", "a 19th-century German professor's hand writing with a dip pen in a notebook beside a brown fossil skull cap, candlelight, the writing blurred and unreadable, close shot"),
    "h116": ("An Indian railway platform in the morning", "a busy Indian railway platform in the morning, people of many ages waiting and walking, soft focus, warm light, medium wide shot"),
    "h117": ("A tiny Flores skull beside a modern skull", "a tiny fossil human skull of Homo floresiensis beside a full-sized modern human skull on a laboratory table, the tiny one about half the size, close shot"),
    "h118": ("A groomed Neanderthal in a suit on the New York subway", "a stocky Neanderthal man with a heavy brow ridge, a large broad nose, a long low skull and a neatly trimmed reddish-brown beard, washed and groomed, wearing a modern grey suit and tie, sitting calmly in a New York subway car, other commuters around him reading and looking at their phones, nobody looking at him, medium shot"),
    "h119": ("An empty excavation pit, no bones", "no people: an empty archaeological excavation pit in the Indian countryside at dusk, a sieve, brushes and an empty finds tray on its edge, no bones, medium shot"),
    "h120": ("Denny at a cave mouth over a snowy valley", DENNY + ", standing alone at the mouth of a cave looking out over a snowy Altai mountain valley, seen from behind, wide shot"),
    "h121": ("Two 1950s scientists studying a Neanderthal skeleton", "two scientists in 1950s suits seen from behind, studying a mounted Neanderthal skeleton in a museum workroom, warm lamp light, medium shot"),
    # v7 (26 Dec 2026): new pictures for the seven steps, prompts only (not generated yet)
    "h122": ("Three small upright figures crossing wet volcanic ash", "a small early upright-walking ape-like ancestor, Australopithecus afarensis, natural-history museum reconstruction, about 1.1 metres tall, the whole body thickly covered in long dark brown fur like a chimpanzee, ape-like face with a low forehead and a projecting jaw, long arms, walking on two legs, one of three walking away in a loose line across a wide flat plain of wet grey volcanic ash, small in the frame, seen from behind, a trail of footprints behind them, a distant volcano with a thin plume of smoke on the horizon, soft cloudy light, extreme wide shot"),
    "h123": ("A small foot stepping into a fresh footprint in wet ash", "extreme close low shot of the small dark hairy foot of an upright-walking early human ancestor coming down exactly into a larger fresh footprint in smooth wet grey volcanic ash, a trail of prints leading away out of focus, tiny raindrop marks in the ash, soft grey light"),
    "h124": ("A grandfather with his two grandsons in a village courtyard", "an old Indian grandfather in a white kurta sitting on a charpai in a sunny village courtyard, two boys of about ten who look like cousins leaning on either side of him and laughing, warm morning light, medium wide shot"),
    "h125": ("An old wall clock at eleven in a dark room", "an old round wall clock with a plain dial without any numerals, its two hands showing eleven o'clock, on the wall of a dark Indian living room at night, a little street light falling on it, close medium shot"),
    "h126": ("Wet footprints on a stone floor", "close low shot of two fresh wet human footprints on a dry dark stone floor just outside a bathroom door in an Indian home, the heel, the ball of the foot and the five toes clearly wet, a dry gap at the arch, morning light on the water"),
    "h127": ("A chimpanzee's foot gripping a branch", "close shot of a wild chimpanzee's foot gripping a thick branch in an African forest, the big toe standing out sideways like a thumb and wrapped around the wood, soft green light"),
    "h128": ("A chimpanzee walking on a treadmill with a soft mask", "an adult chimpanzee calmly walking on a treadmill in a bright research room, a soft transparent breathing mask held loosely over its nose and mouth, a researcher in a plain shirt seen from behind beside it, seen from the side, medium wide shot"),
    "h129": ("The empty hands of an early ancestor", "close shot of the two dark hairy hands of an early human ancestor held open and empty in front of its chest, palms up, sunlit dry grassland out of focus behind, face out of frame"),
    "h130": ("A stone coming down on a dry bone", "close shot of an early human ancestor's dark hairy hands bringing a round hammer stone down on a long dry animal bone laid on a flat anvil stone, sharp stone flakes and other clean dry bones beside it, sunlit dust, face out of frame"),
    "h131": ("An Indian living room at night, every appliance running, the meter by the door", "an ordinary Indian middle-class living room at night with a ceiling fan, a tube light, a television, a fridge, a table fan and an air conditioner all running, an electricity meter on the wall by the open door, warm light, nobody in the room, wide shot"),
    "h132": ("Skulls of growing size behind one, two and three water bottles", "three fossil skulls of growing size in a row on a dark wooden table, plain unlabelled clear half-litre plastic water bottles standing in front of each: one bottle before the smallest skull, two before the middle one, three before the largest, a single warm lamp, medium shot"),
    "h133": ("Torn book pages in a mountain of waste paper", "a man's hands searching through a huge heap of waste paper at an Indian scrap-paper shop, holding up one small torn piece of an old yellow book page, thousands of torn scraps around it, the print blurred and unreadable, dusty light from a doorway, medium close shot"),
    "h134": ("The Ganga and the Yamuna meeting at Prayagraj", "the confluence of the Ganga and the Yamuna at Prayagraj seen from a height in the early morning, pale sandy water and dark blue-green water meeting side by side in one visible line, a few small wooden boats, wide open sky, extreme wide shot"),
    "h135": ("One wide river flowing on at dusk", "one single wide calm river flowing on toward the horizon across the north Indian plains at dusk, the water one colour from bank to bank, sandbanks, a few birds, extreme wide shot"),
    "h136": ("A quiet earth mound with acacias over the buried trackway", "nobody in frame: a low protective mound of earth and lava stones with grass and young acacia trees on the quiet Laetoli plain in Tanzania, a distant volcano, golden evening light, wide shot"),
    "h137": ("A child's bare feet leaving prints on wet river sand", "low close shot of a small Indian child's bare feet walking away along wet river sand, leaving a line of fresh footprints behind, only the feet and ankles in frame, golden hour light on the water"),
    "h138": ("A school wall chart of ape-to-man silhouettes", "an Indian village classroom with a faded wall chart showing a row of dark silhouettes from a crouching ape to an upright walking man, two schoolchildren seen from behind looking up at it, sunlight from a window, medium shot"),
    "h139": ("A monkey on a railing at an Indian railway station", "a rhesus macaque sitting on an iron railing at an Indian railway station, calmly watching the people pass on the platform behind it, morning light, medium close shot"),
    "h140": ("A person's bare feet seen from above", "a person's two bare feet standing on a cool stone floor seen straight from above, all five toes of each foot pointing forward side by side, soft window light, close shot"),
    "h141": ("The old wall clock at eleven in bright morning light", "an old round wall clock with a plain dial without any numerals, its two hands showing eleven o'clock, on the wall of an Indian living room full of bright late-morning sunlight, a curtain moving in the breeze, close medium shot"),
    "h142": ("A small ancestor running, antelopes far ahead", "a small early upright-walking ape-like ancestor, Australopithecus afarensis, natural-history museum reconstruction, about 1.1 metres tall, the whole body thickly covered in long dark brown fur like a chimpanzee, ape-like face with a low forehead and a projecting jaw, long arms, walking on two legs, running away through tall dry grass at the edge of a woodland, seen from behind, two antelopes already far ahead in the distance, dust, late afternoon light, wide shot"),
    "h143": ("Two hands striking one stone on another", "close shot of an early human ancestor's dark hairy hands striking one heavy stone down on another on a large flat anvil stone near a dry lake shore in northern Kenya, stone chips flying, bright midday sun, face out of frame"),
    "h144": ("A model brain beside an electricity meter", "a plain anatomical model of a human brain on a wooden shelf right beside an old household electricity meter with a spinning disc, a single wire running along the wall, warm side light, close shot"),
    "h145": ("A prehistoric meal on a flat stone", "a prehistoric meal laid out on a flat stone like a plate: cracked dry marrow bones, strips of dried meat, roots, nuts and berries, a sharp stone flake beside it, sunlit, close shot from above at an angle"),
    "h146": ("Homo erectus standing at full height", ERECTUS + ", standing at full height on a dry open plain in the late afternoon, a hand axe in one hand, looking toward distant hills, the long legs clearly visible, full-length shot"),
    "h147": ("An old man and a younger one side by side at sunset", ERECTUS + ", sitting close beside a thin old man of his group wrapped in a hide, the two seen from behind on a rocky ledge, looking out over a wide cold valley at sunset, wide shot"),
    "h148": ("A small Indian village seen from a hillside", "a small Indian village of about a hundred houses seen from a nearby hillside in the early morning, kitchen smoke rising, fields around it, a few people on the path, wide shot"),
    "h149": ("An old museum dummy of a hunched caveman", "a dusty old-fashioned museum dummy of a hunched, hairy, club-holding caveman with a dull expression behind glass in a dim museum hall, faded painted rocks behind it, medium shot"),
    "h150": ("A woman turning to look back at a Neanderthal man", "a slim early modern human woman with dark skin and short tightly curled hair, in hide clothing, turning her head to look back over her shoulder at " + NEAN + ", standing across a snowy clearing between pines, both still, soft winter light, medium wide shot"),
    "h151": ("A tube of bone powder, a screen of coloured bands beyond", "close shot in " + LAB + ": a tiny clear tube holding a small pinch of pale bone powder in a rack, a computer screen glowing behind it with rows of blurred coloured bands"),
    "h152": ("A New York subway car with one empty seat", "the inside of a New York subway car in the morning, commuters on either side reading and looking at their phones, one empty seat between them in the centre of the frame, medium shot"),
    "h153": ("The first faces like ours, by a cave fire", SAPIENS + ", resting at the mouth of a limestone cave in a dry North African landscape at night, lit by a small fire, one young woman's face turned toward the camera, a face like any person's today, plain rough stone tools on the ground, no spears, no metal, no jewellery, medium shot"),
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
    "Jis mod par yeh raaste": "Toumaï · Chad, Africa",
    "1912 mein England ke Piltdown": "Piltdown, England · 1912",
    "1924 mein Johannesburg": "Taung, Dakshin Africa · 1924",
    "1976 mein Tanzania": "Laetoli, Tanzania · 1976",
    "Aur banaaya bhi": "Lomekwi, Kenya",
    "Lekin wahan ki haddiyon mein": "Dmanisi, Georgia",
    "Aise log sirf Georgia tak": "Attirampakkam, Tamil Nadu",
    "Morocco ki ek khadaan": "Jebel Irhoud, Morocco",
    "Siberia ki Denisova gufa": "Denisova gufa, Siberia",
    "Prayagraj ka sangam": "Sangam, Prayagraj",
}
POPS = {
    "Yeh kadam saintees lakh": {"word": "सैंतीस", "text": "37 lakh", "sub": "saal puraane"},
    "Kabhi dharti par chaar": {"word": "चार", "text": "4", "sub": "tarah ke insaan"},
    "Hamari ghadi mein tab subah": {"word": "बारह", "text": "12 ghante", "sub": "pair pehle, aap baad mein"},
    "Aur banaaya bhi": {"word": "तैंतीस", "text": "33 lakh", "sub": "saal puraane auzaar"},
    "Aadhi raat se bas baarah minute": {"word": "साठ", "text": "60,000", "sub": "saal pehle"},
    "Isi khoj ke liye Pääbo ko 2022": {"word": "नोबेल", "text": "Nobel", "sub": "2022"},
    "Alag-alag logon ke andar": {"word": "पाँचवाँ", "text": "20%+", "sub": "Neanderthal DNA, aaj bhi"},
}

# picture rhythm (26 Dec 2026, from the English hits: a new picture every 4-9 s): a later sentence of a held picture gets
# its own picture (FRAMES), and a long line cuts halfway to a second one (FRAME2). Keyed like LABELS; a reused key is a callback.
FRAMES = {
    "Kabhi dharti par chaar": "h01",
    "1912 mein England ke Piltdown": "h16",
    "1976 mein Tanzania": "h42",
    "Zara apne pair ko": "h140",
    "Na bandar se, na dimaag se": "h122",
}
FRAME2 = {
    "Aur duniya ke kai bade scientists": "h18",
    "1912 mein England ke Piltdown": "h18",
    "Kabhi dharti par chaar": "h90",
    "Isliye jab koi puchhe": "h124",
    "Sattar lakh saal sochna": "h108",
    "1924 mein Johannesburg": "h24",
    "Dimaag chimpanzee jitna chhota": "h25",
    "Piltdown ka sach khulne": "h31",
    "Bachne ke chakkar mein": "h44",
    "Aapke pair ka angootha": "h127",
    "Kabhi nahaakar geele pair": "h45",
    "Hamari ghadi mein tab subah": "h125",
    "Us par woh duniya": "h32",
    "Jo haath ab tak": "h143",
    "Aur banaaya bhi": "h46",
    "Kyunki us patthar ne": "h145",
    "Aise log sirf Georgia tak": "h57",
    "Nahi, hum unke vanshaj": "h35",
    "Morocco ki ek khadaan": "h113",
    "Pehla khayal ladaai": "h115",
    "Do scientists ne toh": "h118",
    "2010 mein Svante": "h151",
    "Siberia ki Denisova gufa": "h102",
    "Sabse badi kamzori": "h75",
    "Pairon ne haath khaali kiye": "h46",
    "Auzaaron ne khaana badla": "h132",
    "Us dimaag ko lekar": "h77",
    "Africa se bahar hum naye": "h75",
    "Tibet ke log us gene": "h98",
}

# the owner-approved spine (script-base section 0; insaan-kaise-bana-spine-v7.md): each rung's "at" is the start of the line
# that asks its question aloud; scriptcheck.py checks them
SPINE = {
    "question": "Bandar jaisa ek jeev insaan bana kaise? Pehle kya badla, aur us ek badlaav ne aage kya-kya badal diya?",
    "contradiction": "Hum sab ne suna hai ki insaan bandar se bana, aur bade scientists ko yakeen tha ki insaan pehle dimaag se bana: itna yakeen, ki ek nakli khopdi kareeb chaalis saal tak insaan ki purvaj bani rahi. Sach ulta tha: pehle pair badle.",
    "answer": "Insaan na bandar se bana, na dimaag se. Pehle pair badle, pairon ne haath khaali kiye, haathon ne auzaar banaaye, auzaaron se khaana badla, khaane se dimaag bada hua, aur bade dimaag ne humein duniya bhar mein phailaaya. Aur raaste mein hum doosre insaanon se mile, jinka hissa aaj bhi aapke andar hai.",
    "idea": "kadam-dar-kadam: Laetoli ke kadam se shuru, har kadam ne agla kadam mumkin kiya, aur sabse naya kadam aapka hai",
    "clock": "deep time, only forward, as one day (70 lakh saal = 24 ghante): 70, 37, 33, 25, 18, 15, 3 lakh, 60, 50, 40 hazaar saal pehle, aaj; discovery years only inside announced flashbacks",
    "protagonist": "aapke purvaj",
    "count": "saat kadam: alag raasta, pair, haath, dimaag, safar, milan, sangam",
    "ladder": [
        {"q": "Kya insaan sach mein bandar se bana?", "at": "Sabse pehle wahi baat, jo sabne suni hai"},
        {"q": "Sabse pehle badla kya: dimaag, ya pair?", "at": "Toh sabse pehle badla kya"},
        {"q": "Itna khatra uthaakar, seedha khade hone se aakhir mila kya?", "at": "Itna khatra uthaakar"},
        {"q": "Kya zyada khaane se hi dimaag bada ho gaya, aur us dimaag ne kiya kya?", "at": "Toh kya zyada khaane se hi"},
        {"q": "Kya hum unhi pandrah lakh saal puraane logon ke vanshaj hain?", "at": "Toh kya hum unhi pandrah lakh"},
        {"q": "Jab hum unse mile, toh kya hua?", "at": "Aur jab hum unse mile"},
        {"q": "Baaki sab gaye kahan, aur sirf hum hi kyun bache?", "at": "Toh baaki sab gaye kahan"},
    ],
    "plants": [
        {"plant": "Yeh kadam saintees lakh saal puraane hain", "pays": "Lucy se bhi puraana saboot toh aap dekh chuke hain"},
        {"plant": "ek nakli khopdi kareeb chaalis saal tak hamari purvaj bani baithi rahi", "pays": "1912 mein England ke Piltdown gaanv se wahi nakli khopdi pesh ki gayi, jiski baat shuru mein hui thi"},
        {"plant": "Saatvaan kadam toh is waqt aapke andar hai", "pays": "Video ke shuru mein humne kaha tha ki saatvaan kadam aapke andar hai"},
        {"plant": "sattar lakh saal, ek din ki ghadi", "pays": "Hamari ghadi mein ab raat ke baarah baje hain"},
    ],
    "synthesis": "Ab saaton kadmon ko ek saath rakhiye. Raasta alag hua, toh pair badle. Pairon ne haath khaali kiye, aur haathon ne auzaar banaaye. Auzaaron ne khaana badla, aur us khaane ne bade dimaag ka kharch uthaaya. Us dimaag ko lekar hum safar par nikle, aur safar mein doosron se milan hua. Us milan se bana sangam. Kisi ne yeh raasta chuna nahi tha; sab ko bas zinda rehna tha, aur har kadam ne agla kadam mumkin kiya.",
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
    for key, k in FRAMES.items():
        hit = [x for x in lines if x["text"].startswith(key)]
        assert len(hit) == 1 and hit[0]["kind"] == "still", f"frame: {key}"
        hit[0].update(frame=f"frames/{k}", visual=PICS[k][0], prompt=STYLE + PICS[k][1])
    for key, k in FRAME2.items():
        hit = [x for x in lines if x["text"].startswith(key)]
        assert len(hit) == 1 and hit[0]["kind"] == "still", f"frame2: {key}"
        hit[0].update(frame2=f"frames/{k}", visual2=PICS[k][0], prompt2=STYLE + PICS[k][1])
    doc = json.loads((P / "script.json").read_text(encoding="utf-8")) if (P / "script.json").exists() else {}
    doc.update({
        "title": "इंसान कैसे बना? | जब धरती पर चार तरह के इंसान थे | पूरी कहानी",
        "alt_titles": ["Insaan kaise bana?", "इंसान कैसे बना? | बंदर से नहीं, सात क़दमों में | पूरी कहानी", "इंसान कहाँ से आया? | Human Evolution की पूरी कहानी"],
        "channel": "jadtak", "language": "hi-Latn (Hinglish on screen, Devanagari to the voice)", "band": "standard", "target_minutes": 19,
        "question": SPINE["question"],
        "answer": SPINE["answer"],
        "gain": "Hum na bandar se bane, na dimaag se: sabse pehle pair badle, aur har kadam ne agla kadam mumkin kiya. Doosre insaan poori tarah gaye nahi; unka hissa aaj bhi Africa ke bahar ke lagbhag har insaan ke andar hai.",
        "spine": SPINE,
        "ledger": "insaan-kaise-bana-ledger.md", "references": ["V1", "V2", "V3", "V4"], "end_screen": 20,
        "status": "v7 (26 Dec 2026): rewritten on the owner-approved spine (seven steps, one clock, one question), after the owner found v6 'just stating the facts line by line'; LOCKED by the owner on 26 Dec 2026 after the ChatGPT review loop (locked copy in review/v7-locked); the end screen points to the Tibet video (if it is out first)",
        "sources": ["C. Darwin, The Descent of Man (1871; 2nd ed. 1874 read)", "J. S. Weiner, The Piltdown Forgery, 1955",
                    "Abstracts: de Heinzelin 1999, Brunet 2002, Bramble & Lieberman 2004, Lordkipanidze 2005 and 2007, Berger 2006, Green 2010, Krause 2010, Reich 2010, Raichlen 2010, Pappu 2011, Mellars & French 2011, Huerta-Sanchez 2014, Higham 2014, Prufer 2014, Sankararaman 2014, Vernot & Akey 2014, Harmand 2015, Dannemann 2016, Sutikna 2016, Slon 2018, Skov 2020, Vaesen 2019, Barr 2022",
                    "Full text opened for v7 (the quoted passages): Raichle & Gusnard 2002 (the brain's energy), Sockol 2007 (methods), Green 2010 (how the DNA was read), De Groote 2016 (what Piltdown was made of), Prufer 2017 (1.8-2.6%)",
                    "Web pages: Nobel Prize press release 2022; Smithsonian Human Origins (Laetoli Footprint Trails; Brains); Natural History Museum (How we became human); Scientific American, J. Hawks on brain size",
                    "Wikipedia: Taung Child, Raymond Dart, Piltdown Man, Lucy, Laetoli, Bipedalism, Lomekwi, Homo habilis, Homo erectus, Dmanisi hominins, Attirampakkam, Jebel Irhoud, Recent African origin, Early human migrations, Neanderthal, Neanderthal extinction, Denisovan, Denny, Homo floresiensis, EPAS1, Svante Paabo, Sahelanthropus, Yamuna, Triveni Sangam"],
        "lines": lines})
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    used = sorted({l[f].split("/")[1] for l in lines for f in ("frame", "frame2") if l.get(f)})
    (P / "art").mkdir(exist_ok=True)
    (P / "art/frames-prompts.json").write_text(json.dumps({k: STYLE + PICS[k][1] for k in used}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["say"].split()) for l in lines), "spoken words;", len(used), "pictures")


if __name__ == "__main__":
    main()
