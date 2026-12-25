---
title: Rapier — 2D and 3D physics engine for Rust and JavaScript
url: https://github.com/dimforge/rapier
topic: game-dev
tags: [physics-simulation, game-dev, rust, javascript, webassembly, python, threejs, bevy, open-source]
summary: Free, open-source (Apache 2.0) physics engine that makes objects fall, bounce and collide in 2D and 3D. Works in the browser through npm packages, in Rust and Bevy, and from C, C++ and Python.
date_added: 2026-12-26
type: tool
author: Dimforge
---

Docs: https://rapier.rs/docs/ · Examples: `cargo run --release --bin all_examples3`

**Which package:**

| Need | Package |
| --- | --- |
| Browser, simplest setup with any bundler | `@dimforge/rapier3d-compat` or `rapier2d-compat` |
| Browser, smaller download | `@dimforge/rapier3d` or `rapier2d` (the bundler must support `.wasm`) |
| Faster, on browsers with SIMD | `@dimforge/rapier3d-simd` |
| Same result on every machine, for example for online games | `@dimforge/rapier3d-deterministic` |
| Rust | `rapier3d`, `rapier2d` (add `-f64` for double precision) |
| Bevy | `bevy_rapier3d`, `bevy_rapier2d` |
| Python (3D only) | `rapier3d` |

- With [Three.js](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-js.md), Rapier computes positions and Three.js draws: after each physics step, copy each body's position and rotation to its mesh.
- In Rust, turn on the `parallel` feature for large scenes.

Caveats:
- The normal JavaScript build gives repeatable results only on the same machine.
- For a large C++ game, compare [Jolt Physics](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/jolt-physics.md). For robot research, see [MuJoCo](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/mujoco.md).
