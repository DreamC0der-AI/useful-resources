---
title: C++ 3D Styles — 630 looks for 3D films made in code
url: https://github.com/petergpt/cpp-3d-styles
topic: video-animation
tags: [video, 3d, animation, rendering, cpp, style-guide, agent-skills, codex, open-source]
summary: Free (MIT) library of 630 visual styles for short 3D films rendered in C++: materials, painting, print, clay, water, optics, night streets and more. Each has a six-second film, a recipe for the look and working source code, plus a skill for coding agents.
date_added: 2026-12-28
type: repo
author: petergpt
---

**When to use it:** you want a distinctive 3D look (wet streets at night, marquetry, anime background, stop-motion clay) and full control over every frame, without an AI video model. The recipes also work as art direction for three.js or Blender.

## Start

Watch all 630 styles and copy a recipe in the [viewer](https://cpp-3d-styles.petergostev.chatgpt.site/). In a clone of the repository (Python 3.9+):

```sh
python3 styles.py find "rain soaked neon reflections"   # up to three matches
python3 styles.py show 503                              # one recipe
python3 styles.py code 503                              # what to keep and what to change in the source
python3 styles.py extract 503 ./study-503               # an editable copy
cd study-503 && bash run.sh --preview 76                # render one frame; "bash run.sh" for the clip
```

Rendering needs Bash, a C++20 compiler (`clang++`) and FFmpeg.

Prompt for an agent: "Open https://github.com/petergpt/cpp-3d-styles, read AGENTS.md and follow the Code to Video (C++) skill. Make a 12-second film: <your story>. Suggest up to three styles and recommend one. Once I choose, adapt its C++, test the hardest movement first, then give me the MP4 and the code."

## The 630 looks, one by one

Each list links to the recipe of each look:

- [Camera, film and light](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-camera.md)
- [Graphics, screens and patterns](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-graphics.md)
- [Painting and drawing](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-painting.md)
- [Print, paper and textile](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-print.md)
- [Sculpture, clay and puppets](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-sculpture.md)
- [Materials and surfaces](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-materials.md)
- [Nature, water and weather](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-nature.md)
- [Science and microscopy](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-science.md)
- [Architecture and surreal scenes](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-places.md)
- Glass, lenses and reflections: [small scenes](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-optics-small.md), [rooms and landscapes](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/blocks-cpp-optics-large.md)

## Guides and longer films

- [Filmmaking workflow](https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/skills/code-to-video-cpp/references/filmmaking.md), [motion](https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/skills/code-to-video-cpp/references/motion.md), [acting](https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/skills/code-to-video-cpp/references/performance.md), [photography](https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/skills/code-to-video-cpp/references/photography.md), [sound](https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/skills/code-to-video-cpp/references/sound.md)
- [16 longer films with code](https://raw.githubusercontent.com/petergpt/cpp-3d-styles/21d98c164488e72c8a36d21b4824247d39ea9118/films/README.md)

## Caveats

- The complete package with all clips is 1.1 GB; the skill alone is 33 MB.
- The skill asks for a final review by one specific OpenAI model with a video plugin. Other agents can do the rest, and should say that this review was skipped.
- MIT covers the code, recipes and original films, not the OpenAI and Apple footage that some films are compared with.
- Links to files are fixed to the version checked on 2026-12-28.
