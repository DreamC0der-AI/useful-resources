---
title: Jolt Physics — C++ physics engine for games and VR
url: https://github.com/jrouwe/JoltPhysics
topic: game-dev
tags: [physics-simulation, game-dev, cpp, vr, ragdoll, vehicles, soft-body, open-source]
summary: Free, MIT-licensed C++ physics and collision library built for many CPU cores, used by Horizon Forbidden West and Death Stranding 2. Covers rigid bodies, ragdolls, characters, vehicles, cloth, hair and water.
date_added: 2026-12-26
type: tool
author: Jorrit Rouwe
---

Start with [HelloWorld.cpp](https://github.com/jrouwe/JoltPhysics/blob/master/HelloWorld/HelloWorld.cpp) or the [CMake example project](https://github.com/jrouwe/JoltPhysicsHelloWorld). [Try the samples in a browser](https://jrouwe.nl/jolt/samples/Samples.html). Docs: https://jrouwe.github.io/JoltPhysics/

Key features:
- Shapes from spheres to triangle meshes and terrain, with collision that does not miss fast objects.
- Joints with motors, animated ragdolls, two kinds of player character, cars, tanks and motorcycles.
- Soft bodies and cloth, hair on the GPU, floating in water.
- Levels can load and collision checks can run in the background while the simulation runs.
- The simulation is deterministic: an online game can send only the inputs. The docs list the limits.

Needs C++17 and Visual Studio 2022, Clang 16 or GCC 12, or newer. Runs on Windows, Linux, macOS, Android and iOS. For the web there is [JoltPhysics.js](https://github.com/jrouwe/JoltPhysics.js).

Caveats:
- It is a library for programmers. For a browser game, [Rapier](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/rapier.md) is easier to add.
- Physics is approximate and made for games, not for engineering. Soft bodies do not collide with each other.
