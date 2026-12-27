---
title: Shorts Studio Skills — cartoon and Minecraft story Shorts
url: https://github.com/fahniazz/shorts-studio-skills
topic: video-animation
tags: [video, shorts, youtube, animation, storytelling, minecraft, captions, remotion, threejs, agent-skills, claude-code, codex, open-source]
summary: Free (MIT) agent skills for vertical YouTube Shorts, TikToks and Reels: 55-70 second 3D cartoon stories, Minecraft scripts and story videos, and word-synced captions, with a Minecraft-style render engine. Rendered with three.js in Remotion, no AI video generator.
date_added: 2026-12-28
type: skill
author: fahniazz
---

**When to use it:** story-driven Shorts, from script to final render, or only a strong 60-second script. The author reports 1.8 million views for one of the Minecraft videos made with it.

## Start

Needs Git and Node.js 20+; video also needs Remotion with `@remotion/three`, Python 3 and ffmpeg.

```sh
git clone https://github.com/fahniazz/shorts-studio-skills.git && cd shorts-studio-skills
node install.mjs claude    # or "shared" for Codex and Gemini CLI
```

Then ask: "Use the cartoon short skill and make a short about the first elevator brake", or "Use minecraft-shorts to outline a 30-second redstone explainer. Script only."

## What is inside

Script and caption guides adapted for this index, for any tool:

- [Story Short: the weird choice that was right](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/short-weird-choice-script.md)
- [Story Short: how you invented X](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/short-evolution-script.md)
- [Word-synced captions for vertical video](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/word-synced-captions.md)

The skills:

- [`cartoon-3d-short`](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/cartoon-3d-short/SKILL.md): 2D characters in a 3D world, with [camera and motion](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/cartoon-3d-short/references/motion-camera.md) and [sound](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/cartoon-3d-short/references/AUDIO.md) guides
- [`captions`](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/captions/SKILL.md): captions as a separate green-screen or transparent clip
- [`minecraft-shorts`](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/minecraft-shorts/SKILL.md): scripts in five formats, such as ["what if"](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/minecraft-shorts/references/formula-what-if.md) and ["how to stop X"](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/minecraft-shorts/references/formula-stop-x.md)
- [`minecraft-story`](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/minecraft-story/SKILL.md): two-minute story videos; its guides are in Indonesian
- [Minecraft engine](https://raw.githubusercontent.com/fahniazz/shorts-studio-skills/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/engines/minecraft/README.md): blocks, mobs, acting moves, cameras and particles

## Caveats

- Minecraft textures are not included. You extract them from your own copy of the game.
- Remotion is free for individuals and small companies only: see [Remotion](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/remotion.md).
- The AI voice (ElevenLabs) is optional and may cost money; a recorded or local voice works too.
- Tested on Windows and Apple Silicon, not on Linux. Links are fixed to the version checked on 2026-12-28.
