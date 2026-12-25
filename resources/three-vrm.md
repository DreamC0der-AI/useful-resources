---
title: three-vrm — anime-style VRM characters in Three.js
url: https://github.com/pixiv/three-vrm
topic: game-3d-assets
tags: [vrm, avatars, characters, anime, threejs, 3d, animation, typescript, open-source]
summary: Free, MIT-licensed library from pixiv that loads VRM avatars, the common format for 3D anime characters, into a Three.js page or game.
date_added: 2026-12-26
type: tool
author: pixiv
---

Install: `npm install three @pixiv/three-vrm`. [Examples](https://pixiv.github.io/three-vrm/packages/three-vrm/examples) · [Guides](https://github.com/pixiv/three-vrm/tree/dev/guides) · [API](https://pixiv.github.io/three-vrm/docs/modules/three-vrm)

**Load a character:**

```js
const loader = new GLTFLoader();
loader.register((parser) => new VRMLoaderPlugin(parser));
loader.load('/models/character.vrm', (gltf) => {
  const vrm = gltf.userData.vrm;
  scene.add(vrm.scene);
});
```

- Call `vrm.update(delta)` every frame, or hair, clothes and expressions do not move.
- With `WebGPURenderer`, use `MToonNodeMaterial` from `@pixiv/three-vrm/nodes` (three r174 or newer).

Caveats:
- It loads characters and does not make them. You need a `.vrm` file.
- Each VRM file carries its own usage terms from its creator. Check them before putting a character in a game.
