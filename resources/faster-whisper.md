---
title: faster-whisper — quicker speech to text with less memory
url: https://github.com/SYSTRAN/faster-whisper
topic: voice-audio
tags: [speech-recognition, transcription, subtitles, multilingual, audio, inference, python, open-source]
summary: MIT-licensed Python library that runs the Whisper speech recognition models up to 4 times faster with less memory, on a CPU or NVIDIA graphics card. Good for long recordings, many files, or transcription inside an app.
date_added: 2026-12-24
type: tool
author: SYSTRAN
---

**When to use it:** the same job as [Whisper](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/whisper.md), when speed or memory matters. It is a library, so you write a few lines of Python.

`pip install faster-whisper` (Python 3.9+; ffmpeg is not needed)

```python
from faster_whisper import WhisperModel

model = WhisperModel("turbo", device="cpu", compute_type="int8")
# NVIDIA: device="cuda", compute_type="float16"
segments, info = model.transcribe("talk.mp3", beam_size=5)
for s in segments:
    print(f"[{s.start:.2f} -> {s.end:.2f}] {s.text}")
```

- `segments` is a generator: the work happens only while you loop over it.
- `vad_filter=True` skips silence. `word_timestamps=True` gives the time of each word.
- `BatchedInferencePipeline(model=model).transcribe(..., batch_size=16)` is much faster. In the project's test, 13 minutes of audio took 17 seconds on an RTX 3070 Ti, against 2 min 23 s for the original.

Caveats:
- NVIDIA use needs the CUDA 12 and cuDNN 9 libraries; the README explains how to install them.
- It does not use a Mac's graphics chip, only the CPU.

Popularity: about 28,000 GitHub stars when checked on 2026-12-24.
