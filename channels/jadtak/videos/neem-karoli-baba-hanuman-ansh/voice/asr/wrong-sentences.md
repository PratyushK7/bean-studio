# Sentences the old Sarvam take said wrong

Take: `voice/narration-held.mp3`, the one in `cut/final-v4.mp4`. Checked by Whisper: two passes over the whole file, then
each flagged sentence heard again in a short window (`tools-local/asr_check.py`, `asr_compare.py`, `recheck.json`).

**Cause:** the old tool sent about 800 characters per request. Sarvam often swallowed the end of a sentence, or a whole
short sentence. The tool then guessed line ends from pauses and was off by more than 0.5 s on 102 of 319 lines, so the
added pauses landed inside sentences and pictures changed at the wrong moment.
**Fix:** one request per line, Whisper listens to each line and re-reads any line with dropped words, and the timeline
step refuses an unchecked take (`channels/jadtak/voice/make_voice.py`).

## Confirmed: words dropped or garbled (26 sentences; three now say the opposite)

| time | line | should be | what the voice said |
|---|---|---|---|
| 0:24 | 6 | और एक ही सवाल लौट आता। मैं कौन हूँ? | और एक ही स… मैं कौन हूँ (and the pause landed after "और") |
| 0:50 | 12 | एल्पर्ट दूर खड़े देखते रहे। | (whole sentence missing) |
| 2:24 | 34 | किताब छपी, "बी हियर नाउ"। | किताब छपी, (book name missing) |
| 2:48 | 40 | जो एक साधु के बिना नहीं चली। | जो एक साधु… |
| 3:11 | 45 | चलिए, इस कहानी को जड़ तक चलते हैं। | चलिए। |
| 4:19 | 62 | तो यह खाना आता कहाँ से था? | (whole question missing) |
| 5:05 | 71 | कोई बिना पूछे अंदर चला गया। | कोई बिना पूछे अँधेरे में… |
| 5:32 | 79 | वह बाहर भागा, और बेहोश होकर गिर पड़ा। | वह बाहर… |
| 7:17 | 109–110 | एक मिनट। दो मिनट। | (both missing) |
| 7:44 | 119 | कल बाबा बस दो मिनट के लिए बाहर गए थे। | कल बाबा… |
| 8:05 | 123 | …पिता के कहने पर वे घर लौटे। | …पिता के कहने पर (end missing) |
| 9:22 | 142 | और इस जगह का एक नियम था। | (whole sentence missing) |
| 9:47 | 149 | और कड़ाही में वह पानी, घी बन गया। | …वह पानी, घी… |
| 11:19 | 171 | और फिर वे अचानक गंभीर हो गए। | और फिर… |
| 13:08 | 190 | और कहा, मुझे परेशान मत करना। | और कहा, मुझे परेशा… (says the opposite) |
| 13:34 | 200 | बूढ़ा कंबल उठाकर गंगा की तरफ़ चला। | बूढ़ा कंबल उठाकर… |
| 13:54 | 206 | सारी रात गोलियाँ चलीं। | सारी… |
| 15:16 | 222 | तो फिर लोग उन्हें हनुमान क्यों कहने लगे? | …हनुमान क्यों… |
| 15:37 | 226 | लेकिन उन्हें यक़ीन नहीं था। | लेकिन उन्हें यक़ीन… (says the opposite) |
| 16:03 | 234 | पूँछ पैरों के नीचे दबी हुई। | पूँछ… |
| 16:48 | 244 | वही चमत्कार नहीं चाहता था। | वही चमत्कार… (says the opposite) |
| 18:31 | 264 | शरीर को टैक्सी में रखकर हनुमान मंदिर ले गए। | (missing; the sentence breaks off) |
| 20:20 | 288 | एक किताब, एक लड़का, एक सलाह। | एक किताब, एक लड़का… |
| 20:41 | 292 | …उनके भक्तों ने ही लिखी हैं। | …उनके भक्तों… |
| 21:29 | 305 | जगह का नाम। | जगह… |

## Check by ear (Whisper may have misheard; the new take redoes them anyway)

- 5:55, lines 87–91: the train lines. Context sounds complete; the window ended early.
- 10:24, line 158: "अगली सुबह" was heard as "अधी सुबह".
- 20:26, line 290: "2026" was heard as "2006".
- 0:50, 2:24, 19:37: English names (Alpert, Be Here Now) are often misheard.
