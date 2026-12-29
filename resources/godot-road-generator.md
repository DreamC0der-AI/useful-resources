---
title: Godot Road Generator — 3D roads, crossings and traffic paths
url: https://github.com/TheDuckCow/godot-road-generator
topic: game-engines
tags: [godot, procedural-generation, racing, vehicles, level-design, 3d, game-dev, open-source]
summary: Free, MIT-licensed Godot 4 plugin for drawing 3D streets, highways, race tracks and crossings, with paths that computer-driven cars can follow. Can also build roads while the game runs.
date_added: 2026-12-29
type: tool
author: Moo-Ack! Productions (TheDuckCow)
---

**Install:** from the [Godot Asset Store](https://store.godotengine.org/asset/theduckcow/road-generator/), or copy `addons/road-generator` from a [release](https://github.com/TheDuckCow/godot-road-generator/releases). Needs Godot 4.4 or later. [First tutorial](https://github.com/TheDuckCow/godot-road-generator/wiki/A-getting-started-tutorial)

- A road is a row of `RoadPoint` nodes in a `RoadContainer`. Lanes, width and shoulders blend from one point to the next.
- Ready-made crossings and highway ramps snap together.
- Turn on the automatic AI paths, and use `RoadLaneAgent` to make cars follow the lanes.
- Can flatten a [Terrain3D](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/terrain3d.md) landscape under the road, and export roads as glTF.

**For a racing game:** take the car from the [Kenney Racing kit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/kenney-starter-kits.md) and draw the track with this. To see how a finished racing game does it, read [SuperTuxKart](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/supertuxkart.md).

Caveats:
- The author says it is not feature complete yet.
- Crossings made procedurally had no driving paths yet when checked on 2026-12-29. Use the ready-made crossings for traffic.
