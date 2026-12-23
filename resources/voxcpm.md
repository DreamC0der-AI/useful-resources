---
title: VoxCPM — OpenBMB's tokenizer-free text-to-speech with voice design and voice cloning
url: https://github.com/OpenBMB/VoxCPM
topic: voice-audio
tags: [tts, text-to-speech, voice-cloning, speech, audio, multilingual, pytorch, python, hugging-face, open-source]
summary: Apache-2.0 tokenizer-free text-to-speech system from OpenBMB that generates continuous speech representations end to end with a diffusion-autoregressive architecture, skipping discrete audio tokens. The current release, VoxCPM2, speaks 30 languages plus Chinese dialects such as Cantonese (粤语) and Sichuanese, designs a new voice from a text description, clones a voice from a short clip, and runs locally.
date_added: 2026-12-21
type: repo
author: OpenBMB
---

Current release: **VoxCPM2**, a 2B-parameter model on a MiniCPM-4 backbone, trained on more than 2 million hours of speech. Earlier models were VoxCPM1.5 and VoxCPM-0.5B.

Links:
- Site: https://voxcpm.com
- Docs: https://voxcpm.readthedocs.io/en/latest/
- Weights: https://huggingface.co/openbmb/VoxCPM2
- Live demo: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Tech report: https://arxiv.org/abs/2606.06928

What VoxCPM2 does:
- **30 languages**, plus nine Chinese dialects, including Cantonese (粤语), Sichuanese, Wu and Minnan. No language tag is needed.
- **Voice Design**: creates a new voice from a text description, with no reference audio.
- **Controllable voice cloning**: clones a voice from a short clip, with style control over emotion and pace.
- **"Ultimate cloning"**: continues from a reference clip plus its transcript.
- **Audio**: 48 kHz output from 16 kHz reference audio, with streaming.
- **Speed**: RTF is about 0.3 on an RTX 4090, and about 0.13 with Nano-vLLM or vLLM-Omni. vLLM-Omni also gives an OpenAI-compatible API.

How to use:
- Install with `pip install voxcpm`. It needs Python 3.10 to 3.12, PyTorch 2.5+ and CUDA 12+.
- A GPU is recommended. The web demo also supports CPU and Apple MPS.
- Ways to run it: a Python API, the `voxcpm` CLI (design, clone and batch), and a local Gradio web demo (`python app.py`).
- Fine-tuning: SFT and LoRA.

License and cost: the code and the weights are Apache-2.0, and the README says it is free for commercial use. The Hugging Face weights (`openbmb/VoxCPM2`, `VoxCPM1.5` and `VoxCPM-0.5B`) are not gated. It is free and runs locally, with no API key or account. The website's "Business" page only offers custom solutions; there is no paid tier of the software.

Responsible use: the README strictly forbids using the voice cloning for impersonation, fraud or disinformation, and recommends labelling AI-generated audio.
