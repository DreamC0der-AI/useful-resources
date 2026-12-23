---
title: Hallmark — design skill for AI coding agents that avoids AI-looking pages
url: https://github.com/Nutlope/hallmark
topic: web-design
tags: [ai-agents, claude-code, agent-skills, web-design, frontend, design-system, open-source]
summary: Open-source (MIT) design skill from Together AI for Claude Code, Codex, Cursor and OpenCode that builds self-contained HTML/CSS pages from 50 themes and lints them in a real browser against "AI slop" design tells.
date_added: 2026-12-14
type: tool
author: Together AI (Nutlope)
---

Site: https://www.usehallmark.com

Key features:
- 50 themes (each a "material": type, colour, surfaces, components, texture), or `custom` to design from the prompt alone.
- Page layout derived from the job (booking page books, shop sells), with the main action placed where the category expects it.
- `sloplint` checks pages at eight widths for machine-made tells (eyebrow over every heading, tracked caps labels, one coloured headline word, fake forms...), then a fresh-context subagent reviews.
- Tiered gates: Floor (contrast, focus, reduced motion, no invented facts, mobile layout) never ships; Reflex gates can be overruled with a reason; Finish checks are non-blocking.
- `/hallmark redesign <path>` keeps content and wiring; `/hallmark audit <path>` only reports.
- 755 openly licensed Wikimedia Commons photos, credited on the page.

Install: `npx skills add nutlope/hallmark -g` (Node 18+; browser checks need puppeteer-core + Chrome). Also installable as a Claude Code plugin: `/plugin marketplace add nutlope/hallmark`.
