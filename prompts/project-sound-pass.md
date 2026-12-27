---
title: Add sound effects to a whole game or app
group: visual-media
use_when: a game, app or prototype is silent and needs a full, consistent set of sound effects generated and wired into the code
source: mirli-soundbox
original_title: soundbox-sound-pass (Mirli agent skill)
author: Mirli contributors (MIT)
edited: Made to work with any sound generator instead of only Mirli's MCP tools; added the loop and license checks from Mirli's docs; shortened.
---

Do a full sound pass on this project: find every moment that should make a sound, decide what it should sound like, generate it, and wire it in. Work in that order. List before you generate, so the set fits together and I can remove items before time is spent on them.

## 1. List the sounds

Read the project: routes, components, game states, event handlers, animation triggers, timeline. Show me a table before generating anything:

| id | trigger (where in the code) | sound (prompt) | seconds | kind | variations |
| --- | --- | --- | --- | --- | --- |
| ui_confirm | primary `Button onClick` | soft UI confirmation blip, two rising tones, clean | 0.6 | one-shot | 1 |
| step_gravel | `Player.move` on gravel tiles | single footstep on gravel, close, dry | 0.8 | set | 4 |
| amb_forest | `Level1.mount` | forest ambience, wind in leaves, distant birds, steady | 15 | loop | 1 |

- **Kinds:** `one-shot` plays once. `set` picks one of several takes at random each time (footsteps, hits, coins). `loop` repeats (ambience, a running engine).
- Keep the palette small and consistent: one vocabulary of materials, one "space" per scene. Twelve good sounds beat forty that do not match.
- Leave out speech and music. Note them as out of scope.
- If the project already has an audio folder, follow its naming.

Wait for me to approve or edit the table, unless I already said to just do it.

## 2. Check before generating

- Which sound generator is available, and its longest clip length.
- The license of the model. If the project looks commercial and the model does not allow that, tell me before generating.
- Whether a sound that already exists, in the project or the generator's library, can be reused.

## 3. Generate

- Write each prompt as material + action + space, one event per prompt: "heavy oak door slamming shut in a stone corridor, short reverb tail", not "scary door sound".
- For a set, make several takes of the same prompt with different seeds.
- For a loop, use the generator's loop option if it has one, and ask for "steady, even, no events" so the seam is not obvious.
- You cannot hear the results. Check that each file exists, is not silent, does not clip, and has about the length you asked for.
- If one fails, fix the prompt and retry once. Then move on and list it as "needs a manual take".
- Report progress every few sounds.

## 4. Wire it in

- Copy the files into the project, for example `assets/sfx/<id>_<n>.wav`, in the format the project needs: OGG for the web and Godot (`ffmpeg -i in.wav -codec:a libvorbis out.ogg`), WAV for Unity and Unreal.
- Write a manifest the code can read:

```json
{
  "ui_confirm": { "files": ["sfx/ui_confirm.wav"], "kind": "one-shot", "gain": 0.8 },
  "step_gravel": { "files": ["sfx/step_gravel_1.wav", "sfx/step_gravel_2.wav"], "kind": "set", "gain": 0.9 },
  "amb_forest": { "files": ["sfx/amb_forest.wav"], "kind": "loop", "gain": 0.4 }
}
```

- Use one small `playSfx(id)` helper instead of file paths spread through the code. Sets pick at random. Loops start when the scene opens and stop when it closes. Respect any mute or volume setting that exists.
- Starting gains: interface 0.6 to 0.8, actions and footsteps 0.8 to 1.0, ambience 0.3 to 0.5.

## 5. Hand over

Give me the final table with file paths, the model and license used, what you skipped and why, and the prompt and seed of each sound so that any single one can be made again. Say clearly that you checked the files but did not hear them.
