---
title: Shisei (姿勢) — CC0 pose, outfit and scene references for AI images
url: https://github.com/wquguru/shisei
topic: images-diagrams
tags: [image-generation, pose-reference, reference-images, characters, character-design, controlnet, comfyui, cc0, drawing, open-source]
summary: Public-domain (CC0) reference pictures for AI image tools and drawing practice, free for commercial use. Has 280 mannequin poses from up to five camera angles as line art, most also as clay, depth and normal maps for ControlNet, plus outfits, animals, furniture, props, lighting and scenes.
date_added: 2026-12-27
type: repo
author: wquguru
---

**When to use it:** you need a pose, outfit, light or background reference for an AI image or a drawing, and want no license worries. For more poses, faces and hairstyles, for personal use only, see [AI Pose & Character Gallery](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ai-pose-gallery-zh.md).

**How to use a picture:** upload it as the pose or composition reference in ChatGPT, Nano Banana, Midjourney or ComfyUI, and describe the face, clothes and background in the prompt. Give several angles of one pose to keep the figure consistent. Wording that works: [Combine face, outfit and pose references into one image](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/combine-character-references.md).

## Find one picture

1. Search a list, fixed to the version checked. Names are in English, Chinese, Japanese and Korean:
   - Poses: [catalog.csv](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/catalog.csv). `o` under an angle means the picture exists, `x` that it does not. Keep to rows with rating `general`.
   - [Outfits](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/costumes.json), [animals](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/animals.json), [furniture](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/furniture.json), [props](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/props.json), [lighting](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/lights.json), [scenes](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/data/scenes.json): each item's `views` gives its file names.
2. Build the link. For poses it is `images/<kind>/w900/<series>_<id>_<angle>.webp`, where kind is `line`, `clay`, `depth` or `normal`, and angle is `front`, `diag`, `side`, `above` or `below`. Example: [std_P001_front.webp](https://raw.githubusercontent.com/wquguru/shisei/4ad9e43c96dafbeec74b453a58b83e3708aa617d/images/line/w900/std_P001_front.webp).
3. For the others, the folders are `images/costume/grey/`, `images/animal/plain/`, `images/furniture/grey/`, `images/prop/grey/`, `images/light/plain/` and `images/scene/plain/`, each with `w300/`, `w600/` and `w900/`.

Or browse https://shisei.indaloop.app/en/, or download zips from the [releases](https://github.com/wquguru/shisei/releases). The [line art zip](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-all-v0.4.1.zip) is 36.5 MB and holds every series, including the suggestive ones; the `std` zip has only the general full-body poses.

## Caveats

- The `sexy` and `duo` pose series, some upper-body poses and 36 outfits are rated `suggestive`. The website blurs these poses until you tap them.
- The pictures are AI-generated or drawn for the project, so historical outfits are a creative reference, not exact costume history.
- CC0 covers the images and the project's own data; the code is Apache 2.0. The list of pose names follows ギア's gallery and is credited, not licensed.
