---
title: NeonClipping — cut long videos and streams into captioned Shorts
url: https://github.com/iamajmeena/neonclipping
topic: video-animation
tags: [video, video-editing, shorts, clipping, captions, subtitles, twitch, youtube, streaming, local-first, ollama, hindi, windows, open-source]
summary: Free, open-source (AGPL-3.0) app that finds the best moments in long YouTube, Twitch or Kick videos or your own MP4 and cuts them into vertical clips with captions and titles. Runs on your computer with no account; captions in 52 languages; can clip live streams.
date_added: 2026-12-28
type: tool
author: Ajay K Meena
---

**When to use it:** podcasts, interviews, game streams or lectures that should become TikToks, Reels or Shorts. A free alternative to OpusClip.

## Start

Windows: run `NeonClipping-Setup.bat` from the [releases page](https://github.com/iamajmeena/neonclipping/releases/latest). Otherwise, with Python 3.10 to 3.13 and FFmpeg:

```bash
git clone https://github.com/iamajmeena/neonclipping
cd neonclipping
./run.sh        # Windows: ./run.ps1
```

Open http://127.0.0.1:8770, paste a link and press "Make clips". For AI titles and scoring, also install Ollama and run `ollama pull llama3.2:3b`; without it, clips are chosen by sound and motion.

## Good to know

- Fast mode reads only the sound and transcript, then downloads just the chosen parts. Deep mode also looks at motion.
- 11 layouts for face camera and gameplay, five caption styles, editable words, SRT and WebVTT files.
- Afterwards you can change layout, words, captions and length without searching for moments again.
- It learns from your star ratings, on your computer only.
- Live clipping watches chat activity on Twitch and YouTube; you can control it from your phone with a PIN.

## Caveats

- By the author's test an 85-minute stream took 97 seconds on a PC with an RTX 2060. Without a GPU it is slower.
- The Mac and Linux installer is new, and the author had not tried it on a real Mac.
- If you share a changed version or run it as a service for others, AGPL-3.0 requires you to publish your source code. Versions before 2026-11-24 were MIT.
- Clip only videos you own or have permission to reuse. Checked on 2026-12-28.
