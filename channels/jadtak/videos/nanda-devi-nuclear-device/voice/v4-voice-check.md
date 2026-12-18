# Voice check

128 lines read one by one; Whisper listened to each.

- line 33: missing **सात हज़ार आठ सौ सोलह ऊँची, चीन**. Script: सात हज़ार आठ सौ सोलह मीटर ऊँची, पूरी तरह भारत के अंदर, और चीन की सीमा के पास। / heard: 7,816 मीटर उंची पूरी तरह भारत के अंदर और चीम की सीमा के पास
- line 38: missing **तीन हज़ार**. Script: आगे तीन हज़ार मीटर की चढ़ाई थी, एक ऐसे रिज पर, जो ऊपर जाकर चाकू की धार जैसा पतला हो जाता था। / heard: आगे 3000 मेटर की चड़ाई थी एक ऐसे रिज पर जो उपर जाकर चाकू की धार जैसा पतला हो जाता था
- line 71: missing **फ़ोर चढ़ी।**. Script: मई 1966 में, कोहली की टीम फिर कैंप फ़ोर की तरफ़ चढ़ी। / heard: माई 1966 में कोहली की टीम फिर कैम्प 4 की तरफ चड़ी
- line 73: missing **कैंप फ़ोर**. Script: कैंप फ़ोर पर जनरेटर नहीं था। / heard: कैम 4 पर जनेरेटर नहीं था
- line 119: missing **दो सौ अड़तीस अठासी दो हज़ार**. Script: प्लूटोनियम दो सौ अड़तीस की आधी उम्र अठासी साल है, यानी दो हज़ार तिरपन में भी उसमें आधा प्लूटोनियम बचा होगा। / heard: प्लूटोनियम 238 की आधी उम्र 88 साल है यानि 2000 तिर्पन में भी उसमें आधा प्लूटोनियम बचा होगा.

## Reviewed (18 Dec 2026)

The five lines above are Whisper writing numbers as digits ("7,816", "3000", "4", "238", "88", "2000 tirpan"), not dropped
words: every heard text has the full line. Line 119 was a real fix first (take 1 was heard as "2023"; the voice now reads
"दो हज़ार तिरपन" and is heard as "2000 तिर्पन"). The timeline needs `--accept-voice`, on the owner's word.
