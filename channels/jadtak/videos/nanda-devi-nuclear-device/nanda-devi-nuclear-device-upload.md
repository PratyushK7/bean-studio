# Upload notes: Nanda Devi par khoya CIA ka nuclear device

**Video:** `cut/final-v7-master.mp4` (1920×1080, 30 fps, 12:07, −14 LUFS).
- It's the v5 script with the bansuri motif, on the v4 voice sped up 8%.
- If the voice is re-recorded, follow "After the new voice" at the end. The video file, the chapter times and the captions
  then change; nothing else here does.

**Subtitles:** `voice/nanda-devi-nuclear-device-held.srt` (Hinglish, timed to the video's pauses).
- Upload it as a caption track, never burned in.
- Don't use `voice/nanda-devi-nuclear-device.srt`: it's the original-speed take with no pauses.

The upload itself is yours; I don't run it.

## Title and thumbnail

Competitors on this exact story were checked through the reference videos (`research/reference-transcripts/`):

| Channel | Views |
|---|---|
| Ankit Inspires India | 1.7M |
| StudyIQ | 1.2M |
| The Lallantop | 238k |
| Khabargaon | 172k |

- **Titles:** every one names CIA and "nuclear", with Nanda Devi or the Himalaya, and the best add "60 साल", "खोया" or
  "आज भी".
- **Thumbnails:** big Hindi text, the peak, and one glowing nuclear object (Khabargaon's glowing pellet).

Ours keep those words but bet on the payoff they don't have: the machine still warm under the ice. Pahad's thumbnail drew a
4.8% CTR with the same style (ChatGPT art plus code text). The CIA emblem is not used; it's another organisation's mark.

The art is in `thumbnail/gpt/images/002..004.png`; the video's device sheet was attached so the machine matches the video.
The code text comes from `thumbnail/thumb.html?v=1..3`, and the finished files are in `thumbnail/final/`.

| | Thumbnail | Bets on | Title |
|---|---|---|---|
| A (publish with this) | `A-aaj-bhi-garam.jpg`: "CIA · 1965" / "बर्फ़ के नीचे" / "आज भी गरम?" over the machine glowing in the glacier | the payoff nobody else shows | 60 साल से हिमालय की बर्फ़ में खोया है CIA का न्यूक्लियर डिवाइस \| Nanda Devi Mystery |
| B | `B-60-saal-laapata.jpg`: "60 साल से लापता" / "न्यूक्लियर डिवाइस" over Nanda Devi with the machine glowing on its ledge | the competitors' winning layout | CIA ने हिमालय में खो दिया न्यूक्लियर डिवाइस, आज तक नहीं मिला \| Nanda Devi 1965 |
| C | `C-toofan-mein-chhoota.jpg`: "1965" / "तूफ़ान में छूटा" / "प्लूटोनियम!" over the climbers coming down | the story's opening scene | 1965: नंदा देवी के तूफ़ान में छूट गया CIA का प्लूटोनियम \| Nanda Devi Nuclear Device |

**A/B plan:** publish with A and its title. In YouTube Studio, use Test & compare to run A against B. If B wins, change
the title to B's. C is kept for a later test.

Hinglish title (as in the script): Nanda Devi par khoya CIA ka nuclear device: 1965 ka mission aur aaj tak ka rahasya.

## Description

The description follows the earlier videos' pattern: a Hindi hook paragraph with the search words, a short English
paragraph, the chapters, the disclosure and the sources, 3 hashtags, and the music credits.

The chapters come from `python chapters.py` (timed from the edit); re-run it after any new voice.

```
1965 में CIA और भारत ने मिलकर नंदा देवी पर एक ख़ुफ़िया मिशन भेजा: चीन के मिसाइल टेस्ट सुनने के लिए चोटी पर एक एंटीना, और उसे बिजली देने के लिए प्लूटोनियम से चलने वाली एक मशीन, SNAP-19C। 16 अक्टूबर 1965 को बर्फ़ के तूफ़ान में कैप्टन एम एस कोहली ने हुक्म दिया: सामान वहीं बाँध दो, नीचे मत लाओ। सात महीने बाद टीम लौटी, तो मशीन ही नहीं, वो पूरी चट्टान ग़ायब थी। साठ साल बाद भी कोई नहीं जानता कि वो कहाँ है। गरम कैप्सूल से चिपककर सोते शेरपा, नंदा कोट की दूसरी मशीन, 1978 का हंगामा, और रैणी गाँव का डर: पूरी कहानी, रिकॉर्ड और गवाहों की ज़ुबानी।

In 1965 the CIA and India sent climbers up Nanda Devi in the Himalaya to plant a nuclear-powered listening station aimed at China. A blizzard forced them to leave the plutonium generator on the mountain, and when they came back in 1966 it was gone, along with the ledge it was tied to. It has never been found. The full story, from Captain M. S. Kohli's order on the radio to the second device on Nanda Kot, the 1978 uproar across India, and the village of Raini that still fears it.

अध्याय
0:00 1965: तूफ़ान और एक हुक्म
1:31 CIA का प्लान: हिमालय पर एंटीना
3:03 नंदा देवी की चढ़ाई, गरम कैप्सूल
4:19 16 अक्टूबर का तूफ़ान
6:03 मई 1966: मशीन ग़ायब
6:55 नंदा कोट की दूसरी मशीन
7:58 1978: राज़ खुला
8:43 रैणी, 2021
10:19 मशीन आज कहाँ है?

दृश्य कलाकार की कल्पना से बनाए गए हैं; असली लोगों के चेहरे नहीं दिखाए गए। तथ्य, तारीख़ें और कथन नीचे दिए स्रोतों पर आधारित हैं। 2021 की रैणी आपदा और इस मशीन के बीच कोई संबंध आज तक साबित नहीं हुआ है।

मुख्य स्रोत: J. Gettleman, H. Kumar, A. Chang, P. Robles, "How Did the C.I.A. Lose a Nuclear Device?", The New York Times (13 Dec 2025); "Inside the Nanda Devi nuclear spy mission", The Wire (Dec 2025); Paul McGarr, "How the United States lost a nuclear device and recovered an Indian friend", War on the Rocks (3 Feb 2026); विदेश मंत्रालय की साप्ताहिक ब्रीफ़िंग, 9 Jan 2026 (Swarajya, 10 Jan 2026).

#nandadevi #cia #uttarakhand

Music: "Dark Fog" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Covert Affair" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Dhaka" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Danger Storm" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Dark Times" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Gathering Darkness" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Darkest Child" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Spy Glass" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Music: "Heartbreaking" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/
Bansuri: "A Flute's Mourning" by Aakash Gandhi (YouTube Audio Library).
```

**Tags** (Studio's Tags box; they matter little, but they cost nothing):

`nanda devi nuclear device, nanda devi cia, cia nuclear device himalaya, nanda devi mystery, नंदा देवी, सीआईए न्यूक्लियर डिवाइस, plutonium generator himalaya, snap 19c, captain ms kohli, nanda kot, raini disaster, uttarakhand mystery, hindi documentary, jad tak`

## At upload

- **Settings:** Category: Education. Made for kids: No. Video language: Hindi.
- **Altered or synthetic content: Yes.**
  - The realistic AI pictures show real places and real events, with real people seen only from behind or masked.
  - The description discloses it once, and so does this setting.
- **Captions:**
  - Upload `voice/nanda-devi-nuclear-device-held.srt` and set its language to Hindi.
  - Check it shows under Subtitles after publishing.
- **End screen:**
  - The last 20 seconds (the closing card starts at 11:43; the voice ends about 11:47) are the Jad Tak card with music and no voice.
  - The narration has just said "isi pahad ki ek aur kahani… woh video yahan dekhiye", so add the pahad video
    (https://youtu.be/WjYx1REtiC0) as the video element, plus a Subscribe element.
- **Pinned comment** (the video's own question):
  `आपको क्या लगता है, इस मशीन को ढूँढकर निकालना चाहिए, या बर्फ़ में ही रहने देना चाहिए? अपना जवाब नीचे लिखिए।`
- **Timing:** publish at 18:30 IST like the last video.
- **Before publishing:**
  - Generate the nine Kevin MacLeod credits on incompetech and check they match the lines above.
- **After a week:**
  - Read this video's retention graph (Studio, Engagement tab) and compare it with pahad's (memory: jad-tak-retention-data).
  - Did the first 30 s hold better than pahad's 58% at 0:34?
  - Do the five rewind cards show spikes? They come at 0:20 (Nagasaki), 5:23 (3 h vs 15 h), 6:15 (the ledge), 7:29 (8 feet)
    and 10:46 (2053).

## After the new voice (when Sarvam has credits again)

From `C:\Users\praty\youtube\channels\jadtak`:

1. **Settings.**
   - In `voice/voice.json`, set `"pace": 1.0` and the beat paces to `{"reveal": 0.95, "payoff": 0.95, "maxim": 0.95, "escalation": 1.03}`.
   - That's the speed the retention data asked for, done by Sarvam instead of a time-stretch.
   - Optional: in both script sources, line 3 can go back to "Upar Camp Four par," (it was kept as "Wahan," only to reuse the
     paid take).
   - Then run `python build.py` in the video folder.
2. **Record:** `python voice/make_voice.py nanda-devi-nuclear-device`.
   - About Rs 23 for 7,600 characters. Every line is new at the new pace.
   - Read `voice/voice-check.md`. Flags that are only numbers heard as digits are fine; reword anything else and re-run.
3. **Holds:** `cd remotion` and run
   `python make_music.py nanda-devi-nuclear-device holds --voice ../videos/nanda-devi-nuclear-device/voice/sarvam-narration.mp3 --lines ../videos/nanda-devi-nuclear-device/voice/sarvam-lines.json`.
4. **Timeline:** `python make_timeline.py nanda-devi-nuclear-device --accept-voice`.
   - Drop `--accept-voice` if the check passed cleanly.
5. **Mix and render:**
   - `python make_music.py nanda-devi-nuclear-device`
   - `npx remotion render src/index.ts nanda-devi-nuclear-device ../videos/nanda-devi-nuclear-device/cut/final-v8.mp4`
   - `python master.py nanda-devi-nuclear-device`
6. **Description:** in the video folder, run `python chapters.py` and paste its output into the description's chapters.
   - Upload `voice/nanda-devi-nuclear-device-held.srt` (the holds step rewrites it for the new take).
   - Update the end-screen start time from the new runtime.
