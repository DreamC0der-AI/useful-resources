---
title: Ren'Py — engine for visual novels and interactive stories
url: https://github.com/renpy/renpy
topic: game-engines
tags: [game-engine, game-dev, visual-novel, storytelling, dialogue, python, cross-platform, open-source]
summary: Free, open-source engine for visual novels, dating sims and other story games with choices. The script reads almost like a screenplay, with Python for anything more complex. Games run on desktop and phones.
date_added: 2026-12-29
type: tool
author: Tom Rothamel (PyTom) and contributors
---

Get it at https://www.renpy.org. [Documentation](https://www.renpy.org/doc/html/). Create a project in the launcher, then edit `game/script.rpy`.

**What a script looks like:**

```
define e = Character("Eileen")

label start:
    scene bg room
    show eileen happy
    e "Shall we go?"
    menu:
        "Yes":
            jump park
        "Not today":
            jump home
```

Images named `bg room` and `eileen happy` go into `game/images/`. `label` marks a place in the story, `jump` goes there, `menu` gives the player a choice. A label you jump to must exist.

**Ren'Py or something else?** Use Ren'Py when the story is the whole game. Use [Dialogic](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/dialogic.md) when dialogue is one part of a Godot game. For planning the plot, see [Reedsy story structure](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/reedsy-story-structure.md).

License: mostly MIT, with parts under the LGPL, so a released game must follow the LGPL for those parts. The files Ren'Py creates for a new project are CC0. Details: https://www.renpy.org/doc/html/license.html
