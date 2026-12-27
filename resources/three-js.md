---
title: Three.js — 3D graphics in the browser
url: https://github.com/mrdoob/three.js
topic: game-dev
tags: [threejs, 3d, webgl, webgpu, javascript, game-dev, web-graphics, open-source]
summary: The most used JavaScript library for 3D in a web page: scenes, cameras, lights, materials, model loading and animation with WebGL or WebGPU. Free under MIT; use it for 3D browser games, product viewers and 3D websites.
date_added: 2026-12-26
type: tool
author: mrdoob and contributors
---

Install: `npm install three`, then `import * as THREE from 'three'`. Extra parts such as `GLTFLoader` and `OrbitControls` are under `three/addons/`.

Links: [examples](https://threejs.org/examples/) (the fastest way to find how to do something), [manual](https://threejs.org/manual/), [docs](https://threejs.org/docs/), [migration guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide).

**Smallest working scene**: make a `Scene`, a `PerspectiveCamera` and a `WebGLRenderer`, add a `Mesh` (geometry + material), then draw with `renderer.setAnimationLoop(fn)`.

It only draws. For a game, add:
- physics: [Rapier](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/rapier.md)
- particles and explosions: [three.quarks](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-quarks.md)
- realistic light, glass and reflections: [THREE.js PathTracing Renderer](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/threejs-pathtracing-renderer.md)
- enemy behavior: [Yuka](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/yuka.md)
- trees: [EZ-Tree](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ez-tree.md); anime characters: [three-vrm](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-vrm.md)
- instructions for a coding agent: [Three.js Game Skills](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/threejs-game-skills.md)

Caveats:
- The API changes between releases, and models often write code for an older one. Pin the version (0.188 on 2026-12-26) and check the migration guide.
- Cloning the full repo downloads about 2 GB; use `--depth=1`.
- For a 2D game, [Phaser](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/phaser.md) is a better start.
