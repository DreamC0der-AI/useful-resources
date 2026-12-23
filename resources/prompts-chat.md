---
title: prompts.chat — open-source prompt library (formerly Awesome ChatGPT Prompts)
url: https://github.com/f/prompts.chat
topic: prompting
tags: [llm, chatgpt, claude, prompting, prompt-engineering, agent-skills, ai-agents, claude-code, mcp, dataset, self-hosted, open-source]
summary: Free community library of prompts for ChatGPT, Claude, Gemini and other AI models, with over 3,200 public-domain prompts downloadable as one CSV. It also has a website, a CLI, a Claude Code plugin, an MCP server and a free book on prompting.
date_added: 2026-12-23
type: repo
author: Fatih Kadir Akın (f)
---

**Start with the picks:** the best of this collection are already unpacked in this index, one file each: 57 task prompts (code review, audits, launch checklist, data analysis, lease review...) and 135 sets of coding rules by technology. See https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/PROMPTS.md. Search the full collection only if nothing there fits.

Where to get all the prompts:
- Browse and copy: https://prompts.chat/prompts (text, structured, image and video prompts, plus agent skills)
- All in one file: https://raw.githubusercontent.com/f/prompts.chat/main/prompts.csv (3,259 rows, about 12 MB, when checked on 2026-12-23; columns `act`, `prompt`, `for_devs`, `type`, `contributor`)
- Hugging Face dataset: https://huggingface.co/datasets/fka/prompts.chat

Use it from your tools:
- CLI: `npx prompts.chat`
- Claude Code: `/plugin marketplace add f/prompts.chat`, then `/plugin install prompts.chat@prompts.chat`. Search with `/prompts.chat:prompts <query>` or `/prompts.chat:skills <query>`.
- Any MCP client: remote server at `https://prompts.chat/api/mcp`, or locally `npx -y prompts.chat mcp`. Tools include `search_prompts`, `get_prompt` (fills `${name}` placeholders) and `search_skills`.

Also included:
- **The Interactive Book of Prompting**: from basics to few-shot, chain-of-thought and agents, in 17 languages. Source: https://github.com/f/prompts.chat/tree/main/src/content/book
- **Prompting for Kids**: a puzzle game for ages 8 to 14, https://prompts.chat/kids
- **Bots and bot teams**: a directory of always-on agents with install steps, https://prompts.chat/bots
- **Self-hosting**: run a private library with `npx prompts.chat new my-prompt-library`; needs Node.js 24 and PostgreSQL. AI search and the prompt enhancer also need an OpenAI API key.

License and cost: prompts are CC0 (public domain), code and book are MIT. Searching and copying is free. Saving your own prompts needs an account and API key. The book's Gumroad page is pay-what-you-want from $0.

Caveats:
- Prompts are user-submitted and vary in quality. Many older ones are simple "act as a ..." role prompts, so treat them as starting points.
- Read community skills and bots before installing them; they are instructions an agent will follow.
