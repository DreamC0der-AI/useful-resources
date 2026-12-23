---
title: Orca — open-source agent development environment for running coding agents in parallel
url: https://github.com/stablyai/orca
topic: coding-agents
tags: [ai-agents, multi-agent, coding-agents, claude-code, codex, git-worktrees, ide, desktop-app, mobile-app, automation, open-source]
summary: MIT-licensed desktop "agent IDE" (macOS, Windows, Linux) that runs Claude Code, Codex, Cursor CLI, Copilot and almost any other terminal agent side by side, each in its own git worktree, with chat or raw terminal, diff review, an embedded browser, remote machines, a phone companion app and Orca Bots you can call from Slack, Linear or GitHub.
date_added: 2026-12-19
type: tool
author: Stably AI
---

What it is: an "Agent Development Environment" from Stably AI (Y Combinator). Website: orca.dev. You bring your own agents, machines and tools; Orca organizes the work around them.

Main features:
- Parallel worktrees: every task gets an isolated git worktree with its own agents, terminals and branch, so agents don't step on each other.
- Any CLI agent: Claude Code, Codex, Grok, Cursor, GitHub Copilot, Antigravity, OpenCode, Amp, Qwen Code, Kimi and dozens more. Run each as a chat UI or raw CLI and switch between the two.
- Orchestration: one coordinator agent splits a big task, starts worker agents in their own workspaces and reports back. The Orca CLI lets agents create worktrees, drive the browser or desktop apps and schedule automations.
- Review: annotate diff lines and send feedback to the agent, draft commits and PRs, send failing checks or review comments back to fix. GitHub and Linear issues show up in the app.
- Orca Bots: ask a bot in Slack, Linear or GitHub to fix something and get back a tested PR; schedules and triggers (cron, PR opened, check failed, webhook); bot memory is plain Markdown (`SOUL.md`, `MEMORY.md`).
- Run anywhere: local, any SSH host, a self-hosted Remote Orca Server (`orca serve`) that keeps agents running while your laptop sleeps, or a per-worktree cloud VM / Docker sandbox from an `orca.yaml` recipe.
- Also: embedded browser with Design Mode (click an element, paste its HTML/CSS into the agent), iOS/Android mobile companion, iOS Simulator/Android emulator panes, dictation, usage-limit tracking, plugins and themes.

How to get it: download from orca.dev or the GitHub releases page (.dmg, .exe, Linux builds), `brew install --cask stablyai/orca/orca` (use the full name; bare `orca` is an unrelated cask), or `yay -S stably-orca-bin` on Arch. Mobile app on the App Store and Google Play.

Cost: the app is free and MIT-licensed. Agents run on your own Claude/Codex/etc. subscriptions or keys. Orca does not sell hosting; cloud VMs use your own provider account (Vercel Sandbox, Fly, Modal and so on) and its billing. The Enterprise page is a contact-us offer for rollout and security help, not a paid feature tier. Anonymous usage telemetry is on by default and can be turned off (see orca.dev/docs/telemetry).

Related: OpenMausBot (also in this index) has a similar "bring your own Claude Code/Codex" idea but is shaped as a chat app of bot contacts with computer use, while Orca is a developer IDE centred on git worktrees, diffs and PRs.
