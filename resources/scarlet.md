---
title: Scarlet — AI video editor for your own footage
url: https://github.com/Forward-Future/scarlet
topic: video-animation
tags: [video, video-editing, captions, transcription, talking-head, podcast, macos, windows, linux, claude-code, codex, ollama, open-source]
summary: Free, open-source (MIT) desktop video editor for macOS, Windows and Linux where you describe the edit: cut retakes and long pauses, sync cameras and microphones, add captions, B-roll and zooms. Compare each change with the original, then export MP4 or a timeline for Premiere, DaVinci Resolve or Final Cut.
date_added: 2026-12-28
type: tool
author: Matthew Berman and contributors
---

**When to use it:** you recorded something (talking head, podcast, tutorial, screen recording) and want a clean cut. For turning a long video into Shorts use [NeonClipping](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/neonclipping.md).

## Start

1. Download the app from the [releases page](https://github.com/Forward-Future/scarlet/releases/latest) (macOS, Windows, Ubuntu).
2. Choose "Try a sample project" to see four cuts without signing in, or "Edit my own footage".
3. Connect a model: sign in with your Claude Code, Codex or Gemini plan, or use Ollama or LM Studio for local models.
4. Describe the edit, or type `/` for a skill. `/dialogue-pass` cuts retakes.
5. Review each change with Before and After, then Keep, Revise or Reject. Export.

## Main features

- Speech to text on your computer (Whisper), search by phrase, cut by words
- Detects fillers and pauses; syncs cameras, microphones and screen recordings; cleans speech and lowers music under talking
- Picture-in-picture, B-roll, animated graphics, captions, transitions, camera log color and LUTs
- Separate vertical or square versions of one video
- Your original files are not changed

## What is free and what is not

The app is free. The AI model is yours to bring: a plan you already pay for, an API, or a free local model that supports tools. ElevenLabs narration and cloud transcription are optional and cost money.

## Caveats

- The author reports a 52-minute recording cut to under 24 minutes; review the cuts yourself.
- Check the license of web images and clips it finds.
- There are many copies on GitHub. Use the Forward-Future repository. Checked on 2026-12-28.
