---
title: Papercraft — pop-up paper worlds for games, web pages and films
url: https://github.com/xikhar/papercraft
topic: video-animation
tags: [animation, video, threejs, papercraft, 3d, games, web-design, agent-skills, claude-code, codex, open-source]
summary: Free (MIT) agent skill that builds scenes, games, web pages and videos in one handmade pop-up book style: printed cardstock that folds up on hinges, with soft shadows, a miniature lens and paper sounds. Made in code with three.js or Canvas; exports MP4.
date_added: 2026-12-28
type: skill
author: xikhar
---

**When to use it:** something should look, move or sound like paper: a paper diorama, pop-up storybook, cut-out animation or paper interface. Not for real folding instructions or printable patterns.

## Start

```bash
npx skills add xikhar/papercraft
```

Then ask, for example: "a small three.js scene of a harbour town that folds up out of the ground", "make our bakery landing page feel like a pop-up storybook", or "an 8-second vertical Reel of a paper lighthouse town waking up at dawn".

Export with Playwright, Chrome and ffmpeg: `python skills/papercraft/scripts/capture.py <project folder> --size reel "clip:timeline=8,30" --audio`.

## What is inside

- [The paper look in 12 rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/paper-diorama-look.md): shortened for this index, for any tool
- [Full skill](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/SKILL.md), [structures](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/structures.md) (cards, crosses, folded boxes, domes), [mechanisms](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/mechanisms.md), [motion](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/motion.md), [color palettes](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/palettes.md), [paper interfaces](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/paper-ui.md), [sound](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/sound.md), [video sizes and safe areas](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/formats.md), [three.js notes](https://raw.githubusercontent.com/xikhar/papercraft/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/skills/papercraft/references/three-js.md)
- Code to import from `assets/lib/`: paper material and hinges (2D and 3D), motion springs, procedural paper sounds and music, weather and creatures
- 3D and 2D starter templates, and an offline gallery at `assets/gallery/index.html`

Notes for Godot, Unity, Unreal and Blender exist, but the author marks them as untested. No image generator or account is needed. Links are fixed to the version checked on 2026-12-28.
