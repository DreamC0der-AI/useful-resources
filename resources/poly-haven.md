---
title: Poly Haven — free realistic 3D models, textures and lighting
url: https://polyhaven.com
topic: game-3d-assets
tags: [3d-models, textures, hdri, pbr, cc0, blender, api, game-assets, 3d]
summary: Library of high-quality 3D models, surface textures and HDRI lighting images, all CC0: free for any use, also commercial, with no account or credit. Has a free API, so an agent or script can find and download files.
date_added: 2026-12-24
type: assets
author: Poly Haven
---

**When to use it:** realistic objects, materials or lighting for Blender, a game, a product render or a web scene. For a matching cartoon style, use [KayKit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/kaykit.md).

By hand: [models](https://polyhaven.com/models), [textures](https://polyhaven.com/textures), [HDRIs](https://polyhaven.com/hdris).

By script (always send a User-Agent that names your app):

```bash
curl -H "User-Agent: MyApp/1.0" "https://api.polyhaven.com/assets?type=models"
curl -H "User-Agent: MyApp/1.0" "https://api.polyhaven.com/files/ASSET_ID"
```

The first call lists the assets with their ids, names, categories and tags; the second gives the download links by resolution and format. [API documentation](https://redocly.github.io/redoc/?url=https://api.polyhaven.com/api-docs/swagger.json&nocors), [terms](https://github.com/Poly-Haven/Public-API/blob/master/ToS.md).

[MCP for Blender](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/mcp-for-blender.md) can bring Poly Haven files straight into Blender.

Tips:
- Use 1K or 2K textures for the web and games, and 4K or more only for close-up renders.
- An HDRI alone often makes a dull render look realistic.

License: the assets are CC0. An app that uses the live API must show a small credit such as "Powered by Poly Haven"; downloaded files need none.
