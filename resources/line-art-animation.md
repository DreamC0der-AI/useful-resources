---
title: Line Art Animation — hand-drawn ink scenes that move, in SVG
url: https://github.com/JDhruv14/line-art-animation
topic: video-animation
tags: [animation, svg, typescript, line-art, illustration, web-design, video, agent-skills, claude-code, open-source]
summary: Free (MIT) agent skill and small TypeScript library for ink-on-paper line drawings that move: people who walk, run or cycle, cats, birds, street scenes with wind and a day-to-night cycle. Runs live on a web page, reacts to the pointer, and exports to video.
date_added: 2026-12-28
type: skill
author: JDhruv14
---

**When to use it:** an animated illustration for a website or a calm looping video in a hand-drawn style, sharp at any size.

## Start

Needs Node 22.18+; FFmpeg and Chrome only for video.

```sh
git clone https://github.com/JDhruv14/line-art-animation && cd line-art-animation
claude plugin marketplace add "$PWD"
claude plugin install line-art-animation@line-art-animation-kit
npm install && npm run dev    # see the examples at http://localhost:5173
```

Codex, Copilot CLI, Cursor and Gemini CLI are covered in the README. Then ask: "Make a line-art animation of a bakery at dawn with a baker carrying trays", or "Add a day-night cycle and render a 30-second 1080p video."

## What is inside

- [Line-art animation rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/line-art-animation.md): adapted for this index, for any tool
- `lib/`: `ink.ts` (pen strokes and limbs), `gait.ts` (walking and running without sliding feet), `motion.ts` (springs, pendulums, wind), `daynight.ts` (color by time of day). No dependencies.
- `examples/walker` (one figure, about 150 lines) and `examples/village` (a whole street with about a dozen interactions)
- Guides: [style](https://raw.githubusercontent.com/JDhruv14/line-art-animation/f9be468823ce9efa763be038dca1a90077d2404e/references/style.md), [motion](https://raw.githubusercontent.com/JDhruv14/line-art-animation/f9be468823ce9efa763be038dca1a90077d2404e/references/motion.md), [scenes](https://raw.githubusercontent.com/JDhruv14/line-art-animation/f9be468823ce9efa763be038dca1a90077d2404e/references/scenes.md), [match a reference clip](https://raw.githubusercontent.com/JDhruv14/line-art-animation/f9be468823ce9efa763be038dca1a90077d2404e/references/matching.md), [check the result](https://raw.githubusercontent.com/JDhruv14/line-art-animation/f9be468823ce9efa763be038dca1a90077d2404e/references/verify.md), [render video](https://raw.githubusercontent.com/JDhruv14/line-art-animation/f9be468823ce9efa763be038dca1a90077d2404e/references/video.md)

Links are fixed to the version checked on 2026-12-28.
