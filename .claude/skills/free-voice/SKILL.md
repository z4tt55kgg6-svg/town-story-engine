---
name: free-voice
description: Make natural spoken audio for free with Google's Gemini text-to-speech. Use whenever the user asks for a voice, voiceover, narration, a voice sample, to read text aloud into a file, or says "pick a voice".
---
# Free voice
`python3 voice.py speak "TEXT" --out x.wav` or `--file script.txt`. Options: `--voice`, `--style "excited, fast"`, `--model`.
The default voice and style are in config.json (`voice.py use NAME --style "..."`).

- Send the WHOLE script in one call, never sentence by sentence: free limit is 10 requests a day per model, 3 a minute.
  The tool counts, waits, and moves to the next model by itself. Tell the user in one line which model was used.
  `voice.py usage` shows what is left (resets at midnight Pacific).
- Write numbers as words. Tags go in the text in angle brackets: <sigh> <laugh> <chuckle> <breath> <whispers> <short pause> <long pause>.
- Style says how a line is delivered; a voice description says who is speaking.
- `voice.py voices --search warm --gender male` lists Google's voices (use the first column).
- `voice.py design NAME "age, timbre, accent, delivery" --gender male` makes a new voice and saves a preview in samples/.
  Google keeps designed voices for only 7 DAYS. A new one from the same words sounds different, so for a series that must
  always sound the same, use one of Google's own voices.
- Key: key.txt here, or GEMINI_API_KEY, or a network secret (header x-goog-api-key, host generativelanguage.googleapis.com)
  in the cloud environment's settings. Never show, print or log it, and never ask for it in chat.
- Google may use free-tier text to improve its products: nothing private.

## "Pick a voice"
1. Ask in one line what they want ("deep calm narrator").
2. `design` 3 voices from 3 different descriptions; `speak` one short line with 2 fitting studio voices into samples/NAME.wav
   with `--model gemini-2.5-flash-preview-tts`. Put studio descriptions in about.json {"NAME": "text"}.
3. `voice.py page`, show voices.html, wait for the answer. If they like a designed voice, mention the 7 days.
4. `voice.py use NAME`, then `voice.py delete` the designed voices they did not pick.
