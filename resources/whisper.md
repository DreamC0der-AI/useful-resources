---
title: Whisper — free speech to text and subtitles
url: https://github.com/openai/whisper
topic: voice-audio
tags: [speech-recognition, transcription, subtitles, translation, multilingual, audio, python, pytorch, open-source]
summary: MIT-licensed speech recognition model from OpenAI that transcribes audio in about 100 languages, including Chinese, English and Japanese, and can translate speech into English. It runs on your own computer and writes subtitle files.
date_added: 2026-12-24
type: model
author: OpenAI
---

**When to use it:** transcripts, subtitles or notes from recordings. For long files or a slow computer, [faster-whisper](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/faster-whisper.md) gives the same accuracy faster.

```bash
pip install -U openai-whisper        # also install ffmpeg
whisper talk.mp3 --model turbo --output_format srt
whisper talk.wav --language Japanese
whisper talk.wav --model medium --language Japanese --task translate
```

In Python: `whisper.load_model("turbo").transcribe("talk.mp3")["text"]`

| Model | Graphics memory | Speed compared with large |
| --- | --- | --- |
| tiny, base | about 1 GB | 7 to 10 times |
| small | about 2 GB | 4 times |
| medium | about 5 GB | 2 times |
| turbo | about 6 GB | 8 times |
| large | about 10 GB | 1 |

Caveats:
- `turbo` cannot translate: use `medium` or `large`.
- It can invent text during silence or music, so check important transcripts.
- It does not say who is speaking.
- Accuracy differs a lot between languages.

Popularity: about 115,000 GitHub stars when checked on 2026-12-24.
