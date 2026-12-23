---
title: CadQuery — parametric CAD models as Python scripts
url: https://github.com/CadQuery/cadquery
topic: cad-3d-modeling
tags: [cad, 3d, 3d-modeling, 3d-printing, engineering, python, open-source]
summary: Apache-2.0 Python library for building precise parametric 3D CAD models with short scripts and no GUI. It exports STEP, DXF, STL and 3MF, which makes it a good fit for coding agents that write parts as code.
date_added: 2026-12-23
type: repo
author: CadQuery contributors
---

What it does:
- Describes a part much as you would to a person, and rebuilds it when you change a parameter.
- Supports fillets, lofts, parametric curves and nested assemblies.
- Exports lossless CAD formats (STEP, DXF) and meshes (STL, 3MF, AMF, VRML).
- Runs without a GUI, so it works on servers and in scripts. For viewing there is a built-in `show()`, Jupyter support, and the separate CQ-editor app.

How to use:
- `pip install cadquery` in a virtual environment (Python 3.9 to 3.12), or `mamba install -c conda-forge cadquery`, which the README calls the better supported route.
- Quick look: `from cadquery.func import box; from cadquery.vis import show; show(box(1,1,1))`
- Docs: https://cadquery.readthedocs.io/ · Cheatsheet: https://cadquery.readthedocs.io/en/latest/_static/cadquery_cheatsheet.html · CQ-editor: https://github.com/CadQuery/CQ-editor

License and cost: Apache-2.0 and free. Paid consulting from some maintainers is optional.

Caveat: Python versions above 3.12 are not listed as supported for the pip install.

CadQuery or build123d: both use the Open Cascade kernel. build123d is derived from parts of CadQuery, with a more operator-based Python style and support for newer Python versions.
