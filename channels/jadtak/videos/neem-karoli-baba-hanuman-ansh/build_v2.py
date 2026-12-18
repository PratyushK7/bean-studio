"""Builds script.json (v2, jadtak-documentary) from script-v2-source.txt and the picture plan below.
Existing frames are reused by key; new frames (n..) carry their image prompt (composition only) and are saved as
art/frames-v2/<key>.png. Run: python build_v2.py"""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parent
STYLE = ("Create an image. 16:9 cinematic realistic still for a Hindi documentary. Style: realistic film still, 35mm lens, natural light, "
         "shallow depth of field, soft film grain, muted colour grade with deep forest greens, earthy browns and warm cream highlights, "
         "one small warm amber light source. Quiet, respectful, dignified documentary mood. No text, no letters, no logos, no watermark, "
         "no borders, no halo, no glowing effects, no added religious symbols. Scene: ")
NKB = "Neem Karoli Baba (Maharaj-ji), the Indian saint of Kainchi Dham, wrapped in his plain checked woollen blanket"

OLD = {  # key: (path under art/, what is on screen)
    "L001": ("frames/L001-cinema-dusk", "A small-town cinema at dusk, people at the entrance"),
    "L015": ("frames/L015-kumaon-hills-dawn", "Kumaon hills at first light, mist in the valleys"),
    "L017": ("frames/L017-thesis-pages", "Old printed pages, a finger tracing a line"),
    "L025": ("frames/L025-hill-road-temple", "A hill road winding to a small temple among pines"),
    "L028": ("frames/L028-ashram-gate", "An ashram gate seen from the road, morning light"),
    "L037": ("frames/L037-hanuman-image-shrine", "A stone Hanuman image in a hillside shrine, slow push"),
    "L038": ("frames/L038-hanuman-niche-lamps", "Hanuman in a temple niche with oil lamps"),
    "L041": ("frames/L041-three-books", "A stack of old books on a wooden table"),
    "L054": ("frames/L054-pen-on-diary", "A pen resting on an open diary"),
    "L057": ("frames/L057-library-shelf", "A quiet library shelf, a book half pulled out"),
    "L058": ("frames/L058-path-dusk-lamp", "A hillside path at dusk, a lamp lit in the distance"),
    "L067": ("frames/L067-man-thoughtful-face", "A thoughtful man's face, hands folded"),
    "L070": ("frames/L070-community-feeding", "A crowd seated in rows for a community meal, evening light"),
    "L071": ("frames/L071-kitchen-pots", "Huge cooking pots and ladles in a courtyard kitchen"),
    "L084": ("frames/L084-glasses-on-book", "Reading glasses on an open book"),
    "L089": ("frames/L089-banyan-roots", "Roots of an old banyan tree going down into dark soil"),
    "L090": ("frames/L090-train-dusk", "A train crossing a plain at dusk"),
    "L102": ("frames/L102-terrace-readers", "A few people seated on a terrace around a reader"),
    "L105": ("frames/L105-footbridge-mist", "A narrow footbridge over a misty river"),
    "L115": ("frames/L115-hands-copper-water", "Hands receiving water poured from a copper vessel"),
    "L121": ("frames/L121-lamps-corridor", "A line of lamps lit along a temple corridor"),
    "L124": ("frames/L124-courtyard-dawn", "A quiet temple courtyard at dawn"),
    "L134": ("frames/L134-road-traffic", "A mountain road crowded with vehicles"),
    "L150": ("frames/L150-lamp-hills-dawn", "A lit lamp with hills in soft focus behind"),
    "T01": ("test-frames/01-baba-portrait", "Portrait of Neem Karoli Baba in his blanket"),
    "T02": ("test-frames/02-baba-kainchi-cot", "Neem Karoli Baba on a wooden cot at Kainchi"),
    "T03": ("test-frames/03-baba-with-professor", "Neem Karoli Baba speaking with a visitor"),
    "T04": ("test-frames/04-hillside-temple-dawn", "A hillside temple at dawn"),
    "T05": ("test-frames/05-oil-lamp-hall", "An oil lamp flickering in a dark hall"),
}

NEW = {  # key: (what is on screen, prompt body after the style line)
    "n01": ("A lone Western traveller on a Himalayan mountain road at dawn",
            "a lone American man in his mid thirties with a canvas shoulder bag walking up a winding Himalayan mountain road at dawn in 1967, seen from behind and slightly to the side, pine trees and layered blue ridges, wide shot, quiet searching mood"),
    "n02": ("An empty 1960s university lecture hall, afternoon light",
            "an empty wood-panelled American university lecture hall in the early 1960s, rows of wooden seats, a chalkboard with faint diagrams, late afternoon light through tall windows, wide shot, still and serious"),
    "n04": ("A young American sadhu with long hair and beads in a Kathmandu street",
            "a tall young American man with long wild hair and a beard, wearing simple white Indian clothes and rudraksha beads, standing in a narrow old Kathmandu street with carved wooden windows in 1967, medium shot, warm morning light"),
    "n05": ("A young Western man bowing at the feet of the saint on a cot",
            "a young Western man with long hair kneeling and bowing his head at the feet of " + NKB + ", who sits on a low wooden cot on a hill temple veranda, a second Western man standing back watching, warm afternoon light, medium wide shot"),
    "n06": ("A man sitting alone under a sky full of stars in the hills",
            "a man sitting alone on a stone wall at night in the Himalayan foothills, seen from behind, looking up at a sky dense with stars and the Milky Way, dark pine silhouettes, cold blue night, wide shot, lonely and reflective"),
    "n07": ("Close on a shaken American man's face, eyes wet",
            "close-up of an American man in his thirties with short dark hair, eyes wide and wet, face caught between shock and tears, soft side light on a temple veranda, very shallow depth of field, intimate"),
    "n08": ("A few small white pills in an open palm",
            "close-up of a few small white pills in an open palm held out toward an elderly man's hands wrapped in a checked woollen blanket, soft warm light, shallow depth of field, tense stillness"),
    "n09": ("A Western man in white kurta and shawl in a temple courtyard, seen from behind",
            "a Western man with a beard in a white kurta and an Indian shawl standing in a simple hill temple courtyard, seen from behind, looking toward the shrine, morning light, wide shot, a new beginning"),
    "n10": ("Young Western travellers with backpacks walking up a hill road to a temple",
            "a small group of young Western travellers from the early 1970s with backpacks and long hair walking up a hill road toward a small white temple among pines, seen from behind, golden light, wide shot"),
    "n11": ("A north Indian village house around 1900, mud walls and courtyard",
            "a north Indian village house around the year 1900, thick mud walls, a tiled roof, a swept courtyard with a tulsi plant and brass pots, early morning light and woodsmoke, wide shot, simple and quiet"),
    "n12": ("A small boy meditating alone under a tree in a forest clearing",
            "a small Indian boy of about eight sitting cross-legged alone under a large tree in a forest clearing, eyes closed, hands in his lap, shafts of sunlight through leaves, medium wide shot, calm and unusual"),
    "n13": ("Marigolds, red thread and brass vessels of a village wedding",
            "close-up of marigold garlands, red sacred thread and small brass vessels arranged on a wooden plank for a village wedding ritual in old north India, warm lamp light, shallow depth of field"),
    "n14": ("A boy with a blanket on his shoulder walking away on a dusty road at dawn",
            "a teenage Indian boy with a folded woollen blanket over his shoulder and a wooden staff in his hand walking away down a dusty village road at dawn, seen from behind, fields and a lone tree, long shadows, wide shot"),
    "n15": ("A young ascetic sitting waist-deep in a village pond in mist",
            "a young Indian ascetic with a shaved head sitting waist-deep in still water in a village pond in Gujarat, eyes closed, morning mist over the water, a small stone shrine with a saffron Hanuman image on the bank, wide shot, serene"),
    "n16": ("Leaf plates of halwa, laddoo and kheer on the steps of a pond",
            "leaf plates heaped with halwa, laddoos and kheer set out on the stone steps of a village pond, villagers' hands reaching in, soft morning light, close medium shot, abundance"),
    "n17": ("A low cave entrance under a small village temple, a lamp inside",
            "a low dark cave entrance dug into the earth beneath a small whitewashed village temple in Uttar Pradesh, a single oil lamp glowing deep inside, dusk, medium shot, secret and still"),
    "n18": ("An ascetic sitting between fires under the hot sun",
            "a thin Indian ascetic sitting cross-legged between four small fires on dry ground under a harsh white summer sun, heat haze rising, wide shot, severe and intense"),
    "n19": ("A young villager with a clay pot of milk at a dark cave mouth",
            "a young north Indian village man in a dhoti carrying a clay pot of milk, hesitating at the dark mouth of an underground cave, lamp light on his face, medium shot, nervous curiosity"),
    "n20": ("The saint meditating in a dark cave, large snakes coiled on him",
            "a younger " + NKB + ", meditating in a dark underground cave lit by a single lamp, eyes closed, large snakes coiled calmly over his shoulders and chest, deep shadows, medium shot, eerie stillness"),
    "n22": ("A sadhu seated in a colonial first-class railway compartment",
            "the interior of an early twentieth century Indian first-class railway compartment with leather seats and wooden panels, a sadhu wrapped in a woollen blanket seated calmly by the window, a uniformed conductor in the doorway, warm light, medium shot"),
    "n23": ("A sadhu sitting calmly on a small rural railway platform, steam engine behind",
            "a sadhu wrapped in a woollen blanket sitting calmly on the bare edge of a small rural Indian railway platform, a halted steam train behind him with railwaymen gathered at the engine, early twentieth century, wide shot, quiet standoff"),
    "n24": ("Steam engine wheels and hissing steam, close",
            "close-up of the wheels and pistons of an old steam locomotive at a rural Indian platform, steam hissing out, railwaymen's boots beside it, early twentieth century, dramatic side light"),
    "n25": ("A weathered hand holding out old railway tickets",
            "close-up of a weathered hand emerging from a woollen blanket holding out several small old cardboard railway tickets, a uniformed official's hands in soft focus, warm light, shallow depth of field"),
    "n27": ("A village lane shaded by many neem trees",
            "a narrow north Indian village lane on rising ground shaded by dozens of tall neem trees, dappled sunlight on the dust, a bullock cart in the distance, wide shot, peaceful"),
    "n28": ("A small village barber shop at afternoon",
            "a tiny open-fronted village barber shop in north India in the mid twentieth century, a wooden chair, a small mirror, a brass bowl and razor on a shelf, afternoon sun through the doorway, medium wide shot"),
    "n29": ("The saint in the barber's chair, foam on half his face",
            NKB + ", rising from a wooden barber's chair with shaving foam still on one half of his face, the startled young barber holding a straight razor, small village shop, afternoon light, medium shot"),
    "n31": ("A weathered hand holding coins out to a young man at a remote stop",
            "close-up of a weathered hand holding out coins to a tired young Indian man at a remote rural bus stop at dusk, the giver's face out of frame, dust in the low light, shallow depth of field"),
    "n32": ("A father holding his grown son's hands in a village courtyard",
            "an older Indian father in a turban holding the hands of his grown son, a young man in simple sadhu clothes, in a village courtyard, emotional, soft evening light, medium shot"),
    "n33": ("A village household: children, a cot, brass vessels",
            "a north Indian village household in the 1930s, two small boys and a little girl playing near a charpai, brass vessels by the hearth, a woman's hands at work, warm afternoon light, wide shot"),
    "n34": ("Aerial view of a mountain road with two hairpin bends like open scissors",
            "aerial view of a narrow mountain road in the Kumaon hills making two sharp hairpin bends that together look like an open pair of scissors, pine forest, a small river below, soft morning light"),
    "n35": ("An empty river valley with pines, no buildings",
            "an empty forested river valley in the Kumaon hills with a small clear river and pine trees and no buildings at all, early morning mist, wide shot, silence"),
    "n36": ("A huge iron kadhai of golden ghee, puris frying, steam",
            "a huge iron kadhai over a wood fire filled with shimmering golden ghee, puris puffing up, steam rising, volunteers' hands with large slotted spoons, close medium shot, warm firelight"),
    "n37": ("An old jeep on a mountain road, a small framed photo of the saint on the dashboard",
            "an old 1970s green jeep parked on a mountain road in India, through the windscreen a small framed photograph of " + NKB + " on the dashboard, morning light, medium shot"),
    "n38": ("A young American couple in Indian clothes sitting on a temple floor, seen from behind",
            "a young American couple in simple Indian clothes, the man with long hair and a beard, sitting on the stone floor of a hill temple veranda, seen from behind, facing an elderly saint on a cot in soft focus, warm light"),
    "n39": ("The saint laughing on his cot, pointing at a young bearded Western man",
            NKB + ", laughing heartily on a wooden cot and pointing at a young bearded Western man sitting before him, temple veranda, warm afternoon light, medium shot, playful"),
    "n40": ("A vaccination needle and a child's arm in an Indian village, 1970s",
            "close-up of a health worker's hands giving a vaccination to a child's arm in an Indian village in the 1970s, the mother's hand on the child's shoulder, soft daylight, shallow depth of field"),
    "n41": ("Health workers walking between village huts with vaccine boxes, 1970s",
            "a team of Indian and foreign health workers in 1970s clothes walking between mud huts in a village carrying metal vaccine boxes, dust and sunlight, wide shot"),
    "n42": ("A cup of tea on a government office desk with files",
            "a cup of tea in a saucer on a cluttered 1970s Indian government office desk with stacks of files and a rotary phone, a ceiling fan shadow, warm light, close medium shot"),
    "n43": ("An old cheque on a wooden table",
            "close-up of an old 1970s paper cheque on a wooden table beside a fountain pen, details soft and unreadable, warm lamp light, shallow depth of field"),
    "n44": ("A folded checked woollen blanket on a wooden cot",
            "a folded checked woollen blanket resting on a plain wooden cot in a simple room, a single shaft of light from a small window, still life, medium close shot"),
    "n45": ("An elderly couple in a small north Indian home, 1940s, lamp light",
            "an elderly north Indian couple in a small home in the 1940s, sitting close together near a kerosene lamp, worried faces, mud walls and a small shrine, night, medium shot"),
    "n46": ("Soldiers in a jungle trench at night, distant flashes",
            "soldiers of the British Indian Army in a jungle trench in Burma at night during the Second World War, distant muzzle flashes through the trees, smoke, dark green and orange light, wide shot, chaos, no gore"),
    "n47": ("The saint lying on a charpai under a checked blanket in a dim room",
            NKB + ", lying on a charpai under the blanket in a dim small room at night, face hidden, the blanket tense as if in pain, a kerosene lamp low, medium shot, unsettling"),
    "n48": ("An old man holding a tightly rolled blanket at dawn",
            "an elderly Indian man holding a tightly rolled checked woollen blanket in both arms in a doorway at dawn, puzzled and careful, soft blue morning light, medium shot"),
    "n49": ("An old man walking toward the Ganga at dawn carrying a heavy bundle",
            "an elderly Indian man walking down stone ghat steps toward the Ganga at dawn carrying a heavy rolled blanket that bends his back, mist on the river, wide shot from behind"),
    "n50": ("A rolled blanket floating away on the Ganga at dawn",
            "a rolled checked woollen blanket floating away on the calm Ganga at dawn, mist, the far bank faint, low angle near the water, wide shot, quiet"),
    "n51": ("A young soldier at a village door, his mother's hands on his face",
            "a young Indian soldier in a 1940s khaki uniform standing at the door of a small home, his elderly mother's hands on his face, his father behind, evening light, medium shot, relief and disbelief"),
    "n52": ("A stack of new blankets offered at a temple, marigolds",
            "a stack of new folded woollen blankets offered at a hill temple, marigold garlands on top, devotees' hands placing one more, soft daylight, close medium shot"),
    "n54": ("The saint holding the hand of a professor in glasses, close on hands",
            "close-up of the hand of " + NKB + " firmly holding the hand of an Indian professor in his fifties wearing glasses and a white kurta, the professor's surprised face in soft focus, warm afternoon light"),
    "n55": ("Golden light flooding a simple room, dust in the air",
            "golden afternoon light flooding a simple ashram room through a doorway, glowing dust in the air, an empty wooden cot in the light, dreamlike, wide shot"),
    "n56": ("A 1970s Indian doctor's clinic, stethoscope on the desk",
            "a 1970s Indian heart doctor's clinic in Agra, a stethoscope and an old ECG paper on a wooden desk, a chair waiting, afternoon light through blinds, medium shot"),
    "n57": ("A dim hospital corridor at night, 1970s India",
            "a dim hospital corridor at night in 1970s India, a single bulb, white walls, an empty wooden bench, a door left ajar with light inside, wide shot, hushed"),
    "n58": ("An oxygen mask lying on a white hospital sheet",
            "close-up of an old 1970s oxygen mask lying on a white hospital sheet beside a still hand wrapped in a checked woollen blanket edge, soft cold light, shallow depth of field"),
    "n59": ("A young man with long hair and a backpack at an Indian railway station, 1974, from behind",
            "a nineteen-year-old American with long hair and a backpack standing on a crowded Indian railway station platform in 1974, seen from behind, porters and steam, hot hazy light, wide shot"),
    "n60": ("A town hall stage with two chairs before an audience, silhouettes",
            "a modern corporate town hall stage with two chairs and a large screen before an audience, everyone in silhouette from behind, bright stage light, wide shot"),
    "n61": ("Pilgrims crowding a hill temple gate, seen from behind",
            "a crowd of pilgrims at the gate of a hill temple in the Kumaon hills, seen from behind, families and a young couple holding a small child, marigolds and bells, daylight, wide shot"),
}


def main():
    lines, chapter = [], None
    for raw in (P / "script-v2-source.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"): continue
        if raw.startswith("@CH|"): chapter = raw[4:].strip(); continue
        f = [x.strip() for x in raw.split("||")] + [""] * 6
        text, kind, asset, facts, beat, extra = f[:6]
        l = {"text": text, "kind": kind}
        if chapter: l["chapter"] = chapter; chapter = None
        if kind == "still":
            if asset in OLD: l["frame"], l["visual"] = OLD[asset]
            else:
                l["frame"] = f"frames-v2/{asset}"; l["visual"] = NEW[asset][0]; l["prompt"] = STYLE + NEW[asset][1]
        else:
            card = json.loads(asset); l["card"] = card
            pr = card.get("props", {})
            words = pr.get("text") or pr.get("title") or pr.get("big") or pr.get("word") or " · ".join(pr.get("items", [])) or "map"
            l["visual"] = f"{card['type']} card: {words}"
        if facts: l["facts"] = [x.strip() for x in facts.split(",") if x.strip()]
        if beat: l["beat"] = beat
        for kv in extra.split():
            k, v = kv.split("="); l.setdefault(k, []).append(v)
        # one spoken sentence per line: a still line with several sentences becomes several lines on the same picture
        parts = re.split(r"(?<=[।?])\s+(?=\S)", text) if kind == "still" and '"' not in text else [text]
        for i, part in enumerate(parts):
            x = dict(l, text=part)
            if i: x.pop("chapter", None); x.pop("opens", None)
            if i < len(parts) - 1: x.pop("closes", None)
            lines.append(x)
    doc = {"title": "क्या नीम करोली बाबा सच में हनुमान जी थे?", "alt_titles": ["नीम करोली बाबा: हनुमान जी का अंश?", "जिसने ख़ुद को कभी हनुमान नहीं कहा"],
           "channel": "jadtak", "language": "hi", "band": "standard", "target_minutes": 20,
           "question": "क्या नीम करोली बाबा सच में हनुमान जी थे?",
           "answer": "जितना लिखा मिलता है, उसमें बाबा ने ख़ुद को कभी हनुमान नहीं कहा; वे लोगों को हनुमान जी की तरफ़ भेजते रहे। यह मान्यता उनके भक्तों के अनुभवों से बनी, और किसी के दिव्य होने का फ़ैसला इतिहास नहीं, आस्था करती है।",
           "gain": "बाबा ने ख़ुद को कभी हनुमान नहीं कहा; उन्होंने लोगों को हनुमान जी की तरफ़ भेजा, और यही बात उन्हें इतने लोगों के लिए हनुमान बना गई।",
           "ledger": "neem-karoli-baba-hanuman-ansh-ledger.md", "references": ["RZ", "SM", "AG"],
           "status": "v2 draft (jadtak-documentary), 19 Nov 2026; v1 (approved 18 Nov) is in v1/",
           "sources": ["Langmuur, Becoming the Breath of Ram, PhD thesis, University of Kent, 2010", "Ram Dass, Be Here Now, 1971 (via the thesis)",
                       "Ram Dass comp., Miracle of Love, 1979/1995 (via the thesis and Patrika)", "Dada Mukerjee, By His Grace, 1990 (via maharajji.love)",
                       "Jaya Prasada, Sri Siddhi Ma, Penguin 2022 (excerpt)", "The Brilliants, interview 2005 (via the thesis)",
                       "NPR / Business Insider, Facebook town hall, 27 Sep 2015", "ThePrint, 7 Oct 2026", "Reference documentaries: RAAAZ, Shyam Meera Singh, Anant Gatha"],
           "lines": lines}
    (P / "script.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    new = sorted({l["frame"] for l in lines if l.get("frame", "").startswith("frames-v2/")})
    (P / "art/frames-v2-prompts.json").write_text(json.dumps({k.split("/")[1]: NEW[k.split("/")[1]][1] and STYLE + NEW[k.split("/")[1]][1] for k in new}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lines), "lines;", sum(len(l["text"].split()) for l in lines), "words;", len(new), "new pictures to make")


if __name__ == "__main__":
    main()
