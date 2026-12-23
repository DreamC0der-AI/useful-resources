---
title: Sculta — small headless 3D modeling engine built for AI agents
url: https://github.com/wrong-nebula/sculta
topic: cad-3d-modeling
tags: [3d, 3d-modeling, cad, mcp, ai-agents, agent-skills, procedural-generation, rust, webassembly, open-source]
summary: GPL-3.0 headless 3D modeling engine in pure Rust that AI agents drive through a CLI, WASM package or MCP server instead of scripting Blender. Models are written in a short pipe language, checked for watertight geometry, previewed without a GPU and exported to GLB, STL, 3MF, STEP, USDZ and more.
date_added: 2026-12-23
type: repo
author: wrong-nebula
---

What it does:
- **Sculta-Pipe language**: chain shapes and operations (`box | bevel | shell | cut`) and pick edges or faces by name (`top_rim`, `vertical`) rather than by index.
- **Checks built in**: strict mode rolls back bad booleans; `assert` tests clearances, contact and motion; `lint` reports geometry problems and how parts touch.
- **Previews without a GPU**: four-view or single-view PNG renders, section and wireframe modes, and dimensioned SVG blueprints.
- **Converter**: `sculta convert` handles about 20 formats, including units, up-axis changes, mesh repair, SVG/DXF to 3D extrusion and STEP.

How to use:
- No install: `npx -y sculta-3d eval --strict --out part.glb --render part.png script.sculta`
- MCP server: command `npx`, args `-y -p sculta-3d sculta-mcp --root /path/to/project`. It has 4 tools: `eval`, `inspect`, `tx`, `export`. `--root` keeps file access inside the project folder.
- Agent skill: `npx skills add wrong-nebula/sculta`
- Native build: Rust 1.82+, then `cargo build --release`.

License and cost: GPL-3.0-or-later and free, with no account.

Caveats:
- The README's comparisons with Blender (about 77 to 89 times faster cold start, 3.5 times fewer tokens) are the project's own benchmarks.
- It replaces Blender's mesh modeling and preview steps, not the whole application. Rigging, retopology and final rendering live in separate projects by the same author.
- Exporting `.fbx` and reading `.blend` need a local Blender.
- Download only from GitHub Releases or npm; the README warns about unofficial sites such as sculta.cc.

Related in this index: sand3d and MCP for Blender.
