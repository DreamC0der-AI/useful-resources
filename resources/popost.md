---
title: Popost — turn a social post you like into your own video or carousel
url: https://github.com/PopostAI/popost
topic: video-animation
tags: [video, social-media, carousel, instagram, tiktok, xiaohongshu, templates, content-creation, agent-skills, claude-code, codex, chinese]
summary: Agent skill, free to run yourself, that studies a TikTok, Instagram, YouTube, X, Xiaohongshu or Douyin post and makes your own video or image carousel with the same structure, which you can keep editing. Has 199 ready post templates in English and Chinese.
date_added: 2026-12-28
type: skill
author: CLIPCAT AI
---

**When to use it:** social media posts: image carousels, product posts, motion-graphics explainers, series. You give a link to a post and your own topic, product and pictures.

## Start

Needs Node.js 20.19+ or 22.12+ and an agent such as Claude Code or Codex.

```text
npm install -g popost && popost install
```

Then ask: "Reference video: <link>. Use Popost to remake this video, following its style, structure and hook. My content: <your idea>." Search the templates with `popost template search`.

## Templates and guides

- [All 199 templates with when to use each](https://raw.githubusercontent.com/PopostAI/popost/8c04777fce18e90ffbf8f6dc8de2f8db41d2b0ef/skills/popost/templates/community/README.md): 95 TikTok shop formats, 14 magazine layouts, 90 Instagram carousels
- [Social series](https://raw.githubusercontent.com/PopostAI/popost/8c04777fce18e90ffbf8f6dc8de2f8db41d2b0ef/skills/popost/references/social-series.md), [adapt a post to each platform](https://raw.githubusercontent.com/PopostAI/popost/8c04777fce18e90ffbf8f6dc8de2f8db41d2b0ef/skills/popost/references/platform-adaptation.md), [quality review](https://raw.githubusercontent.com/PopostAI/popost/8c04777fce18e90ffbf8f6dc8de2f8db41d2b0ef/skills/popost/references/quality-review.md), [use your own model keys](https://raw.githubusercontent.com/PopostAI/popost/8c04777fce18e90ffbf8f6dc8de2f8db41d2b0ef/skills/popost/references/own-services.md)

## What is free and what is not

- Free: the skill, the editors, the templates and motion-graphics videos made in code, on your own computer, also for paid client work.
- Not free: Popost's hosted models, and any image, video or voice service you connect with your own key. AI presenter videos need a video model.
- The license is Apache 2.0 with extra terms: selling Popost or offering it to others as a service needs their permission, and its name must stay visible. What you make with it is yours.

## Caveats

- Take the structure, not the content: do not copy another person's footage, face, text or music.
- It updates itself in the background; set `POPOST_NO_AUTO_UPDATE=1` to stop that.
- Links are fixed to the version checked on 2026-12-28.
