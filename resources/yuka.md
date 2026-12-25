---
title: Yuka — enemy and character AI for JavaScript games
url: https://github.com/Mugen87/yuka
topic: game-dev
tags: [game-ai, game-dev, javascript, pathfinding, npc, steering, threejs, open-source]
summary: Free, MIT-licensed JavaScript library for game characters that chase, flee, follow paths, find their way around walls, see and remember the player, and decide what to do. Works with any 3D engine.
date_added: 2026-12-26
type: tool
author: Michael Herzog (Mugen87)
---

Install: `npm install yuka`. [Docs](https://mugen87.github.io/yuka/docs/) · [Live examples](https://mugen87.github.io/yuka/examples/)

**What to use for what:**

| Goal | Part of Yuka |
| --- | --- |
| chase, flee, wander, move as a group | steering behaviors on a `Vehicle` |
| walk around walls | navigation mesh and graph search |
| notice the player and remember where they were | vision and short-term memory |
| patrol, then attack, then retreat | state machine, or goals for more complex plans |
| "rather close and low on health, so hide" | fuzzy logic |
| do something when a character enters an area | triggers |
| save the game | JSON export and import |

Yuka computes and does not draw: each frame, update its `EntityManager`, then copy each entity's position and rotation to its [Three.js](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-js.md) mesh.

Caveats:
- This is classic game AI made of rules, not a language model.
- The last npm release (0.7.8) is from September 2022. It has no dependencies, so it still installs, but do not expect new features.
