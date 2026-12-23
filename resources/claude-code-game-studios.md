---
title: Claude Code Game Studios (Donchitos)
url: https://github.com/Donchitos/Claude-Code-Game-Studios
topic: game-3d-assets
tags: [claude-code, ai-agents, agent-skills, multi-agent, game-dev, godot, unity, unreal-engine, open-source]
summary: Free, MIT-licensed project template that turns Claude Code into a game-making workflow. Describe a game and it asks a few questions, writes a one-page brief and builds a playable browser game, with an optional 49-agent "studio mode" and support for Godot, Unity and Unreal.
date_added: 2026-12-23
type: repo
author: Donchitos
---

**Get started**: clone the repo as your game's folder, run `claude` in its root (starting in a subfolder skips the hooks and safety rules), then type `/prototype` plus your idea, or `/start` for guided setup.

**Light path (the default)**:
- `/prototype` asks one round of questions, writes `design/game-brief.md` for approval, builds a browser game in `prototypes/<name>/` and checks it in a headless browser.
- Change it by asking, with a checkpoint for each accepted change. Then grow it into a Vite and TypeScript project, one feature at a time.
- `/prototype --from <path>` brings in an existing browser game. `/next-step` names what to do next, and `/cut` proposes cuts and a polish list.

**Studio mode (for teams or long projects)**: 49 agents (directors, leads, specialists), 75 skills, 15 hooks, 14 path-scoped coding rules and 62 document templates. `modes.rigor` in `project.yaml` sets how much process applies: `minimal`, `standard` or `full`.

**Needs**: Git, Claude Code, Python 3, Bash (Git for Windows on Windows) and Chrome, Edge or Chromium for the game checks. Node.js and jq are recommended.

Caveats:
- The template is free, but it runs on Claude Code, which needs its own Claude plan or API access.
- More process did not mean a better game: in the author's own test, the `standard` build wrote 30 documents before any code and was ranked last.
- The author says the Godot, Unity and Unreal route has not been tested as thoroughly as the browser route.
- Hooks run shell scripts automatically, so review `.claude/settings.json` before using it.
