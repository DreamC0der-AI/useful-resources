---
title: A-Frame — 3D and VR scenes in a web page with HTML tags
url: https://github.com/aframevr/aframe
topic: game-engines
tags: [vr, webxr, 3d, webgl, threejs, javascript, html, game-dev, open-source]
summary: Free, MIT-licensed web framework for 3D, VR and AR scenes written as HTML tags, on top of Three.js. Runs in the browser on VR headsets, computers and phones, with nothing to install.
date_added: 2026-12-29
type: tool
author: A-Frame authors
---

**A complete scene.** Save it as an `.html` file and open it:

```html
<html>
  <head>
    <script src="https://aframe.io/releases/1.8.0/aframe.min.js"></script>
  </head>
  <body>
    <a-scene>
      <a-box position="-1 0.5 -3" rotation="0 45 0" color="#4CC3D9"></a-box>
      <a-sphere position="0 1.25 -5" radius="1.25" color="#EF2D5E"></a-sphere>
      <a-plane position="0 0 -4" rotation="-90 0 0" width="4" height="4" color="#7BC8A4"></a-plane>
      <a-sky color="#ECECEC"></a-sky>
    </a-scene>
  </body>
</html>
```

- Everything is an `<a-entity>` with *components* (geometry, material, light, sound, hand controllers). Write your own with `AFRAME.registerComponent`.
- Physics, particles, teleporting and multiplayer come from community components.
- Ctrl + Alt + I opens a visual inspector on any scene.

[Docs](https://aframe.io/docs/) · [Examples](https://aframe.io/examples/) · [Free course](https://aframe.io/school/)

**A-Frame or Three.js?** A-Frame for VR and for scenes made quickly. Plain [Three.js](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-js.md) for full control over a normal 3D game.

Caveat: VR in a browser needs the page to be served over HTTPS.
