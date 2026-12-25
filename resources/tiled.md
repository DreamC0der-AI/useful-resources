---
title: Tiled — map editor for 2D games
url: https://github.com/mapeditor/tiled
topic: game-dev
tags: [game-dev, 2d-games, level-design, tilemap, pixel-art, desktop-app, open-source]
summary: Free, open-source desktop editor for drawing the maps and levels of tile-based 2D games such as RPGs and platformers, for Windows, macOS and Linux.
date_added: 2026-12-26
type: tool
author: Thorbjørn Lindeijer
---

Download: [GitHub Releases](https://github.com/mapeditor/tiled/releases), Flatpak or snap. Site: https://www.mapeditor.org/

Key features:
- Maps of any size, with any number of layers and tiles and any tile size.
- Several tilesets in one map, and a tileset can be changed at any time.
- Maps, layers, tiles and objects can carry your own properties, such as "spawn point" or "damage: 5", which the game code reads.
- Saves to TMX, a simple documented format.

Use with [Phaser](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/phaser.md): its [tilemaps skill](https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/skills/tilemaps/SKILL.md) covers loading Tiled maps and tile collision.

License: the editor is GPL; the `libtiled` library is BSD. The GPL covers the editor, not the maps you draw with it.

Caveats:
- It places tiles but does not draw them. Make the tiles in [Pixelorama](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/pixelorama.md) or use a free tileset.
- Packages from Linux distributions are often old; the README recommends the AppImage, Flatpak or snap.
