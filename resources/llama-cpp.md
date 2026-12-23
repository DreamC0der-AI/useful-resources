---
title: llama.cpp — fast local model engine for almost any hardware
url: https://github.com/ggml-org/llama.cpp
topic: ai-models
tags: [llm, local-first, inference, quantization, cpp, api, text-to-speech, hugging-face, open-source]
summary: MIT-licensed C/C++ engine that runs language and vision models on ordinary CPUs and most graphics cards, with a chat app and an OpenAI-compatible server. Choose it for control over memory, speed and output format.
date_added: 2026-12-24
type: tool
author: ggml-org
---

**When to use it:** older or unusual hardware, a small server, structured output, or an app that includes its own model. For the simplest setup, use [Ollama](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ollama.md).

Install: follow https://llama.app, or take a ready-made build from the [releases page](https://github.com/ggml-org/llama.cpp/releases).

```bash
llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF       # download from Hugging Face and chat
llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF     # OpenAI-compatible API and chat page
```

Good to know:
- It uses GGUF model files. Look for "GGUF" versions on Hugging Face; lower-bit files are smaller and slightly less accurate.
- [Grammars](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md) force the output into a format such as valid JSON.
- [Server options](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md), [speed troubleshooting](https://github.com/ggml-org/llama.cpp/blob/master/docs/development/token_generation_performance_tips.md) and [text to speech](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md).

Caveat: older guides use the commands `llama-cli` and `llama-server`. Each model has its own license.

Popularity: about 140,000 GitHub stars when checked on 2026-12-24.
