---
title: Frontend Design — Anthropic's official design skill
url: https://github.com/anthropics/skills/tree/main/skills/frontend-design
topic: web-design
tags: [ai-agents, claude-code, agent-skills, web-design, frontend, typography, open-source]
summary: Anthropic's free (Apache 2.0) skill that makes an AI plan a page's colors, type and layout around its real subject before coding, and avoid the usual AI-generated looks. One text file, so any LLM can follow it.
date_added: 2026-12-27
type: skill
author: Anthropic
---

The full text is in this index: [distinctive-frontend-design](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/distinctive-frontend-design.md).

Key takeaways:
- Take visual choices from the subject's own world, and open with its most characteristic thing.
- Plan first: 4 to 6 named colors, typefaces and their roles, a layout sketch. Revise whatever would suit any similar page, then code.
- Known AI looks: cream with a serif and terracotta, near-black with one acid accent, newspaper hairlines, identical rounded cards, all-caps labels over every heading.
- Spend boldness in one place and keep the rest quiet.

Install: copy the `frontend-design` folder into `~/.claude/skills/` (or `.claude/skills/` in a project).

It has no scripts or checker. Pair it with a review tool such as Impeccable or Hallmark. Other skills in the same repository have their own licenses.
