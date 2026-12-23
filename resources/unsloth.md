---
title: Unsloth — fine-tune open models on one graphics card
url: https://github.com/unslothai/unsloth
topic: ai-models
tags: [fine-tuning, llm, reinforcement-learning, lora, text-to-speech, desktop-app, notebooks, python, pytorch, open-source]
summary: Free, open-source tool for training open language, image, speech and embedding models with less graphics memory, by desktop app, web interface or Python. Includes free notebooks, dataset building from PDFs and CSVs, and export to GGUF.
date_added: 2026-12-24
type: tool
author: Unsloth AI
---

**When to use it:** teaching a model a style, format or narrow task when prompting and examples are not enough. Try prompting and search over your documents first; training is more work.

Ways in:
- **Free notebooks** that run on Google Colab: linked under "Free Notebooks" in the README. The easiest first try, with no graphics card of your own.
- **Desktop app** for Windows, macOS and Linux: https://unsloth.ai/download
- **Python:** `uv pip install unsloth --torch-backend=auto`

Typical path: start from a small instruct model, prepare a few hundred good examples, train a LoRA adapter, compare with the original on examples you kept aside, then [export to GGUF](https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-gguf) and run it in Ollama or llama.cpp.

It also runs models locally, and `unsloth start claude` connects a coding agent to one.

License: the Python core is Apache 2.0; the desktop app and Studio are AGPL-3.0. Each model has its own license.

Caveat: "2x faster with 70% less memory" is the project's own claim.

Popularity: about 85,000 GitHub stars when checked on 2026-12-24.
