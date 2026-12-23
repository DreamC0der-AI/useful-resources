---
title: Horizon — self-hosted AI news radar that writes daily briefings in English and Chinese
url: https://github.com/Thysrael/Horizon
topic: writing-news
tags: [news, rss, news-aggregator, automation, llm, ai-tools, agent-skills, mcp, self-hosted, chinese, python, open-source]
summary: MIT-licensed Python tool that collects items from RSS, Hacker News, Reddit, Telegram, X, GitHub and other sources, uses an LLM to score, filter and deduplicate them, and writes a daily briefing in English and Chinese. You run it yourself with your own AI provider key or a local Ollama model.
date_added: 2026-12-23
type: repo
author: Thysrael
---

What it does:
- **Sources**: RSS/Atom, Hacker News, Reddit, public Telegram channels, X, GitHub user events and releases, Google News, GDELT, and OpenBB financial news. Hacker News, Reddit and X can include comments or replies.
- **Profiles**: reusable editorial rules that set what to keep and what to write for each kind of content. Built-in examples are `tech-news`, `tech-blog` and `ai-creator`. Assign one to a source or let the AI choose; adapting one usually needs no Python.
- **Enrichment**: adds web-researched background and community discussion to selected stories.
- **Balance**: caps the briefing's length and each category's share, so one busy topic doesn't crowd out the rest.
- **Delivery**: Markdown files, GitHub Pages, email, WeChat, or webhooks (Feishu/Lark, DingTalk, Slack, Discord, custom).

How to use:
- Needs Python 3.11.5+. `git clone https://github.com/Thysrael/Horizon.git && cd Horizon && uv sync`; Docker Compose also works.
- `uv run horizon-wizard` asks about your interests and generates `data/config.json`. Then `uv run horizon --hours 24` writes the briefing to `data/summaries/`.
- To run it daily, enable the included GitHub Actions template (`.github/workflows/daily-summary.yml.disabled`).
- For AI assistants: `npx skills add Thysrael/Horizon --skill horizon -g` (Node.js 22.20+) installs a skill that configures and runs it. An MCP server exposes the pipeline stages.

Links:
- Live demo: https://thysrael.github.io/Horizon/
- Configuration guide: https://thysrael.github.io/Horizon/configuration

License and cost: MIT, with no paid tier. It needs an AI model: a local one through Ollama costs nothing, while hosted providers (Claude, GPT, Gemini, DeepSeek and others) bill your own key.

Caveats:
- The default X source goes through Apify, which needs an account; the docs say its free tier includes $5 of credit a month, roughly 20,000 tweets.
- Some optional article extractors, such as Firecrawl, need their own API keys.
- The README's "Supported By" section is sponsor advertising for paid API resellers; none of them is required.
