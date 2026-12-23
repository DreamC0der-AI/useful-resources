---
title: OrcaSlicer — open-source slicer for 3D printing
url: https://github.com/OrcaSlicer/OrcaSlicer
topic: cad-3d-modeling
tags: [3d-printing, slicer, 3d, desktop-app, open-source]
summary: Free AGPL-3.0 slicer for Windows, macOS and Linux that turns 3D models into print files for Bambu Lab, Prusa, Creality, Voron and many other printers. It is known for built-in calibration tools and fine control over walls, seams and supports.
date_added: 2026-12-23
type: tool
author: SoftFever and OrcaSlicer contributors
---

Key features:
- **Calibration**: guided tests for temperature, flow rate, retraction and more. Guide: https://www.orcaslicer.com/wiki/calibration_guide
- **Quality**: precise walls, scarf seams, sandwich wall order and polyholes for accurate holes.
- **Supports and overhangs**: changes to geometry and support placement for hard-to-print shapes.
- **Network printing**: works with Klipper, PrusaLink and OctoPrint.
- **Special printers**: belt printers, and IDEX/IQEX machines that print copies in parallel.

How to install:
- Windows: installer from the releases page, or `winget install --id=SoftFever.OrcaSlicer -e`
- macOS: universal DMG, or `brew install --cask orcaslicer`
- Linux: `flatpak install flathub com.orcaslicer.OrcaSlicer`, or an AppImage
- Releases: https://github.com/OrcaSlicer/OrcaSlicer/releases/latest · Wiki: https://www.orcaslicer.com/wiki

Klipper users should add `[exclude_object]` and `[gcode_arcs]` with `resolution: 0.1` to `printer.cfg`.

License and cost: AGPL-3.0 and free.

Caveat: fake sites imitate this project. The README names orca-slicer[.]com and orcaslicer[.]net as malicious; the only official website is www.orcaslicer.com.
