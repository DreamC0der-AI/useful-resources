---
title: Heretic — training-free LLM behavior modification (abliteration)
url: https://github.com/p-e-w/heretic
topic: ai-models
tags: [llm, abliteration, model-editing, refusal-removal, alignment, interpretability, hugging-face, pytorch, python, open-source]
summary: AGPL-3.0 command-line tool that modifies an open-weight language model's behavior without training, using directional ablation ("abliteration") tuned automatically by an optimizer. By default it removes refusals/censorship; configs also cut slop, sycophancy, humor or response length.
date_added: 2026-12-18
type: tool
author: Philipp Emanuel Weidmann (p-e-w)
---

How it works: a pluggable "modifier" changes the model's weights, and an Optuna (TPE) optimizer searches its parameters to minimize or maximize scores from "scorer" plugins. The default scores are refusal rate and KL divergence from the original model, so it removes refusals while keeping the model as close as possible to the original. Two modifiers ship: Arbitrary-Rank Ablation (ARA, the default, built for Heretic) and classic directional ablation (Arditi et al. 2024) with projected and norm-preserving variants.

How to use (Python 3.10+, PyTorch 2.6+, a GPU):
- `pip install -U heretic-llm`, then `heretic Qwen/Qwen3-4B-Instruct-2507` (any Hugging Face model id).
- About 30–40 min for a 4B model on an RTX 3090; `quantization = "bnb_4bit"` lowers VRAM needs.
- Other goals via bundled configs: `config.noslop.toml`, `config.nosyco.toml`, `config.nohumor.toml`, `config.emotions.toml`, `config.terse.toml`; or write your own scorer class.
- At the end you can save the model, upload it to Hugging Face, chat with it, or benchmark it.
- Reproducibility: uploads can include a ~9 KB `reproduce.json`; `heretic --reproduce path/to/reproduce.json` rebuilds the model. The public collection is the "Heretic Grimoire" Hugging Face Space.

Supports most dense models plus many multimodal, MoE and hybrid architectures. Thousands of community "heretic" models are on Hugging Face (org: heretic-org).

Caveats: the GitHub repository is now archived (see issue #601), so expect no further updates on GitHub; a Codeberg mirror exists. Removing a model's refusals also removes its safety guardrails, so outputs need your own judgment and use must respect the model's license and local law. AGPL-3.0 license.
