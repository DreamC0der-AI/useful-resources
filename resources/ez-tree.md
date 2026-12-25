---
title: EZ-Tree — 3D tree generator for Three.js
url: https://github.com/dgreenheck/ez-tree
topic: game-3d-assets
tags: [procedural-generation, trees, vegetation, 3d, threejs, game-assets, game-dev, open-source]
summary: Free, MIT-licensed tree generator: shape a tree in the browser and export it as a GLB model or PNG, or grow trees in code inside a Three.js game, with wind and simpler versions for far away.
date_added: 2026-12-26
type: tool
author: Daniel Greenheck
---

**Without code**: open https://eztree.dev, change the settings, export `.glb` or `.png`. A GLB opens in Blender, Godot, Unity and Unreal.

**In code**: `npm i @dgreenheck/ez-tree`, then:

```js
const tree = new Tree();
tree.loadPreset('Ash Medium');
tree.generateLODs();   // or tree.generate() for one full-detail tree
scene.add(tree);
// each frame: tree.update(time) moves the leaves in the wind
```

- `options.seed` gives the same tree every time; a new seed gives a new one.
- Settings cover bark, branches (levels, angle, length, twist) and leaves (type, count, size, tint). Call `generate()` again after a change.
- For a forest, use `generateLODs()`: trees switch to about 40% and then 20% of the triangles as they get farther away.

**EZ-Tree or [TreeGen Studio](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/procthreetree.md)?** EZ-Tree is a small library that is easy to use in Three.js. TreeGen Studio has many more plants and plugins for Unity, Unreal, Godot and Blender.
