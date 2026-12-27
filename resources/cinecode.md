---
title: Cinecode — short films, ads and YouTube documentaries made in code
url: https://github.com/sarpstar/cinecode
topic: video-animation
tags: [video, film, animation, storytelling, advertising, music-video, threejs, tts, agent-skills, claude-code, cursor, turkish, open-source]
summary: Free (MIT) agent kit that turns one sentence into a finished film with script, code-made pictures and designed sound: short films, ads, explainers, music videos and YouTube videos over ten minutes. Works in English and Turkish, and can also cut your own footage.
date_added: 2026-12-28
type: skill
author: Sarp Yıldız
---

**When to use it:** you want the whole film directed, with story, look, camera and sound, and to approve it step by step. For ready templates use [Explainer Video](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/explainer-video.md); for a named art style use [Lemo-Opuscar](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/lemo-opuscar.md).

## Start

Needs Claude Code, Cursor or another agent that can run tools, plus Node.js 22+, Python 3.9+, ffmpeg, Chrome and a GPU that Chrome can use.

```bash
git clone https://github.com/sarpstar/cinecode.git ~/.claude/skills/cinecode
```

Open a new chat in an empty folder and say: "Let's make a film with cinecode: <what it is about>." You can add length, where it will be shown, sound and look; it asks about the rest.

- **Quick mode:** up to about 3 minutes in one session. A plan, two scenes as stills, a draft, up to two rounds of changes, then the final.
- **Film mode:** longer or researched films, approved in six steps: interview, roadmap, script, style frame, rough timed version, final.

Other uses: ads in 9:16, 1:1 and 16:9; a music video cut to the beat of your song; a film in the manner of a video you like; cutting pauses and repeats from your own footage.

## Guides worth reading for any film

[Camera moves and transitions with timings](https://raw.githubusercontent.com/sarpstar/cinecode/610a8504f8348475ba788082deb576d3ea28348b/references/camera-moves.md), [cinematic films](https://raw.githubusercontent.com/sarpstar/cinecode/610a8504f8348475ba788082deb576d3ea28348b/references/purpose-cinematic.md), [ads and product films](https://raw.githubusercontent.com/sarpstar/cinecode/610a8504f8348475ba788082deb576d3ea28348b/references/purpose-ad.md), [editing your own footage](https://raw.githubusercontent.com/sarpstar/cinecode/610a8504f8348475ba788082deb576d3ea28348b/references/footage-edit.md). English readme: [README.en.md](https://raw.githubusercontent.com/sarpstar/cinecode/610a8504f8348475ba788082deb576d3ea28348b/README.en.md).

## Caveats

- No paid service is needed. Narration uses your own Gemini key (it has a free quota), optional paid ElevenLabs, or free Turkish voices. English narration without a key falls back to the system voice.
- Films may include openly licensed photos and music that need credit; each film comes with a credits file to paste into the description.
- Links are fixed to the version checked on 2026-12-28.
