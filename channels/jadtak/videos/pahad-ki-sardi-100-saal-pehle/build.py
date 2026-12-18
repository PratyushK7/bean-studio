"""Builds script.json from two aligned sources (the pattern of neem-karoli-baba-hanuman-ansh/build_v7.py):
  script-hinglish-source.txt  what is shown: cards, subtitles, the script the owner reads (Hinglish, Latin script)
  script-voice-source.txt     what the narrator says: the same lines in Devanagari, as Sarvam reads it most reliably
Both have the same lines in the same order. Pictures are new ChatGPT stills (art/frames/<key>.png) from the prompts below.
v3: one picture per line wherever possible (make_timeline shows one frame per line), so no picture holds past 15 s.
Run: python build.py"""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parent
STYLE = ("Create an image. 16:9 cinematic realistic still for a Hindi documentary. Style: realistic film still, 35mm lens, natural light, "
         "shallow depth of field, soft film grain, muted colour grade with deep forest greens, earthy browns and warm cream highlights, "
         "one small warm amber light source. Quiet, respectful, dignified documentary mood. No text, no letters, no logos, no watermark, "
         "no borders, no halo, no glowing effects, no added religious symbols. Scene: ")
# look lines: paste word for word wherever the person appears (the same person looks the same in every picture)
OLDMAN = "a frail old Kumaoni man in his seventies with a thin white beard, a white cloth cap and a coarse grey woollen blanket around his shoulders"
BHOTIA = "a Bhotia trader of the Kumaon Himalaya with a weathered face and a short dark moustache, in a long coarse grey-brown woollen coat, woollen trousers and a round woollen cap"
BHOTIA_W = "Bhotia women of the Kumaon Himalaya in long dark woollen robes, silver ornaments and head cloths"
FATHER = "a Kumaoni man in his thirties in a white cap and a brown woollen coat"
FAMILY = ("a Kumaoni hill family: " + FATHER + ", his wife in a long dark skirt, blouse and "
          "head scarf, a boy and a girl, and a grandmother in a grey shawl")
HOUSE = "a traditional two-storey Kumaon hill house with thick dry-stone walls, a grey slate roof and a carved wooden verandah along the upper floor"
LOWVILLAGE = "a lower Kumaon hill village of two-storey stone houses with grey slate roofs on terraced slopes, oak and pine around"
SAHIB = "an Englishman of the 1900s in a tweed coat and a pith helmet, seen from behind"
DOCTOR = "an English doctor of 1850 in a dark frock coat and a wide hat, seen from behind"

PICS = {  # key: (what is on screen, prompt body after the style line)
    # cold open: Riuni in winter
    "q01": ("Riuni in winter: a lower-hill village of stone houses, no people, no smoke", LOWVILLAGE + " in the dry winter around 1901, every door shut, no smoke from any roof, no people, bare trees, pale winter sun, wide shot, eerie stillness"),
    "q02": ("An empty courtyard, doors shut, a broom leaning on the wall", "an empty paved courtyard of a Kumaon stone house in winter around 1901, wooden doors shut with iron latches, a broom leaning on the wall, dry leaves, terraced fields beyond, no people, medium shot"),
    "q03": ("Empty terraced fields with dry stubble below a silent village", "empty terraced fields with dry stubble below a silent Kumaon hill village in winter, a single stone house, no people, no animals, pale haze, wide shot"),
    "q04": ("The old man alone on the steps of a shut house", OLDMAN + ", sitting alone on the stone steps of a shut two-storey stone house in an emptied lower-hill village in winter around 1901, every other door closed, wide shot, deep loneliness"),
    "q05": ("The old man with his staff, looking along a row of shut doors", OLDMAN + ", holding a wooden staff, looking along a row of shut doors in an empty village lane in winter, medium close shot, watchful"),
    "q06": ("A census clerk with a ledger counting a family at their door", "an Indian census clerk in a dark coat and cap writing in a large ledger while a Kumaoni hill family stands at the door of their stone house in the autumn of 1900, the father giving names, terraced fields behind, medium wide shot, matter of fact"),
    "q07": ("A high Himalayan valley village under deep snow, empty", "a high Himalayan valley village of flat-roofed stone houses under deep snow, no footprints, no smoke, a frozen river below, huge white peaks around, wide shot, complete emptiness"),
    "q08": ("Families walking down a steep mountain road in November, plough cattle in front, loads on their heads", "a long line of Kumaoni hill families walking down a steep mountain road in early November around 1905, the plough cattle walking in front carrying almost nothing, men, women and children behind them with bundles on their heads, wide shot, morning light"),
    "q09": ("A house in two levels at night: cows below, the family asleep above", "a cutaway view of a traditional Kumaon stone house at night around 1901: on the ground floor cows and a bullock lying on straw, above them on the wooden floor a hill family asleep under thick woollen blankets, warm lamp light, medium wide shot"),
    "q10": ("Dry hill terraces under a heavy grey sky, bare soil", "steep Kumaon hill terraces in early winter under a heavy grey overcast sky, the soil dry and bare where the wheat should have come up, wide shot, anxious stillness"),
    # act 1: the snow and the Bhotia movement
    "q11": ("Slate roofs heavy with snow at dusk", "grey slate roofs of a high Himalayan stone village heavy with snow at dusk, icicles hanging from wooden eaves, one window faintly lit, close to medium shot, biting cold"),
    "q12": ("A high valley buried in snow, a stone village half under it", "a remote high Himalayan valley completely buried under deep snow in winter, a small stone village half buried, no paths visible, heavy grey sky, wide shot, isolated and silent"),
    "q13": ("A Bhotia trader leading pack sheep over a high pass in summer", BHOTIA + ", leading a line of pack sheep and goats with small twin saddle bags over a high stony pass in summer, the bare Tibetan plateau behind, wide shot, bright thin light"),
    "q14": ("A high Bhotia village in summer above a river gorge, pack sheep resting", "a high Himalayan village of flat-roofed stone houses above a deep river gorge in summer around 1900, pack sheep resting in a yard, women spinning wool on a roof, wide shot, clear light"),
    "q15": ("Pack sheep unloaded in a hill village, villagers buying salt", BHOTIA + ", unloading small bags of salt and wool from pack sheep in a Kumaon hill village, villagers holding brass bowls to buy salt, medium shot, busy"),
    "q16": ("A heavy snowstorm burying a high village", "a heavy snowstorm sweeping over a high Himalayan stone village in November, roofs disappearing under snow, a lone figure struggling between houses, wide shot, harsh white light"),
    "q17": ("A Bhotia family leaving the high village with loaded sheep, goats and ponies", BHOTIA + " and his family leading loaded sheep, goats and ponies down the path out of their high stone village at the start of winter around 1901, doors shut behind them, first snow on the slopes, wide shot, quiet farewell"),
    "q18": ("A winter camp: Bhotia women and children with their flocks by a river", BHOTIA_W + " and children sitting outside tents and low stone shelters at a winter camp beside a wide river in a lower valley around 1905, flocks of sheep and goats, smoke from cooking fires, wide shot"),
    "q19": ("Bhotia families driving their pack sheep back up a valley path in May", BHOTIA + " and " + BHOTIA_W + ", driving a line of pack sheep and goats back up a high valley path in May, snow retreating on the peaks ahead, wide shot, the yearly climb home"),
    "q20": ("An English officer writing at a camp table, a Bhotia camp beyond", SAHIB + ", writing in a notebook at a folding camp table outside his tent, a Bhotia winter camp of tents and smoke beyond him by a river, around 1905, medium wide shot"),
    "q21": ("People marking out a flat spot at the edge of the winter camp", "Bhotia men and women marking out a flat open spot at the edge of their winter camp, laying a ring of stones, others watching from the tents, afternoon light, medium wide shot"),
    "q22": ("Night in the camp: young people singing around a fire", "night at a Bhotia winter camp around 1905: young men and women in woollen robes sitting around a fire, singing, their faces lit warm by the flames, stars above the dark hills, medium shot, joyful and respectful"),
    "q23": ("Two young women on a ridge waving a long white sheet held at both ends", "two young Bhotia women in dark woollen robes standing on a grassy ridge, each holding one end of a long white sheet and waving it high in the wind, a wide valley below, medium wide shot, playful"),
    "q24": ("The tiny white waving sheet seen from far across the valley", "an extreme wide view across a Himalayan valley: on the far ridge a tiny white sheet waving between two small figures, the whole valley between, soft afternoon light, sense of distance"),
    "q25": ("An older Bhotia woman singing by firelight, others around", "an older Bhotia woman singing by firelight with her eyes closed, silver ornaments catching the light, other faces around the fire smiling, close shot, warm"),
    "q26": ("Lower Kumaon hills in winter: terraces, haze, no snow", "the lower Kumaon hills in winter: terraced slopes, oak and pine forest, a stone village on a spur, soft haze in the valleys, no snow, wide shot, mild winter light"),
    # act 2: the road down to the Bhabar
    "q27": ("The hills falling away to the flat forested Bhabar plain", "a wide view from the last ridge of the Kumaon hills down to the flat forested Bhabar plain at their foot, morning haze over the forest, a path winding down, wide shot"),
    "q28": ("The family in their courtyard in autumn, in Riuni", FAMILY + ", in the courtyard of their slate-roofed stone house in Riuni, a prosperous village on the Ranikhet cart road, in the autumn of 1901, terraced fields behind, medium wide shot, ordinary day"),
    "q29": ("Clear autumn sky over harvested terraces, mist lifting", "a clear autumn sky over harvested terraced fields in the Kumaon hills, mist lifting from the valley below, sheaves of millet drying, wide shot, fresh light"),
    "q30": ("Green fields at the edge of the forest in the Bhabar", "green fields of young crops at the edge of a sal forest in the Bhabar at the foot of the hills, a small thatched hut, warm winter sun, wide shot"),
    "q31": ("The father scattering seed by hand on a hill terrace", FATHER + ", alone, scattering wheat seed by hand on a freshly ploughed hill terrace in autumn, his stone house above, medium shot"),
    "q32": ("Seed lying on freshly turned dark soil", "close view of wheat seeds lying on freshly turned dark soil of a hill terrace, a footprint beside them, soft autumn light, close shot"),
    "q33": ("The family packing bedding, pots and grain into baskets", FAMILY + ", packing bedding, brass pots and grain into conical baskets in their courtyard and tying them with rope, cattle waiting by the gate, early November morning, medium shot"),
    "q34": ("A zigzag mountain path falling toward the plains", "a zigzag mountain bridle path dropping steeply through oak and pine toward the plains, a suspension bridge over a river far below, early morning, wide shot"),
    "q35": ("Crowds of families on the path with loads and cattle", "groups of Kumaoni villagers on a mountain path in early November around 1905, families with bundles and baskets, a boy driving cattle, an old woman with a stick, medium wide shot, busy"),
    "q36": ("Women carrying heavy loads on their backs downhill", "Kumaoni hill women carrying heavy loads in baskets on their backs with straps across their foreheads, walking downhill in single file, medium shot, determined"),
    "q37": ("Shelters of branches roofed with thatch in the Bhabar", "temporary shelters of tree branches roofed with thatch and leaves in the flat Bhabar forest at the foot of the Kumaon hills in winter around 1905, cattle tethered, smoke from cooking fires, wide shot"),
    "q38": ("Cattle grazing green grass in the Bhabar, the hills behind", "hill cattle grazing on green grass in the Bhabar in winter, the blue Kumaon hills rising behind, warm sun, wide shot"),
    "q39": ("Hill men sawing a felled log in the forest", "two Kumaoni hill men sawing a felled sal log with a long two-man saw in a forest clearing in winter, sawdust in the sunlight, medium shot"),
    "q40": ("A foothill winter market: salt, jaggery, iron tools, cloth", "a winter market in the foothills around 1910, hill men in woollens buying salt from sacks, lumps of jaggery, iron tools and bolts of cotton cloth at traders' stalls, medium wide shot, busy"),
    "q41": ("An emptied upper village, and tiny figures far below on the path", "a wide view of an emptied hill village of stone houses at the start of winter, and far below on the mountain path a long line of tiny figures with loads walking down toward the plains, wide shot, pale light"),
    "q42": ("A winter village where people stayed: smoke from the roofs", "a Kumaon hill village in winter with thin smoke rising from several slate roofs, a woman carrying water, children in a courtyard, frost on the terraces, wide shot, alive"),
    "q43": ("An old woman and her husband sitting in the winter sun on their verandah", "an old Kumaoni woman in a dark shawl and her bare-headed, clean-shaven husband in a brown blanket, sitting in the winter sun on the wooden verandah of their stone house, seen from the side, medium shot, calm"),
    "q44": ("The dark low doorway of a ground-floor cattle room in an old stone house", "the dark low doorway of the ground-floor cattle room of an old two-storey Kumaon stone house, worn wooden door frame, straw on the threshold, slate roof above, medium shot, quiet"),
    # act 3: the people who stayed
    "q45": ("A two-storey Kumaon stone house: slate roof, wooden verandah upstairs", HOUSE + " around 1901, a low dark doorway to the cattle room at ground level, an outside stone staircase to the upper floor, a paved courtyard, clear winter morning light, medium wide shot"),
    "q46": ("The goth below: cows and a bullock on straw, light between the planks above", "the low dark stone ground-floor cattle room of a Kumaon hill house at night, two small hill cows and a bullock lying on straw, their breath visible in the cold air, wooden ceiling planks above with a thin line of amber light from the family room, medium shot"),
    "q47": ("Today: a villager leading two cows into the ground floor of an old house at dusk", "present day: a Garhwali villager in a woollen jacket leading two cows into the low ground-floor doorway of an old stone-and-timber house at dusk in winter, frost on the courtyard, medium shot"),
    "q48": ("A small cooking fire on the earthen floor beside the cattle", "a small cooking fire on the earthen floor of a dim ground-floor room of a stone house, a pot on three stones, cattle resting nearby, smoke rising to the wooden plank ceiling, medium shot, warm"),
    "q49": ("The family resting upstairs under thick woollen blankets, warm light through the floor planks", "inside the low upper room of an old Kumaon stone house on a winter night, wooden ceiling beams, small shuttered window, a hill family resting close together under thick dark woollen blankets on a wooden plank floor, warm firelight from the ground floor showing through gaps in the planks, medium wide shot"),
    "q50": ("A family sleeping huddled close together under blankets", "a Kumaoni family sleeping huddled close together on a floor under coarse woollen blankets in a low-ceilinged room on a winter night, a child between the parents, dim warm light, medium shot, tender"),
    "q51": ("An English doctor walking up a mountain path with a porter", DOCTOR + ", walking up a steep Garhwal mountain path in 1850 behind a hill porter carrying a wooden medicine chest, wide shot"),
    "q52": ("A low dark room with people huddled close together", "a low, dark, smoky room of a Garhwal village house in 1850, several people huddled close together for warmth, a small window letting in thin light, faces half in shadow, medium shot"),
    "q53": ("The doctor writing notes by an oil lamp at night", DOCTOR + ", writing notes by an oil lamp at a camp table at night, a sheet of paper and an inkpot, medium close shot"),
    "q54": ("The Bhotia trader spinning wool as he walks behind his pack sheep", BHOTIA + ", walking on a mountain path behind a line of pack sheep and goats, spinning wool on a hand spindle as he walks, medium shot, steady rhythm"),
    "q55": ("A hand spindle turning, wool drawn from a bundle", "close view of weathered hands turning a wooden hand spindle, coarse grey wool drawn out from a bundle under the arm, close shot"),
    "q56": ("The Bhotia trader weaving a thick blanket at a simple loom by his tent", BHOTIA + ", sitting at a simple wooden loom outside a small tent on a mountain meadow in the late morning, weaving a thick grey-brown woollen blanket, pack sheep resting, medium shot"),
    "q57": ("A woollen blanket fastened at the shoulder with a large brass pin", "close view of a hill man's shoulder wrapped in a thick coarse woollen blanket fastened with a large brass pin, snow on the ground behind, his face out of frame, close shot"),
    "q58": ("Bundles of dry grass stacked in the forks of trees beside a house", "large bundles of dried grass and straw stacked high in the forks of bare trees beside a Kumaon village stone house in early winter, late afternoon light, medium wide shot"),
    "q59": ("A plain meal: dark finger-millet rotis and thick dal", "a simple meal on a brass plate in a Kumaon hill kitchen, dark brown finger millet rotis, a bowl of thick dark lentil soup, a little ghee, beside a clay hearth with glowing embers, close shot, warm"),
    "q60": ("A torch of resinous pine wood burning at night by a doorway", "a burning torch of resin-rich pine wood held up at night outside a hill house doorway, lighting snowy stone steps, the holder's face out of frame, close shot, flickering amber light"),
    "q61": ("Young wheat in rows on a hill terrace in early winter", "rows of young green wheat on a Kumaon hill terrace in early winter, a stone wall at the edge, cool light, wide shot"),
    "q62": ("Light snow over green wheat seedlings", "a light layer of snow over green wheat seedlings on a hill terrace, the green tips showing through, soft morning light, close to medium shot"),
    "q63": ("A thin, stunted rice and millet crop under a hard sky", "a thin, patchy, stunted rice and millet crop on Kumaon hill terraces under a hard pale sky in the autumn of 1907, bare patches of dry earth, wide shot, worry"),
    "q64": ("A hand crumbling dry soil on a bare terrace", "close view of a farmer's hand crumbling dry, cracked soil on a bare hill terrace where nothing has sprouted, close shot"),
    "q65": ("A farmer at the edge of his field looking up at grey clouds", "a Kumaoni farmer standing at the edge of his bare terraced field looking up at heavy grey clouds that bring no rain, his face turned away, wide shot, anxious"),
    "q66": ("Rain over the terraces, snow dusting the higher ridge", "rain falling over Kumaon hill terraces in January, a fresh dusting of snow on the higher ridge, villagers watching from a doorway, wide shot, relief"),
    "q67": ("Thin green wheat shoots breaking through damp soil", "close view of thin green wheat shoots breaking through dark damp soil on a hill terrace after rain, drops of water on the leaves, close shot, fragile hope"),
    "q68": ("Villagers working again in green fields in the winter sun", "Kumaoni villagers working again on green terraced fields in bright winter sun, women weeding, a man with a hoe, smiles, wide shot"),
    "q69": ("Withered young wheat on dry, cracked terraces in March", "withered, yellowed young wheat on dry cracked hill terraces under a harsh March sun, wide shot, loss"),
    "q70": ("Sacks of grain at a dusty depot at the foot of the hills", "sacks of grain stacked under a tin-roofed shed at a dusty market town at the foot of the Kumaon hills in the spring of 1908, a clerk with a ledger, medium wide shot, weary"),
    "q71": ("Tired hill men walking down a dusty road in the heat with empty sacks", "tired Kumaoni hill men walking down a dusty hill road in the heat with empty sacks over their shoulders, heat haze, wide shot, exhaustion"),
    "q72": ("Bare dusty feet on a hot stony path", "close view of bare dusty feet and worn leather sandals walking on a hot stony mountain path, heat haze, close shot"),
    "q73": ("A peach tree in pink blossom beside a stone house", "a peach tree in pink blossom beside a Kumaon stone house in March, thin late winter light, wide shot, beauty with unease"),
    "q74": ("An empty grain basket upturned at a doorway, petals on the ground", "an empty woven grain basket upturned at the doorway of a stone house, pink peach petals scattered on the ground, medium close shot, quiet"),
    "q75": ("A pot of green leaves boiling over a small fire", "a clay pot of green amaranth leaves boiling over a small wood fire, a woman's hands stirring with a wooden ladle, close shot"),
    "q76": ("A hand dropping a few grains into the pot of leaves", "close view of a hand dropping a small pinch of grain into a pot of boiling green leaves, close shot"),
    "q77": ("A woman grinding dried pumpkin slices on a stone", "a Kumaoni woman grinding dried pumpkin slices into flour on a flat stone quern in a courtyard, dried slices in a basket beside her, medium shot"),
    "q78": ("An empty Kumaon village today: old stone houses, broken doors, weeds", "an abandoned Kumaon hill village in the present day, old two-storey stone houses with slate roofs, wooden doors broken, weeds and young trees growing through the courtyards, the dark low doorway of a ground-floor cattle room, no people, overcast light, wide shot, melancholy"),
    "q79": ("Riuni in spring: smoke from the roofs, people arriving, peach blossom", LOWVILLAGE + " in March, thin smoke rising again from the roofs, families arriving on the path with baskets and cattle, a peach tree in blossom, wide shot, homecoming"),
    "q80": ("The family and their cattle climbing back up the path in spring, rhododendron in bloom", FAMILY + ", walking back up a mountain path in spring with their cattle and loads, red rhododendron trees in bloom, wide shot, hopeful morning light"),
    "q81": ("The old man smiling at his gate as the family arrives", OLDMAN + ", smiling at the gate of his stone house as " + FAMILY + ", arrives up the path in spring with loaded baskets, medium shot, warm"),
    "q82": ("A sick cow lying in a cattle shed, a worried villager kneeling beside it", "a sick hill cow lying on straw in a dim stone cattle shed in spring, a worried Kumaoni villager kneeling beside it with his hand on its neck, medium shot, sorrow"),
    "q83": ("An English missionary on a pony on the mountain path, villagers passing", "an English missionary of the 1900s in a dark coat and hat riding a hill pony up a mountain bridle path, seen from behind, Kumaoni villagers with loads passing him on their way down, medium wide shot"),
    # v4 additions
    "q85": ("A two-storey stone house at dusk, a dark low doorway below, lamplight upstairs", HOUSE + " at dusk in winter around 1901, the low dark doorway of the ground floor half open, warm lamplight in the small upper window, frost on the courtyard, medium wide shot, a quiet secret"),
    "q88": ("A tall old stone-and-timber Garhwal house in winter, smoke from the roof", "a tall old stone-and-timber Garhwal village house in winter, thin smoke rising from the slate roof, a low dark ground-floor doorway, frost on the courtyard, snow on the ridge behind, no people, wide shot, enduring"),
    "q89": ("Two streams of people coming down: one from snowy heights with sheep, one from terraced hills with cattle", "a wide panoramic view of the Kumaon Himalaya in early winter: from the snowy high valleys a line of people with pack sheep winds down, and from the terraced lower hills another line of families with cattle winds toward the forested plain below, wide shot, epic and calm"),
    "q91": ("A hill family at the edge of their bare winter terrace, watching others go down toward the plains", "a Kumaoni hill family standing at the edge of their bare winter terrace around 1889, watching a line of other families with cattle going down the path toward the plains far below, medium wide shot, left behind"),
    "q92": ("An abandoned courtyard today: a locked door, a dry tree", "a present-day abandoned Kumaon courtyard, a rusted lock on an old carved wooden door, a dry peach tree, weeds between the paving stones, no people, overcast light, medium shot, stillness"),
    "q93": ("A cart road winding past a prosperous hill village", "an unpaved cart road winding along a Kumaon ridge past a prosperous village of large stone houses with slate roofs around 1905, pine trees, a low stone parapet along the road, wide shot, clear light"),
    "q94": ("Masons building an ordinary stone house", "Kumaoni masons building an ordinary two-storey stone house around 1905, stacking dressed stones, wooden scaffolding, a slate pile beside them, medium shot"),
    "q95": ("A large fine stone house with carved wooden windows", "a large, fine two-storey Kumaon stone house of a prosperous family around 1905, deeply carved wooden windows and doors, a wide slate roof, a paved courtyard, medium wide shot, pride"),
    "q96": ("Two loaded wooden carts on the hill cart road, men walking beside them", "two loaded wooden carts on an unpaved hill cart road near Almora around 1905, sacks and bales of goods, Kumaoni men walking beside the carts, seen from behind, pine forest, medium wide shot"),
    "q97": ("Plough bullocks walking ahead down a cart road, carrying only small light bundles", "two plough bullocks walking ahead down a winding hill cart road in early November, carrying only small, light bundles, a man walking behind them with a bundle on his head, wide shot, morning light"),
    "q98": ("A family walking behind their cattle, everyone carrying household goods on the head", "a Kumaoni family walking down a hill cart road in early November, the man, the woman and even the small children carrying bundles of bedding, brass pots and baskets on their heads, medium shot, determined"),
    "q99": ("An infant tied safely onto a baggage pony among the bundles", "a small infant wrapped in wool tied safely among bundles on the back of a baggage pony walking down a mountain path, a mother's hand on the load, close to medium shot, tender"),
    "q100": ("A young hill man carrying his old father on his back down the path", "a sturdy young Kumaoni hill man carrying his frail old father, bare-headed and clean-shaven, wrapped in a brown blanket, on his back down a steep mountain path, seen from the side, other travellers behind, medium shot, devotion"),
    "q101": ("A Bhotia drove of laden sheep and goats coming down a forest road in dust, bells on their necks", "a drove of laden Bhotia sheep and goats coming down a forest road in a cloud of dust, small bells on the animals' necks, drovers in long woollen coats whistling, sunlight through pine trees, wide shot"),
    "q102": ("A long mountain road full of groups going down", "a long mountain road seen from above in early November, groups of families with loads and cattle spread along it going down toward the plains, wide shot, morning haze"),
    "q103": ("Bhotia women weaving and spinning at a winter camp", BHOTIA_W + " weaving on simple looms and spinning wool outside tents at a winter camp by a river, children beside them, flocks resting, afternoon light, medium shot"),
    "q104": ("A separate cowshed built beside a stone house", "a small separate stone cowshed with a slate roof built beside a two-storey Garhwal stone house around 1910, cattle inside the shed, the house's ground floor used for storage, medium wide shot"),
    "q106": ("A householder giving the family priest a folded quilt and a blanket", "a Kumaoni householder handing a folded cotton quilt and a woollen blanket to a clean-shaven, bare-headed elderly family priest in a white dhoti and an off-white shawl in a stone courtyard on a winter morning around 1905, medium shot, respectful"),
    "q107": ("A thick quilt with simple stitching folded on a wooden chest", "close view of a thick cotton-filled quilt with simple running stitches, folded on an old carved wooden chest in a dim stone room, warm side light, close shot"),
    "q108": ("The old stone fort-palace of the Chand rajas on a hilltop at dusk", "the old stone fort-palace of the Chand rajas of Kumaon on a hilltop at dusk, a carved stone gateway, pine forest below, no people, wide shot, faded grandeur"),
    "q110": ("The first wave up close: laden pack sheep coming down from the snows", "close view of a line of laden pack sheep and goats with small twin saddle bags coming down a stony high path at the start of winter, first snow on the slopes behind, medium close shot, steady"),
    "q111": ("A Bhotia trader bargaining at a summer mart tent on the Tibetan side", BHOTIA + ", bargaining beside bales of wool and sacks of salt at a summer trading camp of tents on a bare high plateau, yaks resting far behind, medium shot, busy"),
    "q112": ("An officer's hand writing in a field notebook, a camp blurred behind", "close view of an Englishman's hand writing with a pen in a leather field notebook on a camp table, a blurred winter camp of tents and smoke behind, the page unreadable, close shot"),
    "q113": ("Two young Bhotia women laughing by the fire", "two young Bhotia women in dark woollen robes and silver ornaments laughing together by a camp fire at night, warm firelight on their faces, close shot, joyful and respectful"),
    "q114": ("Hands gripping the corner of a long white sheet snapping in the wind", "close view of two hands gripping the corner of a long white sheet snapping in the mountain wind, the blue valley far below, close shot"),
    "q115": ("A loaded cart arriving at a bustling foothill market", "a loaded wooden cart arriving at a bustling foothill market town around 1905, men unloading sacks, traders' stalls, dust in the sunlight, medium wide shot"),
    "q116": ("Back in the hills in April: reaping the wheat sown before they left", "Kumaoni men and women reaping golden wheat with sickles on a terraced hill field below their stone village in April, bundles from the journey resting at the edge of the field, wide shot, warm"),
    "q118": ("Seen over a rider's shoulder: villagers with loads coming down the path", "seen over the shoulder of a rider on a hill pony, a stream of Kumaoni villagers with loads, children and cattle coming down the bridle path toward him in early November, medium wide shot"),
    "q119": ("Small brass bells on a goat's neck, dust in the sunlight", "close view of small brass bells hanging on the neck of a laden pack goat walking down a forest road, dust glowing in the sunlight, close shot"),
    "q120": ("Men tying a roof of leaves onto a branch shelter", "two Kumaoni men tying a roof of leaves and thatch onto a frame of branches for a winter shelter in the Bhabar forest, medium shot"),
    "q121": ("Today: cattle inside the ground floor of an old hill house, a small cooking fire beside them", "present day, the dim ground floor of an old Garhwal stone house in winter, two cows inside on straw, a woman tending a small cooking fire in a corner, smoke rising to the wooden ceiling, medium shot, real and quiet"),
    "q122": ("The English doctor arriving at a small Garhwal village of low stone houses", DOCTOR + ", arriving at a small Garhwal village of low stone houses in 1850, villagers watching from low doorways, wide shot"),
    "q123": ("A stack of finished thick woollen blankets at a camp", "a stack of finished thick grey-brown woollen blankets beside a simple loom at a Bhotia camp, a ball of wool and a spindle on top, medium close shot"),
    "q124": ("An elderly priest's hands receiving a folded quilt", "close view of an elderly priest's hands receiving a folded cotton quilt from a householder's hands, a stone courtyard behind, winter light, close shot"),
    "q126": ("A nearly empty grain basket in a dim room in the autumn of 1907", "a nearly empty woven grain basket in a dim stone storeroom in the autumn of 1907, a few grains at the bottom, an empty brass measure beside it, close to medium shot, worry"),
    "q127": ("Raindrops and wet snowflakes falling on dark terrace soil", "close view of raindrops and wet snowflakes falling on dark terrace soil, a few drops caught on a stone wall, close shot, relief"),
    "q128": ("A queue of tired hill men with folded papers outside a grain shed in the heat", "a long queue of tired Kumaoni hill men holding folded grain orders outside a tin-roofed grain shed at the foot of the hills in the heat of 1908, medium wide shot, weary"),
    "q129": ("Silver coins in an open palm over an empty brass plate", "close view of a few silver rupee coins in an open palm held over an empty brass plate, dim light, close shot, helpless"),
    "q130": ("Plough cattle walking in front down a mountain road, the family's loads behind", "close to medium view of two plough bullocks walking in front down a stony mountain road in early November, a family behind them with bundles on their heads, morning light, medium shot"),
    "q131": ("Coarse salt poured from a saddle bag into a villager's brass bowl", "close view of coarse grey salt being poured from a small woollen saddle bag into a villager's brass bowl, a pack sheep's flank beside it, close shot"),
    "q132": ("Bullocks' hooves on the cart road, small light bundles on their backs", "close view of two plough bullocks' legs and hooves on a dusty hill cart road, small light bundles tied on their backs, close shot"),
    "q133": ("A small girl steadying a bundle on her head with both hands", "a small Kumaoni girl of about seven steadying a bundle of bedding on her head with both hands as she walks down a hill road behind her family, medium close shot, determined"),
    "q134": ("Hill men ploughing a green field in the Bhabar in winter", "two Kumaoni hill men ploughing a field with bullocks at the edge of the sal forest in the Bhabar in winter sun, green crops in the next field, wide shot"),
    "q135": ("A sack of salt and a bolt of cloth tied onto a pony for the climb home", "close view of a sack of salt and a bolt of cotton cloth being tied onto a hill pony at a foothill market, hands pulling the rope tight, medium close shot"),
    "q136": ("The doorway of a separate cowshed, cattle inside, the house beyond", "the open doorway of a small separate stone cowshed with cattle inside on straw, a two-storey Garhwal stone house beyond it across a paved courtyard, around 1910, medium shot"),
    "q137": ("Old Garhwal village rooftops in winter today, smoke rising", "present day, the slate rooftops of an old Garhwal hill village in winter seen from above, thin smoke rising from a few houses, snow on the ridge behind, wide shot"),
    "q138": ("Children asleep between their parents under one blanket in a low room", "two small children asleep between their parents under one thick woollen blanket in a low dark room of a Garhwal village house in 1850, a small window with thin light, medium close shot, tender"),
    "q139": ("A shepherd on a high meadow with his flock, spindle turning", BHOTIA + ", standing on a high meadow with his flock of sheep around him, spinning wool on a hand spindle, snow peaks behind, wide shot"),
    "q140": ("A hand passing the shuttle through coarse wool on a simple loom", "close view of a weathered hand passing a wooden shuttle through coarse grey-brown wool on a simple loom, close shot"),
    "q141": ("A pot of dark gahat dal on a clay hearth", "close view of a small brass pot of thick dark gahat dal simmering on a clay hearth with glowing embers, close shot, warm"),
    "q142": ("A bowl of dark millet porridge on a plank floor", "close view of a plain bowl of dark finger-millet porridge on a wooden plank floor beside a clay hearth, dim light, close shot"),
    "q143": ("The same terrace in April: ripe wheat, a sickle at the edge", "a Kumaon hill terrace of ripe golden wheat in April, a sickle resting on the stone wall at the edge, clear light, wide shot"),
    "q144": ("Heavy grey clouds over a dry ridge, no rain falling", "heavy grey clouds over a dry Kumaon ridge and bare brown terraces, no rain falling, a single bare tree, wide shot, waiting"),
    "q145": ("Today: a grandmother telling stories to her grandchildren by a hearth", "present day, an old Kumaoni grandmother in a shawl telling stories to two grandchildren by a hearth in a hill house on a winter evening, warm firelight, medium shot"),
    "q146": ("A shut stone house at night, warm light under the door", "a shut two-storey Kumaon stone house at night in deep winter, warm firelight showing under the wooden door and through the cracks of a small shutter, frost on the steps, medium shot, quiet"),
    "q147": ("The old man at his gate, watching the family go down the path in November", OLDMAN + ", standing at the gate of his stone house in Riuni in early November 1901, seen from behind, watching " + FAMILY + ", walk away down the mountain path with loaded baskets and their cattle, medium wide shot, quiet farewell"),
    "q105": ("The same kind of stone house at first light, frost on the terraces, thin smoke", "a lone Kumaon stone house at first light after a deep winter night, frost on the slate roof and the terraces around, thin smoke rising from the roof, pale cold dawn sky, wide shot, the night survived"),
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
            keys = [k.strip() for k in asset.split("+")]   # "q37 + q109": a long line cuts halfway to a second picture (frame2)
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
                     or " · ".join(p[2] for p in pr.get("places", [])))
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
        "title": "100 saal pehle sardi aate hi pahad ke poore gaon kahan chale jaate the?",
        "alt_titles": ["100 साल पहले सर्दी आते ही पहाड़ के पूरे गाँव कहाँ चले जाते थे?",
                       "जब हर सर्दी पहाड़ के गाँव ख़ाली हो जाते थे"],
        "channel": "jadtak", "language": "hi-Latn (Hinglish on screen, Devanagari to the voice)", "band": "short", "target_minutes": 11,
        "question": "Sardi aate hi pahad ke gaon kahan chale jaate the, aur jo ruk gaye unhone sardi kaise kaati?",
        "answer": "Har sardi do badi lehrein neeche utarti thin: Tibet ki seema ke Bhotia November mein apne barf se dhake gaon chhodkar neeche deron mein aate, aur Riuni jaise neeche ke gaon se parivaar apne Bhabar ke khet jotne utar jaate. Zyadatar log phir bhi pahad mein rukte: goth ke upar, ek-doosre se sat kar, haath ki buni oon odhkar; aur jab sardi ki baarish na aati, toh unhe bhi anaaj ke liye neeche hi utarna padta.",
        "gain": "Pahad ne sardi se ladna nahi, uske saath chalna seekha tha: jo ja sakte the woh neeche utre, aur jo ruke unhone ghar aur ek-doosre ko sardi ke hisaab se dhaala.",
        "ledger": "pahad-ki-sardi-100-saal-pehle-ledger.md", "references": ["V1", "V2", "V3", "V4"], "end_screen": 20,
        "status": "v9 approved by the owner (9 Dec 2026); production waits for the OK on paid pictures and voice; end screen recommends the Neem Karoli Baba video",
        "sources": ["H. G. Walton, Almora: A Gazetteer, 1911", "H. G. Walton, British Garhwal: A Gazetteer, 1910",
                    "E. T. Atkinson, The Himalayan Districts of the North-Western Provinces, vols II and III, 1884 and 1886",
                    "Dr. Renny, Notes for a Report on the Mahamurree in Gurhwal, 1849-50, in Official Reports on the Province of Kumaon, 1851",
                    "E. S. Oakley, Holy Himalaya, 1905", "C. A. Sherring, Western Tibet and the British Borderland, 1906",
                    "N. P. Dhobekar and J. Gupta, Journal of the Indian Institute of Architects, June 2022",
                    "PTI, 734 villages depopulated, 9 Dec 2018"],
        "lines": lines})
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    used = sorted({l[f].split("/")[1] for l in lines for f in ("frame", "frame2") if l.get(f)})
    (P / "art").mkdir(exist_ok=True)
    (P / "art/frames-prompts.json").write_text(json.dumps({k: STYLE + PICS[k][1] for k in used}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["say"].split()) for l in lines), "spoken words;", len(used), "pictures")


if __name__ == "__main__":
    main()
