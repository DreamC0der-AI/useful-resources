---
title: UI UX Pro Max — skill that generates a design system for your product
url: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, design-system, open-source]
summary: Open-source (MIT) skill for Claude Code, Cursor, Codex and other coding agents that matches a product to a searchable design database and outputs a full design system (page pattern, style, colours, fonts, effects, things to avoid).
date_added: 2026-12-23
type: skill
author: Next Level Builder
---

Site: https://uupm.cc

Key features:
- Database of 194 product categories and matching palettes, 80 UI styles, 74 font pairings and 34 landing page patterns.
- 194 industry rules (SaaS, finance, healthcare, e-commerce, services...) that also list anti-patterns, such as purple/pink "AI" gradients for a bank.
- Ends with a pre-delivery checklist: contrast, focus states, reduced motion, responsive widths.

Install:
- Claude Code: `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill`, then `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`.
- Other agents: `npm install -g ui-ux-pro-max-cli`, then `uipro init --ai cursor` (or `codex`, `copilot`, `gemini`, `windsurf`...).

Needs Python 3 for the search script.
