---
title: Humanizer-zh — Chinese text-polishing skill that removes AI-style writing patterns
url: https://github.com/op7418/Humanizer-zh
topic: writing-news
tags: [ai-agents, claude-code, agent-skills, writing, editing, chinese, ai-writing, open-source]
summary: Open-source (MIT) agent skill for Claude Code and similar agents that edits Chinese articles, comments and docs to strip filler, repetition and templated "AI-flavoured" phrasing while keeping facts, certainty level and the author's voice.
date_added: 2026-12-14
type: tool
author: 歸藏 (op7418)
---

A Chinese adaptation of [blader/humanizer](https://github.com/blader/humanizer). It is editing guidance an agent reads and follows, not a detector: it does not prove authorship or promise to pass AI detectors.

Key features:
- 31 checkpoints in six groups (A–F): padding instead of statements, formulaic rhythm, inflation and borrowed authority, formulaic formatting, chat/draft leftovers, plus Chinese-specific checks (long attributives, "进行+动词", stacked 被 sentences, four-character parallelism, stock endings).
- Strict preservation rules: never invents features, data, sources or first-person experience; keeps negation, conditions, attribution, scope and completion status ("可能" stays "可能").
- Judges triads, dashes and connectives by function rather than deleting them mechanically; keeps the formality of academic/business text.
- File mode preserves code, commands, paths, links, YAML, headings and anchors. Can take an author sample to match voice, or run review-only ("给出建议，不修改文件").
- Ships with 18 short test cases, a Markdown file sample and a structure-check script.

Use without installing: read the guide itself at https://raw.githubusercontent.com/op7418/Humanizer-zh/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md and follow it.

Install: `npx skills add https://github.com/op7418/Humanizer-zh.git`, or clone into `~/.claude/skills/humanizer-zh`. Invoke with `/humanizer-zh`.
