---
title: Terrain3D — large landscapes for Godot
url: https://github.com/TokisanGames/Terrain3D
topic: game-engines
tags: [godot, terrain, level-design, 3d, game-dev, cpp, open-source]
summary: Free, MIT-licensed Godot 4 plugin for mountains, valleys and open-world ground up to 65.5 x 65.5 km: sculpting, texture painting, holes, grass and trees, and heightmap import.
date_added: 2026-12-29
type: tool
author: Cory Petkovsek, Roope Palmroos (Tokisan Games)
---

**Install:** search "Terrain3D" in Godot's AssetLib, add `addons` and `demo`, turn it on in Project Settings > Plugins, then open `demo/Demo.tscn`. Check the release notes for the Godot versions it supports. [Docs](https://terrain3d.readthedocs.io/en/stable/)

- Up to 32 textures and 10 levels of detail. Also paints color and wetness.
- Places grass and trees in large numbers by itself.
- Imports heightmaps from Unity, Unreal, Gaea, World Machine and others.
- Can be used from GDScript and C#, so a script can build the ground.

**Goes well with:** [Road Generator](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/godot-road-generator.md), which can flatten this terrain under its roads; [ProtonScatter](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/protonscatter.md) for rocks and props; [Poly Haven](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/poly-haven.md) for free ground textures.

Caveat: runs on Windows, Linux and macOS. Other platforms are marked experimental or unsupported, so read [Supported Platforms](https://terrain3d.readthedocs.io/en/stable/docs/platforms.html) before planning a phone or web game.
