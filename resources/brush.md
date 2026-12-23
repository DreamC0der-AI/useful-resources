---
title: Brush — 3D Gaussian splatting that runs on almost any device
url: https://github.com/ArthurBrussee/brush
topic: game-3d-assets
tags: [gaussian-splatting, 3d-reconstruction, 3d, computer-vision, webgpu, rust, open-source]
summary: Apache-2.0 3D reconstruction engine in Rust that trains and views Gaussian splats from photos on macOS, Windows, Linux, Android and in the browser. It works on AMD, NVIDIA and Intel graphics with no CUDA setup.
date_added: 2026-12-23
type: repo
author: Arthur Brussee
---

What it does:
- **Training**: takes COLMAP data or Nerfstudio-format datasets. You can move around the scene while it trains and compare it with the input photos.
- **Masks**: transparent images, or a `masks` folder to ignore parts of each photo (`--invert-masks` if yours are reversed).
- **Viewer**: opens `.ply` and `.compressed.ply`, streams from a URL on the web, and plays a `.zip` of splats as an animation.
- **CLI**: `brush --help`; add `--with-viewer` to any command to open the UI.

How to use:
- Web demo: https://arthurbrussee.github.io/brush-demo
- From source: Rust 1.88+, then `cargo run --release`.
- Optional training charts through rerun: `cargo install rerun-cli`, then open `brush_blueprint.rbl`.

License and cost: Apache-2.0 and free.

Caveats:
- The web version needs Chrome 134+ or Edge; the README lists Windows and macOS only, not Firefox or Safari.
- It does not work out camera positions from raw photos. Run COLMAP or similar first.
- The result is a splat, not a clean mesh, so it can't go straight to CAD or 3D printing.
- The README says this is a public fork of a google-research project and not an official Google product.
