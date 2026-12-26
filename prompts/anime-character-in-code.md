---
title: Build an anime 3D character in code
group: game-art
use_when: making a stylised, anime or toon 3D character (hero, NPC, villager) in three.js, Unity, Godot, Unreal, Blender scripts or any other engine, from drawings instead of a downloaded model; start here, then open the other prompts in this group
source: anime-pilot
original_title: anime-character-in-code (Claude Code skill)
author: Andrew DiZenzo (anime-pilot, MIT)
edited: Replaced links to files beside it with full links; the advice is unchanged.
---

# Anime character in code

The method in one line: **measure a drawing, write the measurements down as tables of numbers, compute every part from them, render without a window, lay the render over the drawing, and change the number that is wrong.**

It works because every step can be checked. Judging by impression ("looks close") failed again and again; laying one picture over the other did not.

## What to read

| Page | For |
|---|---|
| [character-reference-render-loop](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/character-reference-render-loop.md) | Getting reference pictures, measuring them, rendering headless in each engine, the adjust loop. **Read first** |
| [toon-shading-and-outline](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/toon-shading-and-outline.md) | Two-tone light, shade colours, outline, rim, hair bands, baked contact shade, with shader code |
| [anime-face-and-eyes](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/anime-face-and-eyes.md) | Proportions, eyes drawn in the shader, glisten, blinking, why the face must change shape in profile |
| [character-body-hair-clothes-motion](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/character-body-hair-clothes-motion.md) | Body, hands, hair, clothes, bone weights, walk, swinging hair and cloth |
| [clay.md](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/.claude/skills/anime-character-in-code/references/clay.md) | Only for Clay Engine: beginning from the finished character in this repository, commands, traps |

[compare.py](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/.claude/skills/anime-character-in-code/scripts/compare.py) measures drawings and overlays renders. It takes pictures from any engine and needs Python with Pillow.

The repository this method comes from, https://github.com/andrewtdiz/anime-pilot, is a finished character that uses every technique here. Paths are from its root. It is TypeScript with three.js names, so it reads well from any engine:

| Technique | File |
|---|---|
| Two-tone light, outline | [`src/player/toon.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/toon.ts) |
| Eyes, blinking, profile | [`src/player/face.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/face.ts) |
| Body as a solid, meshing it | [`models/figure.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/figure.ts), [`models/form.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/form.ts) |
| Head, hair, coat | [`models/head.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/head.ts), [`hair.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/hair.ts), [`coat.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/coat.ts) |
| Hair bands, prints | [`src/player/paint/`](https://github.com/andrewtdiz/anime-pilot/tree/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/paint/) |
| Contact shade | [`models/shade.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/shade.ts) |
| Walk, springs, knees | [`models/gait.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/models/gait.ts), [`src/player/springs.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/springs.ts), [`knees.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/src/player/knees.ts) |
| Studio for photographs | [`tests/studio.ts`](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/tests/studio.ts) |

## The order

Each step is measured from the one before it. A change late in the list is cheap; one at the top is not.

1. **References.** Flat front, side and back of the full body, and a turnaround of the head. Do not start from one pretty perspective picture.
2. **The render loop.** One command that builds, photographs fixed views and compares them, in under a minute. Make it before the model.
3. **Skeleton**, with the joints where the drawing has them.
4. **Bare body** as one solid. Clothes are cut from it or laid on it, so everything fits.
5. **Shader**: flat colour, one tone of shade, outline. Early, because shapes can only be judged in the final look.
6. **Head and face.** Get this accepted before the clothes. It decides whether people like the character.
7. **Hair**, then **clothes**, then small hard things.
8. **Contact shade**, seams and prints.
9. **Walk and idle**, then **springs** for hair and cloth.
10. **The real scene**, with its light and camera.

Always keep a whole figure on screen. Start with a rough version of every part and replace them one by one. A bald head or missing hands is all anyone will see.

## What makes it look anime

- **Drawn, not lit.** Flat colour with one crisp step to shade. No gradients, no realistic skin.
- **Shade has a colour.** Lavender on white cloth, deep blue on black, rosy on skin. Grey shade looks dirty.
- **The face is a drawing on a nearly flat surface.** It stays lit and clean; light never carves it.
- **Eyes carry the character.** Large, layered, darker at the top, with lights that slide as the view moves.
- **Lines of one width** at any distance, dark but tinted by what they surround.
- **Big calm shapes, few details in the right places.** Seams and folds are drawn, not modelled.
- **Nothing hovers and nothing pokes through.** Hair rests on skull and chest, cloth on the body.
- **Never quite still.** Breathing, blinking, hair and cloth that arrive late.

## Working rules

- **Every number has a name and a source** ("half width of the waist, front drawing"). Then "a bit narrower" is one edit.
- **Change one thing per round**, and look at before and after on one sheet.
- **Not sure about a value? Render five of them** side by side and pick.
- **Compare lines and numbers, then ask someone who did not build it.** After an hour your eye accepts anything.
- **Keep the last accepted version** of each part until the new one is better.
- **Match the world.** A realistic figure in a painted world, or the other way round, looks out of place whatever its quality.
- **Make it your own.** A new character gets its own numbers, colours, clothes, name and emblem. Leave logos and lettering in the reference out.
- With sub-agents: fix skeleton, bare body and colours yourself first. Then give one part to each (face, hair, upper body, coat or dress, legs, motion), with the drawings, the scale, the render command and the check list below.

## Before you say it is done

People find each of these within seconds:

| View | Look for |
|---|---|
| Head, every 5-15° all round | squashed or swimming features, black strips, no nose in profile, steps under the chin |
| Sides and back, in the walk and in extreme poses | cloth cutting through, hair or cloth hovering, hollow knees |
| Close on hands, eyes and hems | bad fingers, soft or stepped edges |
| Feet at every key pose, against the real floor | sinking in, floating, snapping on landing, sliding, boots folding |
| Slow orbit in the game's own light and camera | flicker, face lost in haze or shadow, black clothes lost in a dark room |

---

From [anime-pilot](https://github.com/andrewtdiz/anime-pilot), Copyright (c) 2026 Andrew DiZenzo, [MIT license](https://raw.githubusercontent.com/andrewtdiz/anime-pilot/acd77b1dc71295ae664a1c0c40779b85bf34cda2/LICENSE).
