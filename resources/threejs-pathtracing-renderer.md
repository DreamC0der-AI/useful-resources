---
title: THREE.js PathTracing Renderer — realistic real-time light in the browser
url: https://github.com/erichlof/THREE.js-PathTracing-Renderer
topic: game-dev
tags: [threejs, path-tracing, ray-tracing, rendering, glsl, shaders, webgl, 3d, game-dev, open-source]
summary: Real-time path tracing (ray tracing with bounced light) on Three.js and WebGL 2, with realistic reflections, glass, soft shadows and global illumination, also on phones. Free under CC0, with about 50 live demos to copy from; scenes are written in GLSL shader code.
date_added: 2026-12-27
type: repo
author: Erich Loftis (erichlof)
---

**Is it the right tool?**
- Good for: learning path tracing, a showcase scene, or a small game built from simple shapes.
- Not a drop-in renderer: it does not draw an existing Three.js `Scene`. Each scene is described by hand in a fragment shader.
- To path trace a normal Three.js scene, look at [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) (MIT, on npm) instead. Its current version needs WebGPU, which its README calls not yet stable.

**Start:** there is no npm package and no build step.
1. `git clone --depth 1 https://github.com/erichlof/THREE.js-PathTracing-Renderer`
2. Serve the folder, for example `python3 -m http.server`, and open `/Geometry_Showcase.html`. Opening the file directly does not work, because shaders are loaded with requests.

**Make your own scene:** copy the three files of the closest demo.
1. `<Name>.html`: change the scene script it loads.
2. `js/<Name>.js`: `initSceneData()` sets `demoFragmentShaderFileName`, the camera and `sceneIsDynamic`; `updateVariablesAndUniforms()` runs every frame. The file ends with `init()`.
3. `shaders/<Name>_Fragment.glsl`: set the `N_SPHERES`-style counts, place objects in `SetupScene()`, and test each one in `SceneIntersect()`. An object takes a position, emission (light), color and a type: `LIGHT`, `DIFF` (matte), `REFR` (glass), `SPEC` (metal), `COAT` (clear coat).

Ready-made ray tests for each shape are shader chunks in `js/PathTracingCommon.js`, such as `#include <pathtracing_sphere_intersect>`. The BVH builder is `js/BVH_Quick_Builder.js`.

**Best demos, with their code** (code links are at a fixed commit; [all demos](https://github.com/erichlof/THREE.js-PathTracing-Renderer#live-demos)):
- Basic shapes: spheres, boxes, cones, a torus, glass and metal; the simplest one to copy. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Geometry_Showcase.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Geometry_Showcase.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Geometry_Showcase_Fragment.glsl)
- Material types: matte, glass, metal, clear coat, car paint, skin-like and jade-like. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Switching_Materials.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Switching_Materials.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Switching_Materials_Fragment.glsl)
- Your own 3D model: loads a glTF model and builds its BVH (the tree that makes ray tests fast). [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/BVH_Point_Light_Source.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/BVH_Point_Light_Source.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/BVH_Point_Light_Source_Fragment.glsl)
- Model viewer: glTF model with an HDR background and sun controls. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/GLTF_Model_Viewer.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/GLTF_Model_Viewer.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Gltf_Viewer_Fragment.glsl)
- Moving model: a textured model that moves and turns. No bone animation. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/BVH_Animated_Model.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/BVH_Animated_Model.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/BVH_Animated_Model_Fragment.glsl)
- HDR lighting: a 100,000-triangle dragon lit by an HDR photo. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/HDRI_Environment.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/HDRI_Environment.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/HDRI_Environment_Fragment.glsl)
- Moving game scene: moving objects with fast, slightly less exact light. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/GameEngine_PathTracer.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/GameEngine_PathTracer.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/GameEngine_PathTracer_Fragment.glsl)
- Ocean and sky: waves, clouds and a physical sky. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Ocean_And_Sky_Rendering.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Ocean_And_Sky_Rendering.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Ocean_And_Sky_Rendering_Fragment.glsl)
- Terrain: procedural land, drawn by ray marching. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Terrain_Rendering.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Terrain_Rendering.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Terrain_Rendering_Fragment.glsl)
- Fog and light beams: god rays through thin fog. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Light_Shafts.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Light_Shafts.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Light_Shafts_Fragment.glsl)
- Cutting shapes: join, subtract or intersect two shapes (CSG). [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Constructive_Solid_Geometry_Viewer.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Constructive_Solid_Geometry.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Constructive_Solid_Geometry_Fragment.glsl)
- Hidden light: bi-directional path tracing, for a room lit through a barely open door. [demo](https://erichlof.github.io/THREE.js-PathTracing-Renderer/Bi-Directional_Difficult_Lighting.html), [scene](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/js/Bi-Directional_Difficult_Lighting.js), [shader](https://github.com/erichlof/THREE.js-PathTracing-Renderer/blob/696eeb5bc0d3411225836c653df05e0abd0a2f4f/shaders/Bi-Directional_Difficult_Lighting_Fragment.glsl)

**Whole games made with it:** [AntiGravity Pool](https://github.com/erichlof/AntiGravity-Pool), [Path Traced Pong](https://github.com/erichlof/PathTracedPong), and two unfinished ones, [The Sentinel: 2nd Look](https://github.com/erichlof/TheSentinel-2nd-Look) and [Glider Ball 3D](https://github.com/erichlof/Glider-Ball-3D).

**Tips and limits:**
- With `sceneIsDynamic = false` the picture gets cleaner while the camera is still; the author says about 500 to 3,000 samples. With `true` it restarts every frame and relies on the built-in denoiser.
- If it is slow, lower `pixelRatio` (0.5 is half resolution). Simple shapes are much cheaper than triangle models, above all on phones.
- The author reports 30 to 60 frames per second even on phones; this was not tested here.
- It ships its own Three.js (release 187) in `js/`. Keep that copy instead of mixing in another version.
- CC0 covers the author's code. The bundled Three.js files are MIT, the README's Arthur Appel photos belong to IBM, and the sample 3D models state no license of their own, so use your own models.
