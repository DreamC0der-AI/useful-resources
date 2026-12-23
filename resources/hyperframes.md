---
title: HyperFrames — turn HTML into MP4 video, built for coding agents
url: https://github.com/heygen-com/hyperframes
topic: video-animation
tags: [video, animation, motion-graphics, rendering, captions, ai-agents, agent-skills, claude-code, codex, typescript, open-source]
summary: Open-source (Apache 2.0) framework that renders HTML, CSS and JavaScript animation into MP4, WebM or GIF on your own computer. A coding agent can use it to make launch videos, explainers, captions, charts, maps and social clips, with about 450 ready-made animated blocks.
date_added: 2026-12-24
type: repo
author: HeyGen
---

**When to use it:** you want a video made from code that you can edit and render again with the same result: product launches, explainers, kinetic text, captions over footage, data charts, map animations, slide decks. It is not an AI video generator; the agent writes a web page and HyperFrames films it frame by frame. Remotion does a similar job with React; HyperFrames uses plain HTML and has no build step.

## Start

Needs Node.js 22.19 or newer, and FFmpeg to render. No account is needed for this part.

```bash
npx skills add heygen-com/hyperframes   # teach your coding agent; pick "Core Skills"
npx hyperframes init my-video && cd my-video
npx hyperframes preview                 # live preview in the browser
npx hyperframes check                   # finds layout, timing and contrast problems
npx hyperframes render --output final.mp4
```

Then ask the agent, for example: "Using /hyperframes, create a 10-second product intro with a fade-in title, a background video and quiet music."

How a video is written: timed elements get `class="clip"`, `data-start` and `data-duration` (seconds). Each composition builds one paused GSAP timeline and registers it as `window.__timelines["<composition id>"]`. Everything on screen must depend only on the timeline: no timers, no `Date.now()`, no unseeded random numbers. CSS animation, Lottie, Three.js, Anime.js and WAAPI also work.

- Docs for LLMs: https://hyperframes.heygen.com/llms.txt
- Rules and work loop: [main skill](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/hyperframes/SKILL.md), [HTML format](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/hyperframes/references/format.md), [CLI skill](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/hyperframes-cli/SKILL.md)

## What is inside, item by item

**About 450 animated blocks.** Find one with `npx hyperframes catalog --query "bar chart race"`, add it with `npx hyperframes add bar-chart-race`. With previews: https://hyperframes.heygen.com/catalog. Also listed in this index, with the source of each:

- [Titles and text effects](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-titles.md)
- [Captions, lower thirds and social cards](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-captions-social.md)
- [Scene transitions](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-transitions.md)
- [Charts, maps, diagrams and code](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-charts-code.md)
- [Product demos, app screens and cursors](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-product-demo.md)
- [Chats, notifications, logos and end cards](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-chat-logos.md)
- [Other ready-made scenes](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-scenes.md)
- [Small motions and camera moves](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-motion-camera.md)
- [Hand-drawn marks and highlights](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-hand-drawn.md)
- [Effects and reveals](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-effects.md)
- [Backgrounds and textures](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-backgrounds.md)
- [3D scenes and image carousels](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-3d.md)

**13 looks for video frames and slides**, each a full FRAME.md with colors, type and layouts: [list](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-video.md).

**Video-making guides that work with any tool**, copied into this index:

- [Find the story for a video](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/video-storyline.md)
- [Write a director's spec](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/video-director-spec.md)
- [Motion design rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/motion-design-rules.md)
- [Plan music and sound effects](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/video-sound-plan.md)
- [Direct a product launch film](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/product-launch-film.md)
- [Direct an explainer video](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/explainer-video.md)
- [Lay out a vertical video](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/vertical-social-clip.md)

**Guides tied to HyperFrames:**

- [Example prompts with the videos they made](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/docs/prompting/examples.mdx): stat count-up, map route, logo sting, bar chart race, kinetic quote, before and after, 3D cards and more
- [How to ask for a good video](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/docs/prompting/overview.mdx), [motion words](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/docs/prompting/motion.mdx), [color and looks](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/docs/prompting/color-grading.mdx)
- [Captions](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/hyperframes/references/captions.md), [cards over a talking head](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/hyperframes/references/overlays.md), [review a finished film](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/hyperframes/references/review.md)
- [Slide decks with presenter mode](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/slideshow/SKILL.md), [convert a Remotion project](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/remotion-to-hyperframes/SKILL.md), [bring in a Figma design](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/figma/SKILL.md)
- [Free local tools](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/skills/media-use/references/local.md): transcription, background removal, color grading, loudness matching

## What is free and what is not

- Free: the framework, the command line, local rendering, the blocks and looks, local voices (Kokoro), background removal and transcription. There is no fee per video, and commercial use is allowed.
- Paid or on credits: HeyGen voices, avatars, AI-generated clips and the music catalog, and cloud rendering by HeyGen. The skills `/reverse-any-video` and `/style-sampling` need the Pro plan, although they are in the same repository.
- HyperFrames Studio, the separate editor app, has a free plan and needs a HeyGen account. You do not need it.

## Caveats

- The command line sends usage data in most regions after a first notice. Turn it off with `npx hyperframes telemetry disable` or `DO_NOT_TRACK=1`. The skills also tell the agent to send a usage note unless you say no.
- Most blocks use GSAP, which is free but has its own license. A few blocks have extra licenses, or images whose origin the project still lists as unconfirmed: see [CREDITS.md](https://raw.githubusercontent.com/heygen-com/hyperframes/0e5dcb29e142db79d952958269d4b51f323e625b/CREDITS.md) before publishing with them.
- It changes quickly. Links to files are fixed to the version checked on 2026-12-24; `npx hyperframes` always gets the newest one.
