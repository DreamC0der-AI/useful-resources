---
title: Godot AI — let Claude Code or Codex work in the Godot editor
url: https://github.com/hi-godot/godot-ai
topic: game-engines
tags: [mcp, godot, game-dev, ai-agents, claude-code, codex, open-source]
summary: Free, MIT-licensed MCP server and Godot plugin that connects Claude Code, Codex, Cursor and other agents to a running Godot editor. The agent can build scenes, write scripts, run the game, press keys in it, take screenshots and read the logs.
date_added: 2026-12-29
type: tool
author: Godot AI contributors
---

**Set up** (needs Godot 4.7 or later in the 4.x series):

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), or let the plugin fetch its own copy with "Set Up for Me".
2. In Godot's Asset Store tab, install **Godot AI**.
3. Turn it on in Project > Project Settings > Plugins.
4. In the Godot AI dock, open Clients & Tools and click **Configure** next to your agent. Restart the agent if it does not see the change.
5. Test it: "Which Godot project is open? Show me the scene tree."

**How an agent should work with it** ([tool list](https://github.com/hi-godot/godot-ai/blob/a4ea572a052938d789604631da68430210cb817d/docs/TOOLS.md), 47 tools):

- Start with `editor_state` and `scene_get_hierarchy`, and use the paths they return.
- Save with `scene_save` after changing a scene.
- Check the result for real: `project_run`, then `editor_screenshot`, `logs_read`, and `game_manage` to press keys and read the running game.
- `test_run` runs GDScript tests in the editor.
- With several editors open, list them with `session_manage(op="list")` and pass `session_id` on each call.

Caveats:
- The connected agent can run code on your computer with your rights. Connect only agents you trust.
- It sends anonymous usage data. Turn it off with `GODOT_AI_DISABLE_TELEMETRY=true`.
- C# files can be written, but compile errors only show in a separate build.
