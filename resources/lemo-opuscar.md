---
title: Lemo-Opuscar — 99 film styles and a skill that makes short films in code
url: https://github.com/lemomo-ai/lemo-opuscar
topic: video-animation
tags: [video, animation, motion-graphics, ai-agents, agent-skills, claude-code, threejs, tts, music, data-visualization, chinese, open-source]
summary: Free library of 99 film styles (watercolor, anime, ukiyo-e, blueprint, pixel RPG, newsreel, 3D map, data story and more) with a Claude Code skill that turns your topic into a finished 30-60 second film with voice, music and sound, made entirely in code. Guides in English, styles named in English and Chinese.
date_added: 2026-12-27
type: skill
author: Lemomo (LemoLab)
---

**When to use it:** you want a finished short film (explainer, launch, music video, news, story) in a strong, named visual style, without an AI video generator. The agent writes a web page, renders it frame by frame, then adds a score, sound effects and narration. For editable blocks or product videos see HyperFrames; this one is about art direction.

## Start

Needs Node 20+, ffmpeg 7+ (Ubuntu 24.04 ships 6.1, which is too old) and Python 3.11+ or uv.

```sh
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

Then ask: "Make a 45-second film in the Watercolor Brush style about the coffee farm my family runs. Warm female narrator." Or type `/lemo-opuscar:lemo-opuscar` to be guided. For other agents, copy `plugin/skills/lemo-opuscar/` into their skills folder, or clone the repository and open the agent there.

- The authors built it for Claude and advise high effort; they say other models may not reproduce the styles well.
- By the authors' estimate a film takes an agent about 30-60 minutes and a fair number of tokens. Core packages are about 350 MB; voice adds about 0.55 GB and sampled instruments 70-400 MB per library.
- Default output is 1920x1080 at 24 fps. Ask for another size, such as 1080x1920 for vertical.

## The 99 styles, one by one

Each has a STYLE.md covering look, color, type, motion, camera, sound and pitfalls. Listed in this index with a direct link to each:

- [Painted, hand-drawn, printed and cartoon](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-drawn.md) (33)
- [Graphic, diagram, game, retro film and screen](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-graphic.md) (36)
- [Documentary, 3D miniature, instruments and data](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-real.md) (30)

Demo films: [gallery](https://lemomo-ai.github.io/lemo-opuscar/), [Chinese gallery](https://lemomo-ai.github.io/lemo-opuscar/zh/).

## Guides worth reading for any code-made video

- [DIRECTOR.md](https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/439b98af08b04400f8fd8a8dd19cd773c0c96532/DIRECTOR.md): brief, story, shot list, sound, rhythm, camera, checks before delivery
- [TECHNIQUE.md](https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/439b98af08b04400f8fd8a8dd19cd773c0c96532/TECHNIQUE.md): deterministic `render(t)` pages, one timeline for picture and score, text-to-speech, mixing, review loop
- [core/README.md](https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/439b98af08b04400f8fd8a8dd19cd773c0c96532/core/README.md): the rendering, voice, sampler, sound effect and muxing tools
- [MY-STYLES.md](https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/439b98af08b04400f8fd8a8dd19cd773c0c96532/MY-STYLES.md): change a style, or make your own from a blank page, and keep it

Rules of thumb from them: hook in the first 3 seconds; plan the music grid before animating; hold each subtitle at least 1.8 seconds; use two real silences; leave finished text up for about (letters / 15 + 1.5) seconds; master at -14 LUFS.

## License and caveats

- Code is MIT. The guides and STYLE.md files are CC BY-NC 4.0, plus permission to use and adapt them for your own films. Films you make are yours, commercial ones included, with no credit needed. Selling or republishing the guides, or building them into a commercial product, needs a paid license. Demo films are CC BY 4.0 with exceptions listed in LICENSE.
- Three styles (Manga Panels, Text Flash Cuts, Comic History Cartoon) need an image generator you bring, which may cost money. The other 96 do not.
- Some styles need real material: footage, scans, map data or CAD files. The agent looks for openly licensed sources if you have none.
- Chinese narration uses Microsoft's online voices through edge-tts; English runs offline with Kokoro.
- The skill updates its library from GitHub on every use, so what runs can change after you install it.
- Its map rules follow China's official standard map for borders and place names. Tell the agent if your film needs something else.
- Links above are fixed to the version checked on 2026-12-27.
