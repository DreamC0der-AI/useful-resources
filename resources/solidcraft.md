---
title: SolidCraft — open-source parametric CAD with a built-in MCP server
url: https://github.com/tangency-labs/solidcraft
topic: cad-3d-modeling
tags: [cad, 3d, 3d-modeling, mcp, ai-agents, 3d-printing, desktop-app, rust, open-source]
summary: Free parametric 3D CAD (MIT or Apache-2.0) for Windows, macOS, Linux and the browser, written in Rust. It covers parts, sheet metal, assemblies and drawings, and AI agents can run the same commands as a person through its MCP server or chat panel.
date_added: 2026-12-23
type: repo
author: Tangency Labs
---

What it does:
- **Modeling**: constrained sketches, extrude, revolve, sweep, loft, fillet, shell, holes and threads on an editable timeline driven by parameters. Also surfaces, sheet metal, weldments and plastic part features.
- **Assemblies and drawings**: joints, motion studies, interference checks, bill of materials, and dimensioned drawings to PDF, SVG, PNG or DXF.
- **Files**: STEP, IGES, 3MF, STL, OBJ, glTF and OpenUSD in and out; FreeCAD and Rhino files in; URDF out for robotics.
- **3D printing**: sends a model to a slicer in one click.
- **Scripting**: every action is a command, usable from the CLI or Python.

How to use:
- Try it without installing: https://solidcraft.io/app · Downloads: https://solidcraft.io/download
- Claude Code: `claude mcp add solidcraft -- uvx solidcraft mcp`. Other clients: command `uvx`, args `["solidcraft", "mcp"]`.
- By default the MCP server connects to the running desktop app if you allow it in Preferences, and otherwise runs headless. To force one, use `solidcraft-cli mcp --headless` or `--connect 127.0.0.1:7878`.

Docs: https://docs.solidcraft.io/

License and cost: MIT or Apache-2.0 at your choice, free. The name, logo and icons have a separate license. You bring your own AI agent or model, which may have its own cost.

Caveat: it is provided without warranty, so check dimensions and strength yourself before making a part.

Related in this index: FreeCAD (older and more established), CadQuery and build123d (CAD in Python code).
