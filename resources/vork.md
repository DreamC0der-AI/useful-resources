---
title: vork — 3D, VFX and motion graphics engine for AI agents
url: https://github.com/voyager-so/vork
topic: video-animation
tags: [3d, animation, video, motion-graphics, rendering, vfx, ai-agents, agent-skills, claude-code, rust, open-source]
summary: Open-source (MIT or Apache-2.0) engine that lets a coding agent write a 3D or 2D shot as a scene file, render a preview on your own GPU, look at the frame and fix it. It covers path tracing, titles and charts, rigid bodies, fluids, fire and smoke.
date_added: 2026-12-23
type: repo
author: Voyager
---

How it works: scenes are plain files you can read, diff and re-render, so the output is rendered from code and is not AI-generated video.

What it does:
- **Rendering**: full path tracing (`std/path`), a faster ray-traced final look (`std/final`) and quick previews (`std/previs`). Light is spectral, so glass splits colours.
- **Simulation and modeling**: rigid bodies, fluids, fire, smoke, terrain, rigging and solid modeling; imports glTF and USD.
- **2D motion graphics**: titles, charts, captions timed to footage, and video compositing.
- **For agents**: `vork help` is written for agents, error messages name the fix, and a kept-alive session re-renders most edits quickly. Python and TypeScript SDKs are included.

How to use:
- Mac and Linux: `curl -fsSL https://vork.world/install | sh`. Windows PowerShell: `irm https://vork.world/install.ps1 | iex`. Release archives with checksums are on GitHub.
- `vork init my-shot`, `cd my-shot`, `vork skills add`, then `vork render scene.json --profile std/previs --out preview.png`.
- Video output on Windows and Linux needs FFmpeg.

Examples: https://github.com/voyager-so/vork-examples

License and cost: the engine is free and runs in full on your own GPU. Vork cloud, for people without a suitable GPU, is a separate hosted service. Example assets keep their own licenses.

Caveats:
- Needs an Apple Silicon Mac on macOS 15+, or a recent GPU with Vulkan ray queries (NVIDIA on Windows or Linux, AMD on Linux). CPU rendering is opt-in and slow to set up.
- The speed claims against Blender EEVEE, Remotion and HyperFrames are the project's own benchmarks.
