---
title: Build a game from existing open-source parts
group: coding
use_when: you want to make a game and would rather start from a working template and proven add-ons than have an AI write everything from zero
source: kenney-starter-kits
author: written for this index
---

Help me make a game by reusing working open-source parts. Write new code only for what makes my game different.

**My game:** [type of game, and what the player does]
**Runs on:** [web page, Windows, macOS, phone, VR headset]
**I can program:** [not at all, a little, well]
**I plan to:** [play it myself, give it away, sell it]

If one of these lines is empty and the answer would change the engine or the license, ask me once. Otherwise choose, and tell me what you assumed.

## 1. Choose the base

Name one engine and one starting project, with the reason in a sentence each. Good starting points:

| Game | Start from | Add |
| --- | --- | --- |
| First-person shooter | Kenney Starter Kit FPS (Godot) | LimboAI for enemies |
| Racing | Kenney Starter Kit Racing (Godot) | Godot Road Generator for tracks and traffic |
| City builder | Kenney Starter Kit City Builder (Godot) | |
| 3D platformer or adventure | Kenney Starter Kit 3D Platformer (Godot) | Phantom Camera |
| Open world | Godot with Terrain3D | ProtonScatter, Phantom Camera |
| Role-playing game with dialogue | Godot's role playing game demo | Dialogic |
| Visual novel | Ren'Py | |
| 2D game in a web page | Phaser | |
| 3D game in a web page | Three.js | Rapier for physics, Yuka for enemies |
| VR in a web page | A-Frame | |
| Online play | any of the above | Colyseus for live rooms, Nakama for accounts and leaderboards |

## 2. Check before installing

Read the current README of every part, not your memory of it. Then show me one table: part, version, engine version it needs, license, what I must do because of the license.

- Find one engine version that all parts support. If there is none, drop or replace a part.
- MIT, Apache 2.0 and CC0 parts are fine to sell. If a part is GPL, my whole game would have to be released with its source: use it to learn from, not to copy from, unless I agree.
- Check the license of models, sounds and fonts separately from the code.

Take as few parts as the first playable version needs.

## 3. Get the base running first

Start the unchanged template and prove that it runs: no errors in the log, and a screenshot of the game. Commit that state before you change anything.

## 4. Build the smallest playable version

It has one level, one goal, a way to win and a way to lose. Then work in small steps:

1. Add one part or one feature.
2. Run the game, use the controls, look at a screenshot and read the log.
3. Fix what broke, then commit.

Look for these common faults each time: characters going through walls or floors, falling out of the level, enemies stuck, the camera inside a wall, controls that stop working after a restart, and speed that changes with the frame rate.

Add automatic tests for rules that do not need the screen, such as score, damage, and saving and loading.

## 5. Hand it over

Give me:
- how to start it, in one or two steps, and the controls
- what works, and what you could not test
- the credits and license texts I have to include
- the three changes that would improve the game most

Work on better graphics and more content only after I have played this version.
