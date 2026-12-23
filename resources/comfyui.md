---
title: ComfyUI — make images, video and audio with open models
url: https://github.com/Comfy-Org/ComfyUI
topic: images-diagrams
tags: [image-generation, image-editing, video, audio, diffusion, node-editor, local-first, desktop-app, mcp, open-source]
summary: GPL-3.0 app for generating and editing images, video, music and 3D with open models such as Flux, Qwen Image, Stable Diffusion and Wan. You connect steps in a visual graph, start from ready-made templates, and run it offline on your own computer.
date_added: 2026-12-24
type: tool
author: Comfy Org
---

**When to use it:** free image or video generation with full control: inpainting, upscaling, keeping a character consistent, or the same steps over many images.

Start:
1. Install [Comfy Desktop](https://www.comfy.org/download) (Windows, macOS), or on Linux: clone the repo, `pip install -r requirements.txt`, `python main.py`.
2. Open a template from the [workflow library](https://comfy.org/workflows/) and let it tell you which models to download.
3. Change the prompt and run. Change one setting at a time.

Good to know:
- Drag an image made by ComfyUI onto the canvas to get back the whole workflow that made it.
- Workflows are JSON files, and a [local API](https://docs.comfy.org/development/comfyui-server/api-examples) can run them from code.
- `--offline` switches off the paid API nodes.
- The README says big models can run from 4 GB of graphics memory with 8 GB of RAM, but more is much faster.

Caveats:
- Comfy Cloud and "partner nodes" (closed models) cost money. The local app with open models is free.
- Custom nodes are other people's code running on your computer: install only well-known ones.
- Each model has its own license, and some forbid commercial use.

Popularity: about 153,000 GitHub stars when checked on 2026-12-24.
