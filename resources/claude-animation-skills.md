---
title: Claude animation skills — 15 ready styles for vertical videos
url: https://github.com/artemnovitckii/claude-animation-skills
topic: video-animation
tags: [video, animation, shorts, reels, threejs, tts, agent-skills, claude-code, open-source]
summary: Free (MIT) set of 15 Claude Code commands that each make a finished vertical animation from one sentence: PS2 game, Sims, Roblox, Minecraft, Vox collage, Kurzgesagt, stick figure, map route, growing graph and more. Renders on your own computer.
date_added: 2026-12-28
type: skill
author: Artem Novitckii
---

**When to use it:** you want a short 9:16 clip for Reels, TikTok or Shorts quickly, in a look people recognize. Type for example `/ps2 grandma outruns the cops` or `/graph 0 to 100K followers in 9 months`.

## Start

macOS or Linux, with ffmpeg, Node.js 18+ and Python 3.9+:

```bash
git clone https://github.com/artemnovitckii/claude-animation-skills.git ~/claude-animation-skills
cd ~/claude-animation-skills && ./install.sh
./install.sh --voice    # only for /stick-figure and /zach-3d-films: free local voice, about 1 GB
```

## The styles

| Command | Look |
| --- | --- |
| [`/ps2`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/ps2/SKILL.md) | PlayStation 2 era game scene with radar and wanted stars |
| [`/sims`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/sims/SKILL.md) | 2004 life-sim: cut-away house, floating crystal, need bars |
| [`/roblox`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/roblox/SKILL.md) | Blocky game-world story with one-word captions |
| [`/anthropic`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/anthropic/SKILL.md) | Quiet launch film: a locked horizon while worlds cut around it |
| [`/vox`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/vox/SKILL.md) | Paper-collage explainer: pop-up map, red yarn, highlighter |
| [`/low-poly`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/low-poly/SKILL.md) | PS1-era 3D with chunky pixels and wobbly edges |
| [`/minecraft`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/minecraft/SKILL.md) | Voxel build that assembles block by block |
| [`/zach-d-films`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/zach-d-films/SKILL.md) | 3D cartoon "what if" explainer timed to a voiceover |
| [`/kurzgesagt`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/kurzgesagt/SKILL.md) | Flat-vector space with glowing planets and labels |
| [`/dan-koe`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/dan-koe/SKILL.md) | Black-and-white line art: one dot grows into a tree |
| [`/stick-figure`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/stick-figure/SKILL.md) | Stick-figure explainer with voice, music and sound effects |
| [`/map-route`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/map-route/SKILL.md) | 3D city map with a route that draws itself |
| [`/breakdown`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/breakdown/SKILL.md) | Phone that comes apart, every part labeled |
| [`/graph`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/graph/SKILL.md) | One line and one big number that counts up |
| [`/minimalistic-graphics`](https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/e225238a715e5533c0c8f1579eb159a2b849760a/skills/minimalistic-graphics/SKILL.md) | Hairline steps and one white dot |

## What to expect

- Most make a silent 1080x1920, 30 fps MP4 and a contact sheet. The author gives about 10 seconds for 2D ones and 1.5 to 2.5 minutes for 3D ones.
- `/ps2`, `/sims`, `/roblox`, `/anthropic` and `/vox` have a built-in scene. Changing the words is quick; a new story takes a few rounds.
- `/stick-figure` and `/zach-d-films` are full explainers with script, voice and captions. The voices run locally and need no key.
- To add your own style, copy a folder such as `skills/graph` and change `template.html` and the defaults in `build.py`.
- Windows is mostly untested. The styles are not affiliated with the brands they are named after: leave logos and characters out.
- Links are fixed to the version checked on 2026-12-28.
