---
title: MCP for Blender — control Blender from Claude, Codex, Cursor and other AI apps
url: https://github.com/ahujasid/mcp-for-blender
topic: cad-3d-modeling
tags: [mcp, blender, 3d, 3d-modeling, animation, claude, claude-code, codex, ai-tools, python, open-source]
summary: Free GPL-3.0 MCP server and Blender add-on (formerly blender-mcp) that lets an AI app build and edit scenes in your running Blender by writing Blender Python, then check its own work through viewport and render views. It can also search and import free Poly Haven assets with no API key.
date_added: 2026-12-23
type: repo
author: Siddharth Ahuja (ahujasid)
---

How it works: an add-on inside Blender opens a local socket server, and a Python MCP server connects your AI app to it.

What the AI can do for free:
- **Run Blender Python** (`execute_blender_code`): modeling, layout, materials, lighting, animation, rigging and retopology.
- **Look at the result** (`look`): viewport, scene camera, multi-angle sheets, animation strips, wireframe and X-ray views.
- **Read the scene** (`get_scene_info`): a compact summary of the objects, with drill-down.
- **Import assets**: Poly Haven HDRIs, textures and models (all CC0, no key or account), and low-poly models from Poly Pizza (free API key). Sketchfab is also supported with your own API key.

How to use:
- Needs Blender 3.0+, Python 3.10+ and `uv`.
- With uv installed, run `uvx mcp-for-blender setup`. It finds your AI apps (Claude Desktop, Claude Code, Codex, Cursor, VS Code, OpenCode and others), adds the server to the ones you pick, and installs the Blender add-on. Config files it changes get a `.bak` copy.
- Claude Code only: `claude mcp add blender uvx mcp-for-blender`, then `uvx mcp-for-blender install-addon` and enable the add-on in Blender's preferences.
- Fully quit and reopen the AI app, open Blender, and ask it to build something. Run only one MCP server instance per Blender port.

License and cost: the server and add-on are GPL-3.0 and free, and the features above need no payment to this project. You bring your own AI app, which may have its own cost. Some optional extras cost money:
- AI-generated 3D models, worlds, images and video (Tripo, Meshy, Hyper3D Rodin, Hunyuan3D, World Labs, fal.ai) use your own provider key or the project's paid Premium plan.
- Cloud rendering through RenderBoy uses paid credit. Local rendering in Blender is free.

Caveats:
- The AI runs arbitrary Python in Blender, so save your work first. `BLENDER_MCP_SAFE_MODE=1` checks scripts and blocks risky ones (direct file access, network, launching programs).
- The socket has no authentication or encryption. Keep it on `localhost`.
- Minimal anonymous usage telemetry is on by default; `DISABLE_TELEMETRY=true` turns it off. Prompts, code and screenshots are collected only if you opt in, and may be used to train AI models.
- About 69% of Poly Pizza models are CC-BY and need credit; ask for CC0 ones to avoid that.
- Third-party project, not made by Blender. The only official repository is the one linked here.

Related in this index: sand3d, a Python library for writing 3D objects as short programs on Blender's `bpy`.
