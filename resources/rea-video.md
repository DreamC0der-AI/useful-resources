---
title: Rea Video — find out how any video was made, shot by shot
url: https://github.com/JuneYaooo/rea-video
topic: video-animation
tags: [video, video-analysis, reverse-engineering, storyboard, prompt-engineering, editing, agent-skills, claude-code, codex, chinese, open-source]
summary: Free, open-source (Apache 2.0) tool that breaks a video into shots and tells you which were filmed, AI-generated or made in code, with camera, light, cuts, captions, music and a plan to remake each. Works offline from a coding agent or command line; reports in English or Chinese.
date_added: 2026-12-28
type: tool
author: JuneYaooo
---

**When to use it:** you have a reference video and want to learn its structure or make your own in the same manner. It analyzes; it does not render a new video.

## Start

Needs Python 3.10+ and ffmpeg. Tell your agent: "Install https://github.com/JuneYaooo/rea-video, then break down this video: /path/to/video.mp4". Or by hand:

```bash
pip install "rea-video[ocr] @ git+https://github.com/JuneYaooo/rea-video"
rea-video prefs lang en
rea-video decompose ref.mp4 -o out/ref --lang en
rea-video summary out/ref/breakdown.json
```

You get a report (`report.html` or PDF) for people and a layered `VIDEO.md` for an AI, which reads only the parts it needs.

What it finds: shot list, camera positions and moves, lighting setups, color; captions with timing (SRT or ASS); cut rhythm; voice, music tempo and sound effects; and a prompt, shooting plan or code plan per shot.

- Guides: [workflow](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/en/workflow.md), [what it detects](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/en/what-it-detects.md), [commands](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/en/cli.md), [remaking](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/en/replicate.md)
- Example reports: [product promo made in code](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/cases/v10/report_en.md), [3D explainer](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/cases/salted_egg/report_en.md), [unboxing](https://raw.githubusercontent.com/JuneYaooo/rea-video/00bd88621d248bbef7660c76bf4b9f902ab3140e/docs/cases/unboxing/report_en.md)

## Caveats

- Videos downloaded from social platforms are compressed again, which hides evidence. Let an agent that can see images check the uncertain shots.
- A video model (Gemini, Doubao) is optional and billed by its provider. Making new AI shots with the companion project capsule-cinema can also cost money.
- By the authors' own small tests the "how was it made" call is 98-99% right on original files and 89% on re-encoded ones without review.
- Learn from the structure; do not reuse other people's footage, music or likeness.
- The Chinese skill [GPT-code-video-skills](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/gpt-code-video-skills.md) builds on it. Links are fixed to the version checked on 2026-12-28.
