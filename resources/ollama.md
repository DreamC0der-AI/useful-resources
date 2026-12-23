---
title: Ollama — run open language models on your own computer
url: https://github.com/ollama/ollama
topic: ai-models
tags: [llm, local-first, inference, api, cli, desktop-app, claude-code, codex, open-source]
summary: MIT-licensed app that downloads and runs open models such as Gemma, Qwen and DeepSeek with one command on macOS, Windows or Linux. It offers a local API and can connect coding agents like Claude Code and Codex to a local model.
date_added: 2026-12-24
type: tool
author: Ollama
---

**When to use it:** the easiest way to a private, free, offline model, or a local API for an app. For more control over settings and hardware, use [llama.cpp](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/llama-cpp.md).

Install from https://ollama.com/download, then:

```bash
ollama run gemma4            # download and chat
ollama launch claude         # start Claude Code with an Ollama model
```

API at `http://localhost:11434`:

```bash
curl http://localhost:11434/api/chat -d '{"model": "gemma4", "messages": [{"role": "user", "content": "Hello"}], "stream": false}'
```

Libraries: `pip install ollama` and `npm i ollama`. Models: https://ollama.com/library.

Tips:
- Choose a model file that fits in graphics memory (or in memory on a Mac), or it gets very slow.
- Raise the context length for coding agents and long documents.

Caveats:
- Ollama also offers cloud models, which are not local and have paid plans. Pick a model that downloads to your computer.
- Each model has its own license.

Popularity: about 191,000 GitHub stars when checked on 2026-12-24.
