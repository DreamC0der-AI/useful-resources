---
title: LeRobot — train real robots with free models and datasets
url: https://github.com/huggingface/lerobot
topic: simulation-robotics
tags: [robotics, robot-learning, imitation-learning, reinforcement-learning, dataset, hugging-face, pytorch, python, open-source]
summary: Apache-2.0 library from Hugging Face for controlling robots, recording demonstrations and training AI policies on them. Works with low-cost arms such as the SO-101 and up to humanoids, with thousands of shared datasets.
date_added: 2026-12-24
type: repo
author: Hugging Face
---

**When to use it:** teaching a real robot arm a task by showing it, or trying robot policies on shared data without a robot. For hardware, see the [SO-101 arm](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/so-101-robot-arm.md); for physics simulation, [MuJoCo](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/mujoco.md).

```bash
pip install lerobot                                  # small base
pip install 'lerobot[training]'                      # to train
pip install 'lerobot[core_scripts,feetech]'          # to record with an SO-101
lerobot-train --policy.type=act --dataset.repo_id=lerobot/aloha_mobile_cabinet --policy.push_to_hub=false
```

The path with a real arm: assemble and calibrate, control it with a second arm, gamepad, keyboard or phone, record demonstrations (`lerobot-record`), train (`lerobot-train`), then run the policy (`lerobot-rollout`). `lerobot-eval` tests in simulation.

- A good first policy is ACT. Diffusion Policy, reinforcement learning and larger vision-language-action models are included too.
- [Installation](https://huggingface.co/docs/lerobot/installation), [dataset format](https://huggingface.co/docs/lerobot/lerobot-dataset-v3), [using a trained policy](https://huggingface.co/docs/lerobot/inference), [adding your own robot](https://huggingface.co/docs/lerobot/integrate_hardware).

Caveats: training needs a decent graphics card or a rented one. Model weights and datasets have their own licenses.

Popularity: about 30,000 GitHub stars when checked on 2026-12-24.
