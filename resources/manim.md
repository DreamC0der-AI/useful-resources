---
title: Manim — math and science animations in Python
url: https://github.com/3b1b/manim
topic: video-animation
tags: [animation, video, python, math, education, explainer, latex, open-source]
summary: Free (MIT) Python engine for precise math, science and algorithm animations, created by 3Blue1Brown: equations, graphs, geometry, 3D scenes and moving camera. A separate Community Edition is easier to start with and better documented.
date_added: 2026-12-28
type: tool
author: Grant Sanderson (3Blue1Brown)
---

**When to use it:** formulas, proofs, graphs, geometry or algorithms that must be exact and transform smoothly from one step to the next.

## Which version

There are two, and their code and install steps do not mix:

| | Manim Community | ManimGL |
| --- | --- | --- |
| For | most people: stable, tested, best docs | following 3Blue1Brown's own videos, live preview |
| Install | see its [guide](https://docs.manim.community/en/stable/installation.html) | `pip install manimgl` |
| Import | `from manim import *` | `from manimlib import *` |
| Repository | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | [3b1b/manim](https://github.com/3b1b/manim) |

Tell your agent which version you use; mixing them is a common cause of errors.

## First scene (Community)

```python
from manim import *

class SquareToCircle(Scene):
    def construct(self):
        circle = Circle().set_fill(PINK, opacity=0.5)
        square = Square()
        self.play(Create(square))
        self.play(Transform(square, circle))
        self.play(FadeOut(square))
```

Save it as `example.py` and run `manim -p -ql example.py SquareToCircle`: `-p` opens the video, `-ql` renders fast in low quality. Try it without installing at https://try.manim.community/. More in the [example gallery](https://docs.manim.community/en/stable/examples.html).

## Good to know

- ManimGL needs Python 3.10+, FFmpeg and OpenGL. LaTeX is needed only for typeset formulas.
- Code of the 3Blue1Brown videos: https://github.com/3b1b/videos (check its license before reusing).
- For a ready-made look in this manner see "3D Neural & Math Matrix" in [explainer templates](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/index/styles-film-tech.md).
