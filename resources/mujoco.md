---
title: MuJoCo — Google DeepMind's physics engine for joints and contact
url: https://github.com/google-deepmind/mujoco
topic: simulation-robotics
tags: [physics-simulation, robotics, 3d, machine-learning, webassembly, python, open-source]
summary: Free Apache-2.0 physics engine for fast, accurate simulation of jointed structures touching their environment, widely used in robotics, biomechanics and reinforcement learning. It has C, Python and JavaScript/WebAssembly interfaces and runs in the browser to try.
date_added: 2026-12-23
type: repo
author: Google DeepMind
---

What it does:
- Simulates articulated bodies with contact (the name stands for Multi-Joint dynamics with Contact), from models described in XML.
- Includes an interactive viewer (MuJoCo Studio and the classic `simulate`), and a Unity plug-in.

How to use:
- In the browser: https://mujoco.org for demos, or https://live.mujoco.org to drop in your own model.
- Python: `pip install mujoco` (3.11+).
- Prebuilt binaries for Linux, Windows x86-64 and Apple Silicon macOS are on the releases page.
- Free Colab notebooks: basics https://colab.research.google.com/github/google-deepmind/mujoco/blob/main/python/tutorial.ipynb and procedural model editing https://colab.research.google.com/github/google-deepmind/mujoco/blob/main/python/mjspec.ipynb
- Docs: https://mujoco.readthedocs.io/

Related projects by the same team:
- MuJoCo Playground, for training robot policies and moving them to real robots: https://github.com/google-deepmind/mujoco_playground
- MuJoCo Menagerie, a collection of good-quality robot models: https://github.com/google-deepmind/mujoco_menagerie

License and cost: Apache-2.0 and free.

Caveats: the browser version is slower than native. The `main` branch can be unstable, so use a release (they aim for one a month).

Related in this index: Genesis World adds soft bodies, cloth and liquids; sand3d exports URDF that MuJoCo can load.
