---
title: Design Anti-Slop — brief and audit skill for generic AI pages
url: https://github.com/prathameshagrawal/design-anti-slop
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, copywriting, open-source]
summary: Open-source (MIT) skill for landing pages and dashboards that asks for a specific brief before building, and audits finished pages against 25 named patterns in looks, structure and message, fixing the message first.
date_added: 2026-12-27
type: skill
author: Prathamesh Agrawal
---

Its two main workflows are in this index as prompts for any LLM:
- Before building: [landing-page-brief](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/landing-page-brief.md)
- Reviewing a page: [ai-look-audit](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/ai-look-audit.md)

Key takeaways:
- Banning purple or Inter only moves the AI to the next default. A specific brief is the lasting fix.
- Fix in this order: message, then structure, then looks.
- When a page "feels flat", replace weak placeholder content with realistic detail, one item at a time, instead of adding shadows and animation. See the [polish workflow](https://github.com/prathameshagrawal/design-anti-slop/blob/5937afd3cd2fd271d0655bf166c1e115dc817f4c/skills/design-anti-slop/workflows/iterative-polish.md).

Full pattern catalog, with when each is fine: [visual](https://github.com/prathameshagrawal/design-anti-slop/blob/5937afd3cd2fd271d0655bf166c1e115dc817f4c/skills/design-anti-slop/patterns/visual.md), [structural](https://github.com/prathameshagrawal/design-anti-slop/blob/5937afd3cd2fd271d0655bf166c1e115dc817f4c/skills/design-anti-slop/patterns/structural.md), [conceptual](https://github.com/prathameshagrawal/design-anti-slop/blob/5937afd3cd2fd271d0655bf166c1e115dc817f4c/skills/design-anti-slop/patterns/conceptual.md).

Install: `npx skills add https://github.com/prathameshagrawal/design-anti-slop --skill design-anti-slop`

Text only, no scripts. The license is stated in the README; there is no separate license file.
