---
title: Material Maker — node-based procedural textures and 3D painting
url: https://github.com/RodZill4/material-maker
topic: game-3d-assets
tags: [textures, materials, shaders, 3d, procedural-generation, game-dev, godot, unity, unreal-engine, desktop-app, open-source]
summary: MIT-licensed desktop tool built on Godot for making PBR materials by connecting nodes and for painting 3D models. It exports to Godot, Unity and Unreal, and is a free alternative to paid material editors.
date_added: 2026-12-23
type: tool
author: Rodolphe Suescun (RodZill4)
---

What it does:
- **Node graphs**: about 250 base nodes, plus your own group nodes and GLSL shader nodes. Materials are shaders, so they don't depend on a fixed resolution.
- **3D painting** (experimental): paints several material channels at once, with paint, procedural and mask layers.
- **Export**: ready-to-use materials for Godot and Unity; a Python script that builds the material in Unreal 5; image files and shaders for Unreal 4, which you set up by hand.

How to get it for free:
- itch.io: https://rodzilla.itch.io/material-maker is "name your own price", and you can choose $0.
- macOS: `brew install material-maker`
- Windows: `scoop bucket add extras`, then `scoop install material-maker`; or `choco install material-maker`

Manual: https://rodzill4.github.io/material-maker/doc/

License and cost: MIT and free from the places above. The Steam version is a paid copy (listed at $14.99 in December 2026); buying it is optional.

Caveat: it has no AI or MCP integration of its own in the README.
