---
title: three.quarks — particles and explosions for Three.js
url: https://github.com/Alchemist0823/three.quarks
topic: game-dev
tags: [threejs, vfx, particles, game-dev, webgl, webgpu, javascript, open-source]
summary: Free, MIT-licensed particle system for Three.js: fire, smoke, explosions, sparks, magic and trails, with a visual editor and import of Unity particle effects.
date_added: 2026-12-26
type: tool
author: Forrest Sun (Alchemist0823)
---

Install: `npm install three.quarks` (0.18 needs three 0.182 or newer). [Visual editor](https://quarks.art/create)

**How to use:**
1. Make one `BatchedRenderer` and add it to the scene. It draws all effects together, which keeps the game fast.
2. Make a `ParticleSystem`: life, speed, size, color, how many per second, start shape, material.
3. Add `particles.emitter` to the scene and call `batchRenderer.addSystem(particles)`.
4. In the draw loop, call `batchRenderer.update(delta)` with the seconds since the last frame.

- With `WebGPURenderer`, import from `three.quarks/webgpu` instead.
- Effects can be saved and loaded as JSON, so one made in the editor can be used in code.

Caveats:
- Nothing shows if step 3 or 4 is missing.
- Colors of overlapping see-through particles can differ a little between WebGL and WebGPU.
- For how to design an effect, read the [VFX skill](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-aaa-vfx-builder/SKILL.md) in [Three.js Game Skills](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/threejs-game-skills.md).
