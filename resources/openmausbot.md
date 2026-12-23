---
title: OpenMausBot — open-source team of AI agent bots in a chat app
url: https://github.com/milind-soni/OpenMausBot
topic: coding-agents
tags: [ai-agents, multi-agent, chat-app, claude-code, codex, local-first, desktop-app, electron, computer-use, typescript, open-source]
summary: Apache-2.0 desktop app (macOS, Windows, Ubuntu) that turns AI agents into contacts in a Telegram-style chat. Each bot is a real Claude Code or Codex agent running locally with its own personality, model, computer and connected apps; you chat with them, watch them work and approve what matters.
date_added: 2026-12-19
type: tool
author: Milind Soni
---

What it is: an open-source alternative to closed "team of bots" products such as xAI's Grok Bot, Meta Muse, OpenAI dots and Cue by Manus. Also known as MausBot (formerly OpenGrokBot). Website: openmausbot.com.

How it works:
- Bring your own agents: bots run on the `claude` and `codex` CLIs already installed on your machine (your existing logins and subscriptions), or on Grok Build, which ships with the app. A custom CLI binary can be set per engine.
- Local first: one small harness server on `127.0.0.1` owns every agent process; transcripts, keys and events live in `~/.openmausbot`.
- Agents with hands: each bot can use an isolated local VM, your own computer (macOS, Windows; Ubuntu Xorg opt-in), or a cloud Linux desktop, plus 500+ apps through Composio. Approval cards let you sign off on actions.
- Optional voice (ElevenLabs or Fish Audio keys) and shared long-term memory (Hindsight).

How to get it: download the .dmg (Apple silicon or Intel), Windows .exe, Ubuntu .deb/AppImage or Fedora .rpm from the GitHub releases page, or build from source with pnpm.

Caveats: the app is free, but the agents use your own Claude/Codex/xAI accounts. Cloud computers (Boat) and Composio are third-party services with their own accounts; Boat is paid after its trial. The `enterprise/` folder is source-available under its own license; everything else is Apache-2.0. The project has no crypto token; coins using its name are not affiliated.
