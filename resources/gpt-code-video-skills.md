---
title: GPT-code-video-skills — agent skill for code-made videos and reverse-engineering video prompts
url: https://github.com/zhenbai123/GPT-code-video-skills
topic: video-animation
tags: [ai-agents, claude-code, agent-skills, video, animation, remotion, prompt-engineering, chinese, open-source]
summary: Open-source (MIT) agent skill (`video-code-studio`) that helps a coding agent make videos purely in code, break down a reference video into shots and reverse-engineer its prompts, and pick from a catalog of 662 open-source video skills.
date_added: 2026-12-14
type: tool
author: zhenbai123
---

Chinese-language skill pack that works with Claude Code, Codex, Gemini CLI, Cursor and other agents that read `SKILL.md`. No paid video API needed.

Key features:
- Video reverse-engineering (built on JuneYaooo/rea-video, Apache-2.0): `scripts/reverse_video_probe.py` uses only `python3` + `ffmpeg` to split a clip into shots, make a storyboard and per-shot keyframes, check audio, and output a `VIDEO.md` skeleton. From that it drafts image/video generation prompts (Chinese and English), a frame-accurate spec for remaking it in Canvas / Remotion / HyperFrames, or a template for swapping the subject.
- Catalog of 662 open-source video skills in 10 categories (frameworks, promo, explainers, editing, shorts, avatars, stories, motion graphics, scripts, music), with bilingual descriptions, stars, license and a SAFE/CAUTION rating (640 SAFE, 22 CAUTION). Search it with `scripts/query_skills.py`. Catalog snapshot from zhuyansen/awesome-claude-video-skills (2026-12-11).
- A 6-step code-only directing workflow: pick a renderer (Canvas, Remotion, Manim, Three.js), storyboard, check keyframes, generate music/SFX with NumPy, then mux and verify with ffmpeg/ffprobe.
- 16 end-to-end benchmark comparisons of popular video skills.

Install: `git clone https://github.com/zhenbai123/GPT-code-video-skills.git ~/.claude/skills/video-code-studio` (or `~/.codex/skills/…`, `~/.agents/skills/…`).
