---
title: Impeccable — design commands and "AI slop" detector for coding agents
url: https://github.com/pbakaus/impeccable
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, design-system, open-source]
summary: Open-source (Apache 2.0) skill and CLI that improves existing interfaces through commands such as critique, audit, polish and bolder, and flags AI-looking design with 63 fixed rules that need no LLM or API key.
date_added: 2026-12-23
type: skill
author: Paul Bakaus (pbakaus)
---

Site and docs: https://impeccable.style/docs

Key features:
- Strongest on interfaces that already exist: point it at one page or component, e.g. `/impeccable critique the pricing cards`.
- `critique` is a scored UX review; `audit` covers accessibility, performance, theming and responsive behaviour, ranked P0 to P3.
- `/impeccable live` lets you pick an element in the running dev server and swap variants in place.
- The detector also runs without an agent, in a terminal or CI: `npx impeccable detect src/` or `npx impeccable detect https://example.com`. SARIF, GitHub and GitLab output are supported.

Install: `npx impeccable install` in the project root, reload the coding tool, then run `/impeccable init` (`$impeccable init` on Codex).

Caveats:
- The skill, CLI, 63 rules, hooks and local live mode are free with no account. A separate paid Pro plan adds hosted extras and 20 more rules.
- Its hooks run outside the agent's permission prompts, so review them before unattended runs. Anonymous telemetry can be turned off.
