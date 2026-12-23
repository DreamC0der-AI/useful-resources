---
title: GPT-SoVITS — few-shot voice cloning and text-to-speech WebUI
url: https://github.com/bilibili/GPT-SoVITS
topic: voice-audio
tags: [tts, text-to-speech, voice-cloning, speech, audio, webui, pytorch, python, open-source]
summary: MIT-licensed text-to-speech and voice-cloning toolkit with a WebUI. Zero-shot TTS from a 5-second voice sample, or fine-tune on about 1 minute of audio for a closer match; speaks Chinese, English, Japanese, Korean and Cantonese, including across languages.
date_added: 2026-12-21
type: tool
author: RVC-Boss
---

What it does:
- Zero-shot TTS: give a ~5 s reference clip and text, get speech in that voice.
- Few-shot fine-tuning: train on ~1 minute of a speaker's audio for better similarity.
- Cross-lingual inference: the output language can differ from the training data (zh, en, ja, ko, yue).
- Built-in dataset tools: vocal/accompaniment separation (UVR5), automatic slicing, ASR (Chinese, plus Faster Whisper for en/ja) and text labeling, so beginners can build a training set end to end.

Model versions: v1 → v2 → v3/v4 (v4 outputs native 48 kHz) → v2Pro/v2ProPlus (beats v4 at v2's cost and speed) → v5 (better similarity without fine-tuning, new vocoder, `cuda_graph`/`flash_attention` acceleration). For average-quality training audio the README recommends the v1/v2/v2Pro family; v3/v4 lean more toward the reference clip.

How to use:
- Try it free: Hugging Face online demo (https://lj1995-gpt-sovits-proplus.hf.space/) or the Colab training notebook in the repo.
- Windows: download the integrated package from Hugging Face and run `go-webui.bat`.
- Linux/macOS: `conda create -n GPTSoVits python=3.10`, then `bash install.sh --device <CU126|CU128|ROCM|MPS|CPU> --source <HF|HF-Mirror|ModelScope> [--download-uvr5]`. Docker images (full and Lite) are also provided.
- Pretrained weights come from Hugging Face (lj1995/GPT-SoVITS); tested on Python 3.9–3.12 with PyTorch 2.x on CUDA, Apple silicon or CPU.
- Speed (v2 ProPlus): RTF 0.014 on an RTX 4090, 0.028 on a 4060 Ti, 0.526 on an M4 CPU.

Docs: English guide (rentry.co/GPT-SoVITS-guide), Chinese guide on Yuque, changelog in docs/. The project is also known as RVC-Boss/GPT-SoVITS; the README and links still use that path.

Caveats: training wants an NVIDIA GPU (Mac GPU training gives noticeably worse quality, so macOS trains on CPU). Cloning someone's voice needs their consent; respect local law and the licenses of any audio you train on. MIT license.
