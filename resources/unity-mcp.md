---
title: Unity-MCP — let an AI agent work in the Unity editor
url: https://github.com/IvanMurzak/Unity-MCP
topic: game-engines
tags: [mcp, unity, game-dev, ai-agents, agent-skills, claude-code, codex, cli, open-source]
summary: Free, Apache 2.0 plugin (AI Game Developer) that connects Claude Code, Codex, Cursor, Copilot, Gemini and other agents to Unity: change scenes, prefabs, assets and C# code, run tests and take screenshots. Works locally without an account.
date_added: 2026-12-29
type: tool
author: Ivan Murzak
---

**Set up without an account** (needs Unity 2022.3 or newer, and Node.js 22.14+ for the command line):

```
npm install -g unity-mcp-cli
unity-mcp-cli install-plugin ./MyUnityProject
unity-mcp-cli open ./MyUnityProject
unity-mcp-cli setup-mcp claude-code ./MyUnityProject --transport stdio
```

Then in Unity, Window > AI Game Dev, set the connection to **Custom**. The default is **Cloud**, which is also free but needs a sign-in and sends the tool calls through the maker's server.

**What the agent can do:** query and change scenes and assets (`rql-query`, `rql-mutate`), run C# (`csharp-exec`), run tests (`tests-run`), take screenshots, install packages. From a terminal: `unity-mcp-cli compile ./MyGame` and `unity-mcp-cli test ./MyGame --mode PlayMode`.

- Your own C# method becomes a tool with the `[AiTool]` attribute.
- Optional extensions add tools for features such as Animation and Cinemachine.

Caveats:
- The local server starts without a password, so any program on the computer can use it. On a shared machine, set Authorization Token to `token` and press Configure again.
- Two parts it uses (RQL and Code-Exec) have the PolyForm Shield license. The author says game developers can use everything freely, also for games they sell; it only limits companies that build competing AI tools.
- Unity itself is not open source and has its own license terms. For a fully open engine, use [Godot](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/godot.md) with [Godot AI](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/godot-ai.md).
