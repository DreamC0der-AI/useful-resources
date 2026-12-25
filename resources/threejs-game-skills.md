---
title: Three.js Game Skills — ten agent skills for 3D browser games
url: https://github.com/majidmanzarpour/threejs-game-skills
topic: game-dev
tags: [agent-skills, claude-code, codex, game-dev, threejs, 3d, vfx, webgl, game-ui, open-source]
summary: Ten free, MIT-licensed skills for Claude Code, Codex and Antigravity that build and polish 3D browser games in Three.js: gameplay, graphics, explosions and spell effects, HUD and menus, debugging and release checks.
date_added: 2026-12-26
type: repo
author: Majid Manzarpour
---

**Install** for Claude Code: `npx skills add majidmanzarpour/threejs-game-skills --skill '*' -a claude-code -g -y` (use `-a codex` or `-a antigravity` for the others). Then ask: "Use threejs-game-director to build ...". It loads the other skills when needed.

**The skills** (links are fixed to the version checked on 2026-12-26):

| Skill | Use it for |
| --- | --- |
| [threejs-game-director](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-game-director/SKILL.md) | a whole game or a big upgrade: start here |
| [threejs-gameplay-systems](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-gameplay-systems/SKILL.md) | core loop, controls, camera, physics, scoring, game feel; has a Vite + TypeScript starter |
| [threejs-aaa-graphics-builder](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-aaa-graphics-builder/SKILL.md) | a scene that looks basic: models, materials, light |
| [threejs-aaa-vfx-builder](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-aaa-vfx-builder/SKILL.md) | explosions, spells, weapons, shields, trails; has a TypeScript effects kit |
| [threejs-game-ui-designer](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-game-ui-designer/SKILL.md) | HUD, menus, touch controls |
| [threejs-debug-profiler](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-debug-profiler/SKILL.md) | black screen, errors, low frame rate |
| [threejs-qa-release](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-qa-release/SKILL.md) | playtests, screenshots, mobile checks, production build |
| [threejs-3d-generator](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-3d-generator/SKILL.md) | 3D models through the Tripo API |
| [threejs-image-generator](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-image-generator/SKILL.md) | concept art, textures and icons through the Gemini API |
| [threejs-audio-generator](https://github.com/majidmanzarpour/threejs-game-skills/blob/def2d5b2525bde4cfc1a4f4be33049f7a09c60c9/skills/threejs-audio-generator/SKILL.md) | sound, music and voices through the ElevenLabs API |

Caveats:
- The last three need your own API keys, and those services can cost money. The other seven work without them: the agent then makes shapes and textures in code.
- For free ready-made models, use [KayKit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/kaykit.md) or [Poly Haven](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/poly-haven.md).
