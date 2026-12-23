---
title: GNM (Generative aNthropometric Model) — Google's open 3D parametric human head model and fitting tools
url: https://github.com/google/GNM
topic: game-3d-assets
tags: [3d, computer-vision, 3dmm, face, digital-human, avatars, python, pytorch, hugging-face, open-source]
summary: Apache-2.0 ecosystem of 3D parametric human models (3DMMs) and perception tools from Google. It ships GNM Head, a statistical 3D head and face model with separate identity, expression and pose controls, and GNM Prediction, which fits GNM Head meshes from a single RGB image or monocular video.
date_added: 2026-12-21
type: repo
author: Google
---

What it ships today (two packages; the README says more models are planned):
- **GNM Head**: a statistical 3D head and face model with disentangled controls for identity, expression and head pose. It includes eyeballs, teeth and tongue. Backends: NumPy, JAX, PyTorch and TensorFlow.
- **GNM Prediction**: fits GNM Head meshes from single RGB images or monocular video.

Links:
- Project page: https://google.github.io/GNM/
- Tech report (GNM Head): https://arxiv.org/abs/2607.23687

How to use:
- Needs Python 3.12+. Install everything with `git clone https://github.com/google/gnm.git && cd gnm && pip install -e ".[all]"`; each package's README covers installing it on its own.
- Rendering needs LLVM (the default CPU backend) or an NVIDIA CUDA GPU. On macOS, `brew install llvm` and set `DRJIT_LIBLLVM_PATH`.
- The video examples need `ffmpeg` on `PATH`.
- Model weights download from Hugging Face by default: `google/gnm-v4`, `google/gnm-v3`, `google/gnm-expression-mapper-v4`, `google/glr-v4`, `google/gmr-v4`. They are public and not gated. Kaggle is an optional source and needs `pip install kagglehub`.

License and cost: the code and the Hugging Face weights are Apache-2.0, so commercial use is allowed. It is free: no paid tier, API key or account.

Training data: the README says the Prediction models use only consented or synthetic data.

Caveat: it covers the head only for now; "ecosystem" describes the roadmap, not a full-body model.
