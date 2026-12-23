---
title: FreeCAD — open-source parametric 3D CAD
url: https://github.com/FreeCAD/FreeCAD
topic: cad-3d-modeling
tags: [cad, 3d, 3d-modeling, engineering, 3d-printing, desktop-app, python, open-source]
summary: Long-running free parametric CAD application (LGPL-2.1) for Windows, macOS and Linux, used for product design, mechanical engineering and architecture. Its broad Python API lets scripts and AI agents automate the modeling.
date_added: 2026-12-23
type: tool
author: FreeCAD community
---

What it does:
- **Parametric modeling**: change a dimension in the model history and the part rebuilds.
- **Sketch to solid and back**: draw constrained 2D sketches, turn them into 3D parts, and produce dimensioned production drawings.
- **Workbenches**: separate tool sets for different kinds of work, listed at https://wiki.freecad.org/Workbenches
- **Built on** the OpenCASCADE geometry kernel, Coin3D, Qt and Python.

How to use:
- Download a stable release: https://github.com/FreeCAD/FreeCAD/releases/latest. Most Linux distributions also package it, and weekly development builds are on the releases page.
- Start here: https://wiki.freecad.org/Getting_started
- Scripting: https://wiki.freecad.org/Power_users_hub. Recording a macro (Macro > Macro recording) is a quick way to see the Python behind an action.

License and cost: LGPL-2.1 and free, with no paid edition.

Caveat: the repository itself has no MCP server. An agent works with it by writing Python scripts or macros, or through a third-party add-on.

Related in this index: CadQuery and build123d use the same geometry kernel from pure Python; SolidCraft has MCP built in.
