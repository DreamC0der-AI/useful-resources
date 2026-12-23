---
title: Humanoit — open-source browser editor to shape, dress and animate 3D characters
url: https://github.com/azakhary/humanoit
topic: game-3d-assets
tags: [3d, character-creation, avatars, hair-grooming, cloth-simulation, animation, rigging, threejs, webgl, game-dev, open-source]
summary: Free, MIT-licensed Three.js editor that combines MetaHuman-style body/face sculpting, strand-based hair grooming and pattern-based clothing with cloth sim in one browser tab, exporting rigged GLB, OBJ and more.
date_added: 2026-12-19
type: tool
author: Avetis Zakharyan
---

Live editor: https://humanoit.dev/ · Editor guide: https://github.com/azakhary/humanoit/blob/main/docs/editor.md

Key features:
- Body and face: parametric body measurements (pin height, tweak others), face sculpting with landmark markers, expressions; Petite and Anime templates.
- Hair: pick a hairstyle, then comb, trim and tint individual strands/locks.
- Clothing: draw 2D garment patterns, sew panels and simulate drape; re-check fit after changing proportions.
- Animation: idle and other clips, hand poses, rigging; measurement tools with guides.
- Export: editable `.humanoit` project, rigged GLB (posed, with wardrobe), neutral animation-rig GLB, OBJ, measurements CSV, PNG viewport image.
- MCP/browser guide for connecting an AI assistant; no AI account required.

Run locally: Node 22.12+; `npm ci && npm run dev`, open `localhost:5848/editor`. Desktop Chrome or Edge only. The local "Humanoit Companion" process is required (prepares character files, runs optional tools like cloth sim); first setup downloads ~186 MB.

Licence: code, docs and the Soft Porcelain skin maps are MIT. Character models, rig data and other assets carry their own terms (some Unreal Engine publisher terms; SAFE-Hair photo-hair generation is noncommercial research only). Check LICENSES.md before sharing exports. Donations optional.
