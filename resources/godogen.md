---
title: Godogen — skills that let a coding agent build 2D and 3D games
url: https://github.com/htdt/godogen
topic: game-dev
tags: [agent-skills, claude-code, codex, game-dev, godot, threejs, bevy, babylonjs, game-assets, open-source]
summary: Two free, MIT-licensed skills for Claude Code, Codex and Antigravity: one for building games in Godot, Bevy, Babylon.js, three.js or HTML, and one for making the images, 3D models, sounds and voices they need.
date_added: 2026-12-26
type: repo
author: Alex Ermolov (htdt)
---

**Install** in the project folder (needs Node.js): `npx skills add htdt/godogen`. Then describe the game, or call `/engine-guide` in Claude Code (`$engine-guide` in Codex).

**What is inside** (links are fixed to the version checked on 2026-12-26):

| File | Use it for |
| --- | --- |
| [engine-guide](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/SKILL.md) | choosing an engine |
| [godot.md](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/godot.md) | Godot 4 with C#: desktop 2D or 3D |
| [godot-gdscript.md](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/godot-gdscript.md) | Godot 4 with GDScript, for a project someone keeps editing by hand |
| [bevy.md](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/bevy.md) | Bevy, for Rust projects |
| [babylon.md](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/babylon.md) | a browser game that needs built-in physics, GUI and particles |
| [threejs.md](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/threejs.md) | a browser game with its own shaders or a light page |
| [html.md](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/engine-guide/html.md) | games that are mostly text and UI: cards, puzzles, interactive fiction |
| [asset-gen](https://github.com/htdt/godogen/blob/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965/skills/asset-gen/SKILL.md) | images, sprites, 3D models, moves, sound effects and voices |

Each engine guide has a project sketch, build commands, how to take screenshots and video without a display, and mistakes that fail without an error.

Useful beyond games: Godot can also render a presentation, trailer or explainer video frame by frame with its sound in sync.

Caveats:
- Images use paid APIs (such as `OPENAI_API_KEY`). 3D, sound and voices are free only with an NVIDIA GPU, through the author's `godogen_assets` repo.
- Say "free" or "local only" in the request to avoid paid calls. Otherwise the agent should ask before its first one.
