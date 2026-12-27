---
title: ACE-Step 1.5 — AI music and song generator on your own computer
url: https://github.com/ACE-Music/ACE-Step-1.5
topic: voice-audio
tags: [music-generation, audio, ai-music, local-first, pytorch, lora, multilingual, hugging-face, open-source]
summary: Free, MIT-licensed AI model that makes music from a text description, from 10-second loops to 10-minute songs, with or without lyrics in 50+ languages including English, Chinese and Japanese. Runs locally, also on small GPUs and Macs.
date_added: 2026-12-26
type: tool
author: ACE Studio and StepFun
---

**Install** (Python 3.11 or 3.12, and `uv`):

```bash
git clone https://github.com/ace-step/ACE-Step-1.5.git
cd ACE-Step-1.5
uv sync
uv run acestep        # web page at http://localhost:7860
uv run acestep-api    # REST API at http://localhost:8001
```

Models download on the first run. Windows and macOS also have a portable package in the [install guide](https://github.com/ACE-Music/ACE-Step-1.5/blob/main/docs/en/INSTALL.md). Read the [tutorial](https://github.com/ACE-Music/ACE-Step-1.5/blob/main/docs/en/Tutorial.md) for writing good prompts.

**Which model** (the web page picks one for your GPU):

| GPU memory | Music model |
| --- | --- |
| up to 6 GB | 2B turbo, no language model |
| 6 to 16 GB | 2B turbo with the 0.6B or 1.7B language model |
| 20 GB and more | XL (4B), better sound |

Also: covers from existing audio, redoing one part of a song, splitting tracks, backing music for a voice, setting length, tempo and key, and training your own style from about 8 songs.

**For a game**: ask for instrumental loops, and set the same tempo and key for tracks that follow each other.

Caveats:
- Speed and quality claims in the README are the authors' own.
- The README asks users to check that results are original and to say that AI was used. Do not copy a living artist's style or a protected song.
- The README warns about fake "ACE-Step" websites. Start from the GitHub repo.
- Newer model from the same makers, with a desktop app and command line but a stricter license: [ACE Music V1 Flash](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ace-music-v1-flash.md).
- For music written in code, use [Tone.js](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/tone-js.md).
