---
title: Harness² (harness2) — Google Research's framework for automatically improving an agent's harness
url: https://github.com/google-research/harness2
topic: coding-agents
tags: [ai-agents, llm, agent-harness, prompt-optimization, benchmarks, codex, python, open-source]
summary: Apache-2.0 plug-and-play framework from Google Research that automatically improves an agent's harness (system prompt, guardrails, memory, tool guidance, subagents, skills, scripts and plugins) while the model weights stay fixed. It refines the harness by comparing runs of the same task, so it needs no ground-truth feedback.
date_added: 2026-12-21
type: repo
author: Google Research
---

Full name: "Harness²: Recursive Agent Harnessing for an Open World". The "harness" is the system around a model, not the model itself.

Links:
- Website: https://harness2.github.io
- Paper: https://arxiv.org/abs/2610.14224

How it works (two levels of recursion):
- **Task level: Propose–Probe–Compose.** It proposes harness edits, probes them by running the same task, and composes a refined harness from the behavioural differences between the runs. No ground-truth feedback is needed.
- **Harnessing level:** it keeps a persistent "improvement harness" of adopted harnesses and lessons backed by evidence, which guides refinement on later tasks.
- **Two modes:** parallel (`--k K` probes K general and K domain-specific candidates, then composes) and sequential (K successive refinement steps).
- **Executors:** OpenCode (the default) or Codex.

Benchmarks included: JobBench (professional work), LAB (legal work) and WorkBuddy-Bench (office, web and code). Reported gains for one step on GLM-5 and Gemini 3.5 Flash: up to +11.5 points on WorkBuddy-Bench, +4.5 points on JobBench, and +11.8 percentage points on LAB's partial pass rate.

Requirements: Linux, Python 3.12 and uv. Model-backed runs also need Node.js 20+ and the gcloud CLI. LAB needs Pandoc and Poppler; WorkBuddy-Bench needs Docker.

Cost: the framework is free, and `harness2-demo` runs locally with no model credentials. Model-backed benchmark runs call paid model APIs. The default config uses Google Cloud Vertex AI (Gemini executors and judges; Claude or Gemini on Vertex as the improver), so you need your own GCP project with billing, and the API costs are yours. Codex can point at another Responses-API endpoint with its own key.

License: Apache-2.0. Third-party code and benchmarks keep their own licences: Job-Bench is Apache-2.0, harvey-labs (LAB) is MIT and OpenCode is MIT. WorkBuddy-Bench is under a custom Tencent licence that includes a territorial limitation on use in the EU. Datasets have separate licences.

Caveats: executor network access is unrestricted, and Codex runs with its sandbox disabled. It is not an officially supported Google product.
