---
title: Anime Pilot — anime 3D character built entirely from code
url: https://github.com/andrewtdiz/anime-pilot
topic: game-3d-assets
tags: [characters, anime, toon-shading, shaders, 3d, 3d-modeling, animation, rigging, procedural-generation, typescript, agent-skills, claude-code, open-source]
summary: MIT-licensed anime girl made only from TypeScript, with no Blender and no downloaded model, including toon shading, shader-drawn eyes, swinging hair and coat, and six walking and running paces. Comes with a Claude Code skill that explains the method for any engine (three.js, Unity, Godot, Unreal, Blender scripts).
date_added: 2026-12-27
type: repo
author: Andrew DiZenzo
---

**When to use it:** you want an anime or toon character in a game and want an agent to build it in code from drawings, or you need one part of that look, such as outlines, eyes or cloth motion. For a ready-made character, use a VRM file with [three-vrm](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/three-vrm.md) instead.

**The method in one line:** measure a drawing, write the measurements as tables of numbers, compute every part from them, render without a window, lay the render over the drawing, and change the number that is wrong.

## The method, in this index

Works for any engine and any coding agent:

- [Build an anime 3D character in code](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/anime-character-in-code.md): the order of work, the rules and the final check list. Start here.
- [Match a 3D model to its reference drawings](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/character-reference-render-loop.md): turnaround sheet prompts, measuring, headless rendering, overlays.
- [Toon shading and outlines (GLSL)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/toon-shading-and-outline.md)
- [Anime face and eyes in a shader](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/anime-face-and-eyes.md)
- [Character body, hair, clothes, rig and walk](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/character-body-hair-clothes-motion.md)

As a Claude Code skill: clone the repo and copy `.claude/skills/anime-character-in-code/` into your project's `.claude/skills/`, or into `~/.claude/skills/` for all projects.

## Run the character

She runs in [Clay Engine](https://clayengine.com), a game engine for coding agents (made with Clay 0.5.8). Install its launcher (macOS, Windows, Linux), then run `clay run` in the repo folder. The first run bakes `assets/models/pilot.glb` (253,000 triangles, 15 MB). Left and right arrows change her pace.

## Code worth reading

TypeScript with three.js names, fixed to the version checked:

- [toon.ts](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/toon.ts): two-tone light and outline
- [face.ts](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/face.ts): eyes, blinking, profile
- [springs.ts](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/springs.ts): swinging hair and cloth
- [gait.ts](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/gait.ts) and [gaits.ts](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/gaits.ts): walk and run from a table of numbers
- [form.ts](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/form.ts): the shape tools
- [compare.py](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/.claude/skills/anime-character-in-code/scripts/compare.py): measures drawings and overlays renders from any engine (Python with Pillow)
- [Notes for Clay Engine](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/.claude/skills/anime-character-in-code/references/clay.md): which files to keep, measure again or write new

## Caveats

- The pictures in `prompt/` are not covered by the MIT license. Use your own drawings.
- Expect many rounds of feedback: the author says the first prompt was only the start.
- Clay Engine's site says it is free forever with no royalties, but names no license, and you need your own AI subscription to build with it. The method does not depend on it.
- Not run here: these notes come from reading the repo.
