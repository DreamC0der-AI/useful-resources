---
title: Voicebox — voice cloning, narration and dictation in one local app
url: https://github.com/jamiepine/voicebox
topic: voice-audio
tags: [text-to-speech, voice-cloning, tts, speech-recognition, dictation, audiobook, local-first, mcp, api, multilingual, macos, windows, linux, open-source]
summary: Free, open-source desktop app that turns text into speech, clones a voice from a few seconds of audio, designs a voice from a description and types what you dictate. Runs on your computer; 23 languages including English, Chinese, Japanese, Spanish and Arabic; has an API and MCP server for agents.
date_added: 2026-12-28
type: tool
author: Jamie Pine
---

**When to use it:** voiceovers, audiobooks and dialogue without code or a subscription. It wraps nine voice models in one app, so you can compare them; a free alternative to ElevenLabs.

## Start

Download it from the [releases page](https://github.com/jamiepine/voicebox/releases/latest) for macOS, Windows or Linux, or clone the repository and run `docker compose up`. Models download when you first use them.

**Which voice model:**

| Need | Model |
| --- | --- |
| Clone a voice in 10 languages, with directions such as "whisper" | Qwen3-TTS |
| Voice from a written description | Qwen VoiceDesign |
| Ready voices, small and fast on a CPU | Kokoro |
| Most languages (23) | Chatterbox Multilingual |
| English with `[laugh]` or `[sigh]` | Chatterbox Turbo |
| Very long passages | TADA |

Also: a timeline for conversations and stories, long text split and joined automatically, effects, export as MP3 or chaptered audiobook, speech to text with Whisper.

**With an agent**, while the app runs:

```bash
claude mcp add --transport http voicebox http://127.0.0.1:17493/mcp --header "X-Voicebox-Client-Id: claude-code"
```

Apps written for OpenAI text-to-speech work with the base URL `http://127.0.0.1:17493/v1`.

## Caveats

- Clone only your own voice or one you have permission to use, and say when speech is AI-made.
- The voice models have their own licenses. OmniVoice is for non-commercial use only; check the "Model licences" part of the README before selling work made with another one.
- The code is MIT; the packaged app is GPL-3.0 because of parts inside it.
- Version 0.7 is the last one for Intel Macs. Checked on 2026-12-28.
