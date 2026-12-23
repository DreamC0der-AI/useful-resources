---
title: Taste Skill — design skill that picks a visual direction and checks it in a browser
url: https://github.com/Leonxlnx/taste-skill
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, open-source]
summary: Open-source (MIT) skill that helps coding agents design and build websites, portfolios and dashboards from a brief and your assets, choosing the layout, writing the copy and reviewing the result in a real browser.
date_added: 2026-12-23
type: skill
author: Leonxlnx
---

Site: https://tasteskill.dev

Key features (version 2.6):
- A style selector starts from the task and the material supplied, then commits to one direction.
- Local browser review of the finished page.
- Taste Copywriting, a writing guide for web copy and product states, is included and can also be installed alone.

Install:
- `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend` (use `--skill taste-copywriting` for writing only).
- Claude Code plugin: `/plugin marketplace add Leonxlnx/taste-skill`, then `/plugin install taste-skill@taste-skill`.

The scripts need Node 22+ and Chrome, Edge or Chromium. The browser check runs the page's own scripts, so use it only on projects you trust. No account or API key needed.
