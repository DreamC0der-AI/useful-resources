---
title: Mirli (Soundbox) — sound effects, music and voices on your own computer
url: https://github.com/mirli-ai/soundbox
topic: voice-audio
tags: [sound-effects, music-generation, ai-music, tts, text-to-speech, voice-cloning, audio, audiobooks, game-dev, mcp, agent-skills, claude-code, local-first, open-source]
summary: Free, MIT-licensed desktop app that generates sound effects, ambience loops, music, songs with lyrics, speech and cloned voices locally, with a multi-track studio, audiobook maker and stem separation. Coding agents such as Claude Code, Codex and Cursor can drive it through its MCP server, for example to add every sound a game needs.
date_added: 2026-12-27
type: tool
author: Mirli contributors
---

**When to use it:** you need sound effects for a game, app or video, or want one local app for effects, music and voices instead of setting up each model. It replaces paid services such as ElevenLabs and Suno: no account, no credits, works offline after the models are downloaded. The app was called Soundbox before; the repo and its skills keep that name.

## The method, in this index

These work with any sound generator, not only Mirli:

- [Add sound effects to a whole game or app](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/project-sound-pass.md): list every sound event, generate the set, wire it into the code.
- [Write prompts for sound effects, music and speech](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/audio-generation-prompts.md): the formula, durations, lyrics, and how to fix a bad take.

## Install

- **Windows, macOS, Linux (x64):** installers on the [releases page](https://github.com/mirli-ai/soundbox/releases/latest). The Windows one is not signed, so the first launch asks you to confirm.
- **From source** (Node 22.12 or later):

```bash
git clone https://github.com/mirli-ai/soundbox
cd soundbox
npm install
npm run build
npx mirli model install audiocpp
npx mirli            # app and API at http://127.0.0.1:17494
```

- **With an agent:** ask it to follow the [agent install guide](https://github.com/mirli-ai/soundbox/blob/7d250b85321f09ef830570de3c3804a95fa4d1af/docs/INSTALL-AGENT.md), which makes it show each model's size and license before downloading.

## Use it from an agent

Start Mirli first, then:

```bash
claude mcp add --transport http mirli http://127.0.0.1:17494/mcp
npx mirli skills install      # Claude Code; add --target cursor or --target codex
```

Main MCP tools: `mirli.list_models`, `mirli.list_sounds`, `mirli.generate` (effects and music), `mirli.list_voices`, `mirli.speak` (one read), and `mirli.create_story` / `add_lines` / `speak_story` / `export_story` for scenes with several voices.

Its three skills, at the version checked:

- [soundbox-sfx](https://raw.githubusercontent.com/mirli-ai/soundbox/7d250b85321f09ef830570de3c3804a95fa4d1af/server/skills/soundbox-sfx/SKILL.md): one sound effect or a few
- [soundbox-sound-pass](https://raw.githubusercontent.com/mirli-ai/soundbox/7d250b85321f09ef830570de3c3804a95fa4d1af/server/skills/soundbox-sound-pass/SKILL.md): all the sounds of a project
- [soundbox-voice-story](https://raw.githubusercontent.com/mirli-ai/soundbox/7d250b85321f09ef830570de3c3804a95fa4d1af/server/skills/soundbox-voice-story/SKILL.md): narration and dialogue with several voices

Scripts can use the HTTP API (`POST /api/generate` with `model`, `prompt`, `duration_s`) or the OpenAI-compatible `/v1/audio/speech` and `/v1/audio/transcriptions`.

## Which model

Mirli is MIT, but each model has its own license, and that decides whether you can sell what you make. The app shows it before the download.

| Need | Model | GPU memory | Commercial use |
| --- | --- | --- | --- |
| Sound effects, ambience | Stable Audio 3.0 SFX | 2.4 GB | free under $1M yearly revenue |
| Sound effects | MiDashengLM-Gen | 3.4 GB | yes |
| Instrumental music, loops | Stable Audio 3.0 Small Music | 2.4 GB | free under $1M yearly revenue |
| Songs with lyrics | ACE-Step 1.5 Turbo | 3.9 GB | yes |
| Speech | Chatterbox Turbo | 1.8 GB | yes |
| Small, fast speech | Kokoro 82M (not tested by Mirli) | 0.6 GB | yes |
| Splitting a song into tracks | HTDemucs 6-stem | 1 GB | no |

The catalog has 67 models. Only a few are tested by the project; the rest are marked "Unverified" in the app.

## Caveats

- An NVIDIA GPU is fastest. Apple silicon uses Metal, but the docs say the main models are not yet confirmed on a Mac. AMD and Intel cards run on the CPU by default, where a clip takes minutes instead of seconds.
- The server has no password by default. Keep its port on your own computer, or set `MIRLI_API_TOKEN`.
- The desktop app does not upload prompts or sounds. It does check for updates daily, which you can turn off. The web version at mirli.app sends anonymous usage counts.
- Hosted models (ElevenLabs, fal) are optional and need your own paid key. Nothing here depends on them.
- Clone a voice only with that person's permission.
- Not run here: these notes come from reading the repo at version 0.11.0.

For music written in code instead of generated, use [Tone.js](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/tone-js.md).
