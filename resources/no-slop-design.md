---
title: No Slop Design — full design workflow for coding agents, from research to scored review
url: https://github.com/agshinrajabov/no-slop-design
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, design-system, accessibility, open-source]
summary: Open-source (MIT) skill for Claude Code, Codex, Cursor and Copilot that researches competitors and real references before drawing, sets design tokens, builds the page, then renders, lints and scores it. Covers web, iOS and Android.
date_added: 2026-12-27
type: skill
author: Agshin Rajabov
---

Choose it when a page must fit its market and you can give the agent 10 to 25 minutes. For a quick pass, a lighter design skill is enough.

How it works:
- Asks four things first: market and language, existing design system, the one thing to remember, and how loud the page should be (R1 utility to R4 experimental).
- Measures competitors' first screens, picks one direction, writes it to `DESIGN.md`, then builds a working page at three widths.
- Remembers its recent pages in `~/.no-slop-design/history.json` and warns when a new one repeats them.

Install:
- Claude Code: `claude plugin marketplace add agshinrajabov/no-slop-design`, then `claude plugin install no-slop-design@no-slop-design`.
- Other agents: `git clone https://github.com/agshinrajabov/no-slop-design` into the folder your agent loads skills from.

Scripts that work alone on any project (Python 3.9+, nothing to install; renders need Chrome, Chromium or Edge):
- `scripts/slop_lint.py <path>` grades HTML, CSS, JSX, Vue, Svelte, Dart, Swift or Kotlin for AI-looking patterns.
- `scripts/contrast.py <text> <background>` checks WCAG and APCA contrast.
- `scripts/type_scale.py` makes a fluid type scale; `scripts/build_tokens.py` turns design tokens into CSS, Tailwind, SwiftUI, Compose or Flutter.

Guides worth reading alone (fixed version):
- [Catalog of AI-looking patterns](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/anti-slop.md)
- [How loud should the page be](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/expression-register.md)
- [Interaction ideas that do the visitor's job](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/interaction-depth.md)
- [Choosing photos, type or drawings as the main visual](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/visual-material.md)
- [UX patterns](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/ux-patterns.md) and [interface text](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/content-microcopy.md)
- [iOS](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/mobile-ios.md) and [Android](https://github.com/agshinrajabov/no-slop-design/blob/ae2ecc20970ff982a7f2cc7b145d859e1df9ef21/references/mobile-android.md)

Caveat: its quality scores are the skill judging its own pages. By its README, test runs went over their time budget.
