---
title: Tone.js — music and sound effects made with code
url: https://github.com/Tonejs/Tone.js
topic: voice-audio
tags: [audio, music, web-audio, synthesizer, sound-effects, javascript, typescript, game-dev, open-source]
summary: Free, MIT-licensed JavaScript library that makes music and sounds in the browser with synths, samples, effects and exact timing, so a coding agent can write a game's music and sound effects without audio files.
date_added: 2026-12-26
type: tool
author: Yotam Mann
---

Install: `npm install tone`, then `import * as Tone from "tone"`. [API](https://tonejs.github.io/docs/) · [Examples](https://tonejs.github.io/examples/)

**First sound:**

```js
button.addEventListener("click", async () => {
  await Tone.start();                       // browsers block sound until a click or key press
  const synth = new Tone.Synth().toDestination();
  synth.triggerAttackRelease("C4", "8n");   // note, length
});
```

- Lengths can be musical: `"4n"` is a quarter note, `"8t"` an eighth-note triplet, `"1m"` one measure.
- For background music, put a `Tone.Loop` on `Tone.getTransport()` and start the transport. Pass the `time` the callback gets to every note, or the rhythm drifts.
- Make effects and synths once and reuse them, instead of new ones for each sound.

Caveats:
- No sound is almost always a missing `Tone.start()` after a user action.
- It plays what the code says: it does not compose. For finished songs from a description, use [ACE-Step](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ace-step.md).
