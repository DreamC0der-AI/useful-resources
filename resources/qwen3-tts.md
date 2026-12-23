---
title: Qwen3-TTS — Alibaba Qwen's text-to-speech with preset voices, voice design and voice cloning
url: https://github.com/QwenLM/Qwen3-TTS
topic: voice-audio
tags: [tts, text-to-speech, voice-cloning, speech, audio, multilingual, webui, pytorch, python, hugging-face, open-source]
summary: Apache-2.0 family of text-to-speech models (0.6B and 1.7B) from Alibaba's Qwen team, covering 10 languages (Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish and Italian; no Cantonese). It offers nine preset voices, designs a voice from a text description, clones a voice from about 3 seconds of audio, and runs locally.
date_added: 2026-12-23
type: repo
author: Qwen (Alibaba)
---

Pick a model by task:

| Model | Use it for | Style instructions |
| --- | --- | --- |
| `Qwen3-TTS-12Hz-1.7B-CustomVoice` | Nine preset voices | Yes |
| `Qwen3-TTS-12Hz-0.6B-CustomVoice` | The same preset voices, smaller model | No |
| `Qwen3-TTS-12Hz-1.7B-VoiceDesign` | New voices from a text description | Yes |
| `Qwen3-TTS-12Hz-1.7B-Base`, `0.6B-Base` | Voice cloning and fine-tuning | No |

- **Languages**: Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish and Italian. Two preset voices speak Beijing and Sichuan dialect.
- **Style control**: plain-language instructions set tone, emotion and pace, such as "Very happy."
- **Latency**: the README claims end-to-end latency as low as 97 ms with streaming.

Links:
- Weights: https://huggingface.co/collections/Qwen/qwen3-tts (ModelScope, recommended in mainland China: https://modelscope.cn/collections/Qwen/Qwen3-TTS)
- Live demo: https://huggingface.co/spaces/Qwen/Qwen3-TTS
- Paper: https://arxiv.org/abs/2601.15621
- Fine-tuning guide: https://github.com/QwenLM/Qwen3-TTS/tree/main/finetuning

How to use:
- `pip install -U qwen-tts` in a fresh environment; the README suggests Python 3.12. Weights download on first use.
- Local web demo: `qwen-tts-demo Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice --ip 0.0.0.0 --port 8000`.
- Python: `Qwen3TTSModel` with `generate_custom_voice`, `generate_voice_design` or `generate_voice_clone`.
- Cloning works best with the reference clip plus its transcript. Without a transcript, set `x_vector_only_mode=True`, which may lower quality.
- For a consistent character voice, design a short clip with VoiceDesign, then reuse it as the cloning reference with Base.
- Set the language explicitly when you know it, and use a preset voice in its native language for best quality.
- Serving: vLLM-Omni provides an OpenAI-compatible speech endpoint with streaming (https://docs.vllm.ai/projects/vllm-omni/en/stable/serving/speech_api/). The Qwen README still says offline inference only.

License and cost: the code is Apache-2.0, and so is the 1.7B-Base model card on Hugging Face. Running it locally needs no API key. Alibaba's hosted DashScope API is a separate, optional service.

Caveats:
- The README's examples all use an NVIDIA GPU (CUDA), and it gives no CPU or Apple Silicon instructions.
- The package pins exact `transformers` and `accelerate` versions, so keep it in its own environment.
- Fine-tuning supports a single speaker only.
- The Base web demo needs HTTPS for microphone access when opened remotely.
- Only clone a voice with the speaker's permission.
