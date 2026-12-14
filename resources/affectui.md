---
title: affectUI — React components for AI agent UIs
url: https://github.com/flohoeller/affectui
tags: [ai-agents, react, ui-components, shadcn, frontend, mcp, open-source]
summary: MIT-licensed React 19 component library for agent interfaces (tool calls, runs, approvals, traces, chat) plus general app UI; every item is one self-styled .tsx file installed via the shadcn CLI or an MCP server for coding agents.
date_added: 2026-12-14
type: library
author: flohoeller
---

Site: https://www.affectui.com (components, docs, guides)

Key features:
- Agent components: Tool Call Card, Decision Inbox, Email Draft, Message Actions, Thinking Loader and more, with live states rather than static mockups.
- General app UI too: inputs, menus, dialogs, charts, screens, illustrations and motion. 75 free items in the repo.
- One `.tsx` file per item with styles inside: no Tailwind, no CSS setup, no animation library. Source you own.
- Dark mode via ancestor `dark` class or `data-theme="dark"`; respects `prefers-reduced-motion`; keyboard and a11y support; container-query responsive.
- Agent-ready: MCP server (`https://www.affectui.com/api/mcp`) lets Claude Code, Cursor, VS Code or Codex search and add items; also `llms.txt` / `llms-full.txt`.
- Guides for agent UI, human-in-the-loop approvals, tool-call UI, MCP UI and generative UI in React.

Install: `npx shadcn@latest add https://www.affectui.com/r/<item>.json` (or `@affectui/<item>` after adding the registry). Requires React 19 and the `@/*` import alias for the shadcn CLI.

Caveat: the headline agent components (Agent Tree, Trace Waterfall, Agent Inbox, Context Map, Agent Handoff) and ~230 more items are in paid affectUI Pro and not in this repo. Repo is synced from upstream; fixes go through issues, not PRs.
