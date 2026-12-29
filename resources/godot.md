---
title: Godot — free 2D and 3D game engine
url: https://github.com/godotengine/godot
topic: game-engines
tags: [game-engine, game-dev, 2d-games, 3d, godot, cross-platform, open-source]
summary: Free, MIT-licensed engine and editor for 2D and 3D games, with export to Windows, macOS, Linux, Android, iOS and the web. No royalties. The notes link official example projects by topic, such as platformer, RPG, vehicles, ragdolls and multiplayer.
date_added: 2026-12-29
type: tool
author: Godot Engine contributors
---

**Get it:** https://godotengine.org/download. Docs: https://docs.godotengine.org. Version 4.8 came out on 2026-12-10.

**Pick the version by the add-ons you need**, because each one supports certain versions. As read on 2026-12-29:

| Add-on | Godot version |
| --- | --- |
| [Godot AI](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/godot-ai.md) (lets an agent drive the editor) | 4.7 or later |
| [LimboAI](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/limboai.md) (enemy behavior) | 1.9.x needs 4.8; 1.8.x is for 4.6 and 4.7 |
| [Dialogic](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/dialogic.md) (dialogue) | 4.5 or later |
| [Road Generator](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/godot-road-generator.md) | 4.4 or later |
| [Terrain3D](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/terrain3d.md) | listed in each release's notes |
| [Phantom Camera](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/phantom-camera.md), [ProtonScatter](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/protonscatter.md) | 4.x |
| [Kenney Starter Kits](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/kenney-starter-kits.md) (playable templates) | made with 4.6 |

**Official example projects** (MIT, links fixed to the version checked). Copy from these before writing a feature from zero:

| Need | Examples |
| --- | --- |
| Whole small games | [dodge the creeps](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/dodge_the_creeps), [squash the creeps](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/squash_the_creeps), [platformer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/platformer), [platformer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/platformer), [role playing game](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/role_playing_game), [bullet shower](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/bullet_shower) |
| Movement and collision | [kinematic character](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/kinematic_character), [kinematic character](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/kinematic_character), [rigidbody character](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/rigidbody_character) |
| Vehicles, ragdolls, soft bodies | [truck town](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/truck_town), [ragdoll physics](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/ragdoll_physics), [soft body physics](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/soft_body_physics) |
| Finding a path, states | [navigation astar](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/navigation_astar), [navigation](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/navigation), [finite state machine](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/finite_state_machine) |
| Multiplayer | [multiplayer bomber](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/multiplayer_bomber), [multiplayer pong](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/multiplayer_pong), [webrtc signaling](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/webrtc_signaling), [websocket multiplayer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/websocket_multiplayer) |
| Saving, loading, settings | [serialization](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/serialization), [runtime save load](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/runtime_save_load), [load threaded](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/load_threaded), [graphics settings](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/graphics_settings), [input mapping](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/input_mapping) |
| Split screen, screenshots | [split screen input](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/split_screen_input), [dynamic split screen](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/dynamic_split_screen), [screen capture](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/screen_capture) |
| VR | [openxr origin centric movement](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_origin_centric_movement), [openxr hand tracking demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_hand_tracking_demo), [webxr](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/webxr) |

All of them: https://github.com/godotengine/godot-demo-projects. Its main branch follows Godot's development version, so for a stable Godot use the branch with the same number.

Caveat: games run slower in a browser than as a native app.
