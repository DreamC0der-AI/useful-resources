---
title: ProtonScatter — place trees, grass and rocks automatically in Godot
url: https://github.com/HungryProton/scatter
topic: game-engines
tags: [godot, procedural-generation, level-design, 3d, game-dev, open-source]
summary: Free, MIT-licensed Godot 4 add-on that fills an area with trees, grass, rocks or any other object by rules, so you do not place them by hand. Everything stays editable.
date_added: 2026-12-29
type: tool
author: HungryProton
---

**Install:** from Godot's AssetLib, or copy the `proton_scatter` folder into your add-ons folder. Do not rename that folder, or it stops working. Then turn it on in Project Settings > Plugins.

**Three pieces:**
1. A `ProtonScatter` node holds a stack of rules: first create points (random, on a grid, along an edge), then change them (rotate, scale, drop onto the ground).
2. `ScatterItem` says which object to place.
3. `ScatterShape` says where: a box, a sphere or a path. A shape set to *negative* keeps an area empty, such as a road or a house.

The documentation is inside Godot: click a `ProtonScatter` node, then **Doc** in its Modifier Stack.

For grass and trees on a [Terrain3D](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/terrain3d.md) landscape, first try the placing tool Terrain3D has built in. ProtonScatter is for props and for scenes without that terrain. Trees to place: [EZ-Tree](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ez-tree.md).

Caveat: most textures in the `demo` folder come from Textures.com and may not be passed on by themselves. The add-on is MIT.
