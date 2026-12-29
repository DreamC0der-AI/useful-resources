---
title: Dialogic — dialogue and story choices for Godot
url: https://github.com/dialogic-godot/dialogic
topic: game-engines
tags: [godot, dialogue, visual-novel, storytelling, game-dev, open-source]
summary: Free, MIT-licensed Godot plugin for conversations, characters with portraits, branching stories and player choices, for visual novels and RPGs.
date_added: 2026-12-29
type: tool
author: Jowan Spooner, Emilio Coppola
---

**Install:** follow [Getting Started](https://docs.dialogic.pro/getting-started.html). Dialogic 2 needs Godot 4.5 or later. It updates itself from inside Godot. [Docs](https://docs.dialogic.pro/) · [Class reference](https://docs.dialogic.pro/class_index.html)

**How it works:** you make *characters* (name, portraits) and *timelines* (the conversation, with choices and conditions). The game starts a timeline when the player talks to someone, for example `Dialogic.start("my_timeline")`.

- Use only public methods. Anything starting with `_` is private and can change.
- For a game that is only story, [Ren'Py](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/renpy.md) is simpler.

Caveats:
- Version 2 is still marked alpha, so code can change between releases. Write down the version you use, and make a copy of the project before updating.
- The project asks people not to use AI to write to them, and to label AI-made contributions.
