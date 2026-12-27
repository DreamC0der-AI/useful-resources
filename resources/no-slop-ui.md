---
title: No Slop UI — rules and review for dashboards, forms and tables
url: https://github.com/LeoStehlik/no-slop-ui
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, dashboard, open-source]
summary: Open-source (MIT) skill for Codex, Claude Code, Cursor and OpenClaw that keeps dashboards, admin panels, forms and tables plain and usable, with exact size defaults, a do-and-don't list and a pass or revise checklist.
date_added: 2026-12-27
type: skill
author: Leo Stehlik
---

Use it for screens people work in, such as admin panels and data tables. For marketing pages its rules are too strict: choose another design skill.

Its rules and checklist are in this index as one prompt: [work-screen-ui-review](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/work-screen-ui-review.md).

More in the repository (fixed version):
- [Do-and-don't tables](https://github.com/LeoStehlik/no-slop-ui/blob/50a6a729f009597b3d1b992af475c455bec777ba/references/banned-patterns.md) for layout, components, type, color and motion
- [5 dark and 5 light color palettes](https://github.com/LeoStehlik/no-slop-ui/blob/50a6a729f009597b3d1b992af475c455bec777ba/references/colour-palettes.md)
- [Suggested tech stack](https://github.com/LeoStehlik/no-slop-ui/blob/50a6a729f009597b3d1b992af475c455bec777ba/references/stack-recipes.md)

See a before and after: https://no-slop-ui.dev/compare/

Install: `npx skills@1.10.1 add https://github.com/LeoStehlik/no-slop-ui --skill no-slop-ui` (Node.js 22.20+), or paste `SKILL.md` into any agent.
