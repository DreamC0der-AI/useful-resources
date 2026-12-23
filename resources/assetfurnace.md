---
title: AssetFurnace (Image to 3D Lab) — local text or image to rigged, game-ready 3D assets
url: https://github.com/Bingeljell/image-to-3dlab
topic: game-3d-assets
tags: [3d, image-to-3d, 3d-modeling, rigging, animation, game-dev, mcp, ai-agents, local-first, apple-silicon, python, open-source]
summary: Apache-2.0 studio that turns a sentence or picture into a textured 3D model on your own Mac or PC, then cleans it up, rigs it and animates it as a GLB. It wraps Pixal3D, TRELLIS.2 and Hunyuan3D, and coding agents can run it through MCP.
date_added: 2026-12-23
type: repo
author: Bingeljell
---

AssetFurnace is the new name of Image to 3D Lab; it is the same repository.

What it does:
- **Create**: a sentence or picture becomes a textured model. FLUX.2 klein or Qwen-Image draws the picture locally if you start from text.
- **Finish**: cuts the mesh down, compresses textures, and "Pixel Match" copies the real pixels of your picture onto the model so text and faces stay sharp.
- **Rig and animate**: fits a skeleton to humanoids and applies one of 21 moves, for Godot, Unity, Unreal, Blender or three.js.
- **Prop sheets**: one picture of nine props becomes nine separate models with levels of detail.
- **License records**: each run writes a file listing the licenses behind the asset.

How to use:
- Mac or Linux: `curl -fsSL https://assetfurnace.com/install.sh | bash`. Windows (limited testing): `irm https://assetfurnace.com/install.ps1 | iex`. Read the script first; it downloads no model weights without asking.
- In Setup & Status pick an engine. The README recommends starting with Pixal3D (8.4 GB of weights).
- Claude Code: `claude mcp add assetfurnace -- ~/image-to-3dlab/lab mcp`
- Guide: https://assetfurnace.com/blog/how-to-use-assetfurnace

Hardware: an Apple Silicon Mac (32 GB recommended), or Linux with an NVIDIA card (24 GB tested) or an AMD card with ROCm. Finish and rigging need Blender 4.2+. Pixal3D takes about 6 minutes per model on a base M5 MacBook.

License and cost: the app is Apache-2.0 and free to run locally, with no credits. AssetFurnace Cloud is a separate paid option for people without a suitable GPU.

Caveats:
- Model weights keep their own licenses. Hunyuan3D weights are not licensed for use in the EU, the UK or South Korea. Pixal3D and TRELLIS.2 output is classed as fine for commercial use, with some banned uses such as weapons.
- Anonymous usage counts are sent once a day; turn them off on the About page.
- The NVIDIA routes for TRELLIS.2 and Hunyuan3D-2.1 are marked as not yet tested on real hardware.
