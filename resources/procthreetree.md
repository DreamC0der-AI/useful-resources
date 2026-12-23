---
title: TreeGen Studio (ProcThreeTree) — browser procedural tree, LOD and wind generator for game engines
url: https://github.com/SamG-Coder/ProcThreeTree
topic: game-3d-assets
tags: [procedural-generation, 3d, trees, vegetation, game-dev, webgl, threejs, unity, unreal-engine, godot, blender, open-source]
summary: Open-source (MIT) WebGL2 studio that generates tree meshes, textures, LODs, collision and wind data from 1,362 plant presets, with import plugins for Unity, Unreal (incl. Nanite), Godot, Blender and Three.js.
date_added: 2026-12-14
type: tool
author: SamG-Coder
---

Live studio: https://samg-coder.github.io/ProcThreeTree/ · Docs and tutorials: https://samg-coder.github.io/ProcThreeTree/docs/

Key features:
- 1,362 plant presets, 54 scenery assets and 25 rocks; geometry and textures are generated locally in the browser (offline build: TreeGen.zip → `TreeGen.html`).
- "Describe a tree" in plain English: a 655 KB fine-tuned BERT-Tiny model runs in the browser and maps a description to settings.
- Export: `.treegen` engine package, Unreal Nanite full-res source, OBJ, OBJ + materials ZIP, FBX; LOD levels, collision (trunk + limbs) and shader wind.
- Engine kit with plugins for Unity (LOD Group, Wind Zone binding, Terrain), Unreal Engine 5 (Nanite), Godot 4 and Blender; plus a Three.js package (ThreeJSTreeGen).
- Extras: 2D sprite and impostor export, forest/grove generation, growth over time, skeletal meshes / GPU instancing, path-traced preview, procedural bark.

Run locally: Node 22.12+; `npm ci && npm run dev` (Vite). Licence: MIT (embedded model Apache 2.0).
