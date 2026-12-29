---
title: Veloren — complete open-source voxel RPG in Rust
url: https://github.com/veloren/veloren
topic: game-engines
tags: [game-dev, rpg, voxel, open-world, multiplayer, rust, procedural-generation, complete-game, open-source]
summary: A free multiplayer action RPG set in a large generated voxel world, with its full Rust source code. Useful for studying world generation, combat, creature behavior and client-server multiplayer.
date_added: 2026-12-29
type: repo
author: Veloren contributors
---

**When to use it:** to see how a large open-world game is put together. It is too big to be a first template.

**Where to look** (folders in the repo):

| Folder | What is in it |
| --- | --- |
| `world` | making the world |
| `rtsim` | simulating the world's inhabitants |
| `server`, `server/agent` | the game server, and how creatures decide |
| `common` | rules shared by server and client |
| `network` | the network layer |
| `voxygen`, `voxygen/anim` | the game client people see, and its animation |

- Play it: https://veloren.net, best through the Airshipper launcher, because old versions stop working with the public server.
- [The Veloren book](https://book.veloren.net) explains building and contributing.
- Development happens on [GitLab](https://gitlab.com/veloren/veloren).

License: GPL version 3 or later. A game that contains its code must be released under the GPL with its source. Learning from it and writing your own is fine.
