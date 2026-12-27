---
title: Write prompts for sound effects, music and speech
group: visual-media
use_when: writing a prompt for an AI sound effect, music, song or text-to-speech model, or fixing a take that came out wrong
source: mirli-soundbox
original_title: Prompting text-to-audio models; Write prompts that work (Mirli skill reference and docs)
author: Mirli contributors (MIT)
edited: Combined several pages into one, removed the steps for Mirli's own screens, and shortened.
---

Turn the user's idea into a prompt for an audio model. These models learned from descriptions of recordings, so describe what a microphone would pick up, not a label or a feeling.

## Sound effects

Formula: `<material or source> <action>, <space or distance>[, <texture>]`

| Instead of | Write |
| --- | --- |
| scary door sound | heavy oak door slamming shut in a stone corridor, short reverb tail |
| epic explosion | distant explosion rolling across an open valley, low rumble tail |
| scary ambience | low metallic groan of a ship hull under pressure, distant, reverberant |
| UI sound | soft UI confirmation blip, two rising sine tones, clean, no reverb |
| a laser like in a famous film | short high-pitched electronic zap with a descending pitch sweep |

- **One event per prompt.** "Footsteps, door, wind and rain" is four clips. A convincing door is often three: handle click, hinge creak, slam. Make them apart and layer them.
- **Say how close it is:** "close mic, dry", "in the next room", "far away".
- **Match the length to the event:** click, hit or whoosh 0.5 to 2 s; footstep, cloth or latch 1 to 3 s; machine 4 to 8 s; ambience 8 to 20 s. A long clip of a short event is mostly silence.
- **Loops:** ask for "steady, even".
- **Negative prompt**, if the model has one: "music, melody, tones" when it turns musical, "reverb, echo" for a dry sample, "speech, voice" when murmurs appear.

## Music

Order: one genre, instruments and how they are played, tempo and key, one or two production words, mood last.

- "muted funk guitar" beats "guitar". "Staccato low strings, brass stabs, taiko on the downbeat" beats "epic battle music".
- Example: "90 BPM boom bap, dusty Rhodes chords, upright bass, vinyl crackle".
- Pick one genre. A long list pulls the model in several directions.
- Describe the singer in the style ("raspy male lead vocal"), never in the lyrics: everything in the lyrics gets sung.
- Lyrics use section tags such as `[verse]` and `[chorus]`, which are not sung. Two to four lines per section fit a short track; three minutes takes about forty lines. Repeat the chorus word for word.

## Speech

- Every character is read aloud. "(whispering)" is spoken as a word: use the model's delivery settings instead, and only names its documentation lists, because an unknown setting may be ignored without an error.
- Punctuation is timing: a short pause at a comma, a longer one at a full stop.
- Spell out what should be said: "twenty sixteen", "doctor".
- Keep each read to a sentence or two, so one wrong word does not cost the whole passage.
- In a dialogue, give each character a different voice.

## When a take is wrong

- **Fix the words first, not the seed.** Rewrite the material, action or space. Make variations only once the prompt is right.
- **Nearly right:** keep its seed and change one word at a time.
- **Silent or almost:** the prompt was too abstract. Describe the physical sound.
- **Too much room:** add "dry, close mic".
- **Too busy:** describe a single event.
- **Cut off:** ask for a longer clip.

Give the user the prompt, the length, the negative prompt if one is useful, and the number of variations to make.
