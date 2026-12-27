---
title: Explainer Video — 133 video templates in the style of YouTube channels
url: https://github.com/doorlessai/explainer-video
topic: video-animation
tags: [video, animation, explainer, youtube, motion-graphics, threejs, tts, captions, thumbnails, agent-skills, claude-code, open-source]
summary: Free (MIT) agent skill with 133 code templates for explainer videos, many in the manner of channels such as Vox, Kurzgesagt, 3Blue1Brown, Fern or Johnny Harris, plus product launches and Shorts. Renders 1080p MP4 on your computer with voice, captions and sound, without an AI video model.
date_added: 2026-12-28
type: skill
author: doorlessai
---

**When to use it:** a knowledge, history, money, science or product video where text, numbers and maps must be exact. The agent picks a template, writes the scenes in three.js and canvas, and renders them.

## Start

```bash
npx skills add doorlessai/explainer-video
```

Or tell your agent: "Install https://github.com/doorlessai/explainer-video: clone it, run npm install, connect skills/explainer-video and read SKILL.md." Then, for example:

> Using explainer-video, create a 25-second 16:9 film in the wealth-scale-skyscraper style comparing $1M and $1B in physical height, with narration, captions and sound effects.

Every template works in 16:9 and 9:16. Previews of all: https://doorlessai.github.io/explainer-video/

## The 133 templates, one by one

- [Product launches and viral shorts](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-product.md) (22)
- [AI, code and tech reviews](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-tech.md) (18)
- [True crime, essays, books and lessons](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-documentary.md) (29)
- [Maps, history, war, money](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-maps.md) (31)
- [Science, machines and 3D cutaways](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-science.md) (33)

## Guides inside

Adapted into this index, usable with any tool:

- [Explainer hooks and pictures for abstract ideas](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/explainer-hooks-and-metaphors.md)
- [Video thumbnail with honest hooks](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/video-thumbnail.md)

Tied to the skill: [main skill](https://raw.githubusercontent.com/doorlessai/explainer-video/59c67820c7d50dedc981f2fb9fe688d1c129d707/skills/explainer-video/SKILL.md), [director playbook](https://raw.githubusercontent.com/doorlessai/explainer-video/59c67820c7d50dedc981f2fb9fe688d1c129d707/skills/explainer-video/references/director-playbook.md), [voice and sound](https://raw.githubusercontent.com/doorlessai/explainer-video/59c67820c7d50dedc981f2fb9fe688d1c129d707/skills/explainer-video/references/audio-tts-guide.md).

## Caveats

- The default voice (edge-tts) is free and needs no key, but it is an online service. Studio voices through OpenSpeaker are optional and paid.
- The templates imitate well-known channels and are not endorsed by them. Use the look, not the channel's name, logo or characters.
- Links to files are fixed to the version checked on 2026-12-28.
