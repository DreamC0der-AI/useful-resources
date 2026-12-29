---
title: LimboAI — enemy and NPC behavior for Godot
url: https://github.com/limbonaut/limboai
topic: game-engines
tags: [godot, game-ai, npc, behavior-tree, state-machine, game-dev, cpp, open-source]
summary: Free, MIT-licensed Godot 4 plugin for enemies and characters that patrol, chase, attack and react, using behavior trees and state machines. Has a visual editor, a live debugger and a demo project with a tutorial.
date_added: 2026-12-29
type: tool
author: Serhii Snitsaruk (limbonaut)
---

**Install the version that fits your Godot:** LimboAI 1.9.x needs Godot 4.8; 1.8.x and 1.7.x are for 4.6 and 4.7; 1.6.x for 4.4 to 4.6. Get it from AssetLib in Godot or from [Releases](https://github.com/limbonaut/limboai/releases).

**Which part for what:**

| Need | Use |
| --- | --- |
| "Patrol; if you see the player, chase; if close, attack" | behavior tree, run by a `BTPlayer` node |
| Clear modes such as idle, run, jump, dead | state machine: `LimboHSM` with `LimboState` |
| Both: a mode with complex behavior inside | `BTState`, a tree inside a state |
| Sharing what an enemy knows, such as its target | the `Blackboard` |

- Write your own steps in GDScript by extending `BTAction` or `BTCondition`.
- State machines are set up in code; only the trees have an editor.
- When an enemy does something odd, watch its tree in the visual debugger while the game runs.

Learn it from the demo: open `demo/scenes/showcase.tscn`. [Introduction to behavior trees](https://limboai.readthedocs.io/en/stable/behavior-trees/introduction.html) · [Docs](https://limboai.readthedocs.io/en/stable/)

For JavaScript games, use [Yuka](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/yuka.md) instead.
