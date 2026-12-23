---
title: OpenMontage — open-source agentic video production system
url: https://github.com/OpenMontageInc/OpenMontage
topic: video-animation
tags: [ai-agents, claude-code, agent-skills, video, video-editing, animation, remotion, tts, open-source]
summary: Open-source (AGPLv3) system that turns an AI coding assistant (Claude Code, Codex, Cursor, Copilot, Windsurf) into a full video studio — research, script, assets, edit and render through structured pipelines, with a zero-API-key free path.
date_added: 2026-12-15
type: tool
author: OpenMontageInc (calesthio)
---

Agent-first design: there is no code orchestrator, your coding agent reads YAML pipeline manifests and 700+ markdown "director" skills, calls Python tools, self-reviews and asks you to approve each creative step. Every pipeline runs research → proposal → script → scene_plan → assets → edit → compose.

Key features:
- 11 pipelines: animated explainer, animation, avatar spokesperson, cinematic, clip factory, documentary montage, hybrid, localization & dub, podcast repurpose, screen demo, talking head.
- Free with zero paid API keys: Piper TTS narration, real footage from Archive.org / NASA / Wikimedia Commons, optional free-key stock (Pexels, Pixabay, Unsplash), Remotion + FFmpeg post-production. Local GPU models (WAN, Hunyuan, CogVideo, LTX-Video, Stable Diffusion) are also free. Paid cloud providers are optional, with cost estimates and spend caps before anything runs.
- Reference-driven: paste a YouTube video, Short, Reel, TikTok or local clip and it analyses pacing, scenes and style, then proposes 2–3 concepts with a cost estimate.
- Backlot: a local live storyboard board showing stages, assets, provider choices and spend, with approval gates and run replay.
- Scored provider selection across 7 dimensions with an auditable decision log; post-render self-review (ffprobe, frame sampling, audio levels, subtitles).

Install: `git clone https://github.com/OpenMontageInc/OpenMontage.git && cd OpenMontage && make setup` (needs Python 3.10+, FFmpeg, Node.js), then open it in your coding agent and describe the video. Agents should start with `AGENT_GUIDE.md`.

Note: this entry covers the free open-source repo. The separate OpenMontage Studio desktop app was not checked for pricing.
