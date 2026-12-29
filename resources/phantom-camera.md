---
title: Phantom Camera — follow and cutscene cameras for Godot
url: https://github.com/ramokz/phantom-camera
topic: game-engines
tags: [godot, camera, game-dev, 2d-games, 3d, open-source]
summary: Free, MIT-licensed Godot 4 plugin for 2D and 3D cameras that follow the player smoothly, keep several characters in view, look at a target and glide between shots. Similar to Unity's Cinemachine.
date_added: 2026-12-29
type: tool
author: Marcus Skov (ramokz)
---

**Install:** search "Phantom Camera" in Godot's AssetLib, take only the `phantom_camera` folder, then turn it on in Project Settings > Plugins. Examples are in `res://addons/phantom_camera/examples`. [Docs](https://phantom-camera.dev)

**How it works:** you need one normal camera, a `PhantomCameraHost` and one or more `PhantomCamera` nodes. The one with the highest priority controls the view. Raise the priority of another and the view glides to it, which is all a simple cutscene needs.

| Follow mode | Use it for |
| --- | --- |
| Glued | sticking exactly to the target |
| Simple | following with distance and smoothing |
| Group | keeping several characters in view |
| Path | a camera that stays on a rail |
| Framed | staying still until the player nears the edge |
| Third person (3D) | behind the player, without going through walls |

Caveat: the README has an "AI / LLM Policy" that says use of AI is not permitted "in any shape or form". It stands next to the rules for contributing, and the MIT license has no such limit, but do not send AI-written code or reports to the project.
