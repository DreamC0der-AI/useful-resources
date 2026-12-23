---
title: build123d — Pythonic CAD-as-code framework
url: https://github.com/build123d/build123d
topic: cad-3d-modeling
tags: [cad, 3d, 3d-modeling, 3d-printing, engineering, python, open-source]
summary: Apache-2.0 Python framework for precise 2D and 3D CAD on the Open Cascade kernel, aimed at 3D printing, CNC and laser cutting. Parts are built with ordinary Python operators and typed classes, which suits people and coding agents writing CAD as code.
date_added: 2026-12-23
type: repo
author: build123d contributors
---

What it does:
- **Algebra mode**: combine shapes with operators, for example `part -= Pos(6, 0, 0) * Circle(2)`, with no hidden state.
- **Builder mode**: `with BuildPart():` blocks that read like a CAD design history.
- **Selectors**: filter, sort and group faces or edges by length, area, position or type, then fillet or chamfer them.
- **Reuse**: make your own parametric objects by subclassing.
- **Files**: imports SVG and STEP, exports STL, STEP and other formats.

How to use:
- `pip install build123d` (the README badge lists Python 3.12 to 3.15), then `from build123d import *`.
- Viewer: `pip install ocp-viewer` shows the model in a browser; the `ocp_vscode` extension does the same inside VS Code.
- Docs: https://build123d.readthedocs.io/ · Cheat sheet: https://build123d.readthedocs.io/en/latest/reference/cheat_sheet.html

License and cost: Apache-2.0 and free.

Caveat: it is under active development, so pin a version if you depend on it.

Related in this index: CadQuery, which build123d is partly derived from.
