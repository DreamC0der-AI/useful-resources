---
title: Mesh2Motion — add a skeleton and animations to a 3D character
url: https://github.com/Mesh2Motion/mesh2motion-app
topic: game-3d-assets
tags: [rigging, animation, characters, 3d, game-assets, game-dev, gltf, cc0, open-source]
summary: Free, open-source web app, similar to Mixamo, that puts a skeleton into your 3D model and gives it ready-made animations such as walking. Its models, skeletons and animations are CC0, free for any use.
date_added: 2026-12-26
type: tool
author: Mesh2Motion
---

**Use it** at https://app.mesh2motion.org/ :
1. Import a model as GLB or GLTF.
2. Pick the kind of skeleton.
3. Move the joints so they fit inside the model, and test.
4. Try the animations, tick the ones you want, export as GLB or GLTF.

The export loads in [Three.js](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-js.md), Godot and Blender.

Run it yourself: `npm install && npm run dev`, or `docker-compose up -d` and open http://localhost:3000. Blender sources of the animations: [mesh2motion-assets](https://github.com/Mesh2Motion/mesh2motion-assets).

License: code MIT, art assets CC0 (stated in the README).

Caveats:
- Only GLB and GLTF. Convert FBX or OBJ in Blender first.
- You place the joints by hand, so allow time to adjust them.
- Need a character that already moves? [KayKit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/kaykit.md) has animated ones.
