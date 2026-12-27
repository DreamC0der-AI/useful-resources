---
title: ACE Music V1 Flash — whole songs with vocals on your own computer
url: https://github.com/ACE-Music/ACE-Music-V1-Flash
topic: voice-audio
tags: [music-generation, ai-music, audio, stem-separation, music-video, desktop-app, cli, api, agent-skills, claude-code, multilingual, local-first, open-weights]
summary: Free desktop app, command line and local API that turn a description and optional lyrics into a song of up to 10 minutes, sung in about 30 languages including English, Chinese and Japanese, or instrumental. Also makes covers, redoes one part of a song, splits stems, exports MIDI and draws music videos. Needs about 8 GB of GPU memory; free for commercial use under $500,000 yearly revenue, with conditions.
date_added: 2026-12-27
type: tool
author: ACE Music (TimeDomain)
---

**When to use it:** you want finished songs or background music without a paid service, or want a coding agent to make them. It is from the makers of [ACE-Step 1.5](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ace-step.md). Choose ACE-Step instead if you need a plain MIT license, want to train your own style, have a smaller GPU, or want covers made directly from a recording.

To write the description and lyrics, use [Write a song for an AI music model](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/ai-song-description-lyrics.md).

## Install

- **App:** installers for macOS (Apple silicon), Windows and Linux on the [releases page](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest). The first launch picks settings for your GPU and downloads the models, about 13 GB.
- **Terminal:**

```bash
# macOS (Apple silicon), Linux (x86-64)
curl -fsSL https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/install.sh | sh
# Windows (PowerShell)
irm https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/install.ps1 | iex
```

- **Skill for coding agents** (instructions only, install the program too): `npx skills add ACE-Music/ACE-Music-V1-Flash`

| Machine | What to expect |
| --- | --- |
| Apple silicon Mac, NVIDIA GPU | set up automatically |
| 8 GB GPU | works with `--staged`, one model in memory at a time |
| AMD GPU | automatic on Linux; on Windows you prepare the Python environment by hand |
| Other GPU (Vulkan) or CPU | `--backend cpp`, chosen by you |

Details: [install guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/1a47292463b82d1329c7da219e3c8da0ecd96541/docs/INSTALL.md).

## Main commands

```bash
acemusic run "warm indie folk, fingerpicked guitar, soft female vocal" --lyrics-file lyrics.txt --duration 180 -o song.flac
acemusic run "calm chiptune village theme, instrumental" --duration 60 -o village.ogg
acemusic examples                               # 200 built-in example prompts
acemusic run --example 176 -o rpg.flac          # make one of them
acemusic retake SONG --at 30                    # keep the first 30 s, redo the rest
acemusic replace SONG --from 28 --to 33         # redo only that part
acemusic separate SONG -o stems/                # needs an extra audio.cpp model
```

`--abc` writes an editable score first, `--score` follows one, `--seed` picks a variation. The web page and API run at `http://127.0.0.1:23765` with no key; tempo, key and time signature can be fixed there (`bpm`, `keyscale`, `timesignature`):

```bash
curl -s -X POST http://127.0.0.1:23765/api/sessions -d '{"caption": "Warm jazz piano, brushed drums", "duration": 30, "seed": 7}'
# then GET /api/sessions/<id> until status is "complete", and /api/sessions/<id>/flac for the audio
```

## Example prompts worth opening

All 200 are in [examples.json](https://raw.githubusercontent.com/ACE-Music/ACE-Music-V1-Flash/1a47292463b82d1329c7da219e3c8da0ecd96541/acemusic/data/examples.json) (description and lyrics for each). By number:

- **English songs:** 001 honky tonk, 006 electric blues, 009 jazz duet, 012 synthpop, 030 bluegrass, 049 old-school hip hop
- **Chinese:** 051 pop, 052 city-pop ballad, 056 orchestral, 058 synthwave
- **Japanese:** 065 symphonic metal, 068 disco, 073 synthwave and city pop
- **Instrumental, useful for games and video:** 161 solo piano, 176 fantasy RPG ambience, 183 marching band, 196 rocksteady, 200 space ambient

## License and limits

- The code is Apache 2.0. The model has its own [community license](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE). The makers claim no rights in the songs. Commercial use is free until you and your affiliates pass $500,000 in yearly revenue.
- A product that runs the model for others must show a link to ACE Music. A public service built mainly for making music needs a separate license, whatever its revenue. Songs may not be used to train other AI models.
- Do not imitate a real singer without consent.
- Covers from a recording with Flash need SheetSage2, a separate tool whose model is for non-commercial use only.
- Extra image, video, speech and stem models each have their own license. Making songs online with an API key is optional and billed; nothing here needs it.
- Quality and speed claims are the authors' own. They report first sound after 4.4 s on an RTX 5090 and 10.7 s on an M5 Max.
- Not run here: these notes come from reading the repo and the license.
