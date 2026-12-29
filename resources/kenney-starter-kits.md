---
title: Kenney Starter Kits — six playable game templates for Godot
url: https://github.com/KenneyNL
topic: game-engines
tags: [godot, game-dev, templates, fps, city-builder, platformer, racing, game-assets, low-poly, open-source]
summary: Small, playable Godot projects to build your own game from: first-person shooter, 3D city builder, racing, 3D platformer, match-3 and a basic lit scene. MIT code, with free CC0 models, sprites and sounds inside.
date_added: 2026-12-29
type: repo
author: Kenney
---

**When to use it:** start from the nearest kit and change it, so movement, camera and models work from the first minute.

| Kit | What already works |
| --- | --- |
| [FPS](https://github.com/KenneyNL/Starter-Kit-FPS) | walking, jumping, shooting, switching weapons, enemies |
| [City Builder](https://github.com/KenneyNL/Starter-Kit-City-Builder) | placing, rotating and removing buildings, camera, saving and loading |
| [Racing](https://github.com/KenneyNL/Starter-Kit-Racing) | arcade driving, smoke, tracks built from tiles |
| [3D Platformer](https://github.com/KenneyNL/Starter-Kit-3D-Platformer) | double jump, coins, falling platforms, camera, gamepad |
| [Match-3](https://github.com/KenneyNL/Starter-Kit-Match-3) | swapping tiles, animations, particles, sounds |
| [Basic Scene](https://github.com/KenneyNL/Starter-Kit-Basic-Scene) | a bright, pleasant light setup with a small arena |

**Use one:** `git clone https://github.com/KenneyNL/Starter-Kit-FPS`, then import the folder in [Godot](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/godot.md). They are made with Godot 4.6.

**Change it without code:**
- FPS: copy a file in `weapons/`, change damage, cooldown and spread in the inspector, then add it to the `Weapons` list of the `Player` node.
- City Builder: copy a file in `structures/`, set the model, then add it to the `Structures` list of the `Builder` node.

**Good next steps:** [LimboAI](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/limboai.md) for smarter enemies, [Phantom Camera](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/phantom-camera.md) for the camera, [KayKit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/kaykit.md) for more models.

License: MIT for the code. The README of each kit says the sprites, models and sounds are CC0.
