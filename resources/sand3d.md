---
title: sand3d — 3D modeling in Python, built for LLMs
url: https://github.com/Sandflow-ai/sand3d
topic: cad-3d-modeling
tags: [3d, 3d-modeling, cad, blender, procedural-generation, robotics, llm, dataset, python, open-source]
summary: Apache-2.0 Python library from Sandflow for writing 3D objects as short programs on top of Blender's bpy module, designed so that an LLM can write them in few tokens. It covers mechanical parts, jointed assemblies and natural forms, and exports to GLB, URDF, USD, IFC, OBJ and STL.
date_added: 2026-12-23
type: repo
author: Sandflow (Thibault Neveu, Andréa Loy)
---

What it does:
- **Modeling**: profiles, solids (extrude, revolve, sweep, loft), edits (cut, hole, fillet, shell, bend), and ready-made gears, threads and knurls. Parts, edges and faces are picked by name, not by computed coordinates.
- **Assemblies**: named part trees with joints and motion limits, such as a washing machine with an opening door and spinning drum.
- **Nature**: grass, moss, trees, water, rock and terrain.
- **Token use**: the authors report that a part takes 2 to 6 times fewer tokens than in Blender Python, CadQuery or FeatureScript.
- **Deterministic**: the same program gives the same mesh in the same environment.

How to use:
- `pip install sand3d` on Python 3.13 (recommended) or 3.11. This installs Blender as the `bpy` module, so no separate Blender install is needed.
- `import sand3d as s3d`, build an object, then `s3d.export(obj, "part.glb")`. The file extension picks the format. Lengths are in millimetres by default; exports are in metres.
- With an LLM: put `docs/api.md` (about 11,700 tokens) in the system prompt. For objects with several parts, add `docs/guidelines.md` (about 5,300 tokens). The short guides in `docs/guides/` (water, trees, terrain, glass and so on) are read only when needed.

Which export format:
- GLB for the web and game engines; URDF for ROS, PyBullet, MuJoCo and Isaac; USDA for Omniverse and Isaac Sim; IFC for Revit and other BIM tools; STL for 3D printing; OBJ for general use.

Links:
- Docs and quickstart: https://sand3d.sandflow.ai/
- Gallery: https://sand3d.sandflow.ai/gallery.html
- Model-facing index: https://github.com/Sandflow-ai/sand3d/blob/main/llms.txt
- Datasets of sand3d programs (six sets, listed as CC BY 4.0): https://huggingface.co/collections/Sandflow/sand3d-6aec268fbdcd3bc174236168

License and cost: Apache-2.0 and free, with no API key or account for the library itself. Its `bpy` dependency is GPL-3.0, which matters if you redistribute software that bundles it.

Caveats:
- Python 3.12 is not supported. Intel Macs need Python 3.11.
- It is a library, not a text-to-3D generator: you bring your own LLM or write the programs yourself.
- `export` leaves out curves, text objects and anything else added with raw `bpy` unless converted to meshes first. IFC, OBJ and STL carry no joints.
