---
title: Genesis World — multi-physics simulation platform for robotics and physical AI
url: https://github.com/Genesis-Embodied-AI/genesis-world
topic: simulation-robotics
tags: [physics-simulation, robotics, 3d, machine-learning, pytorch, python, open-source]
summary: Apache-2.0 Python simulator (formerly named Genesis) that puts rigid bodies, soft bodies, cloth, liquids and granular materials in one scene, with sensors and photo-realistic rendering. It runs on anything from a laptop to datacenter GPUs and is aimed at robot learning.
date_added: 2026-12-23
type: repo
author: Genesis AI
---

What it does:
- **Physics**: rigid body, FEM, MPM and particle (PBD, SPH) solvers share one scene, so cloth on a robot or water turning a wheel can be simulated together.
- **Robotics**: loads URDF, MJCF, USD, OBJ and GLB; has inverse kinematics, controllers, parallel environments and domain randomization.
- **Sensors**: depth camera, lidar, IMU, tactile and contact force.
- **Rendering**: Nyx (its own renderer), Luisa (ray tracing) and Pyrender (fast raster).
- **Hardware**: its Quadrants compiler targets CUDA, AMD ROCm, Apple Metal, Vulkan and CPUs.

How to use:
- Install PyTorch first, then `pip install genesis-world` (Python 3.12 to 3.14).
- Run an example from a clone: `uv run examples/rigid/single_franka.py`
- Optional extras: `pip install gs-nyx` for the Nyx renderer; `pip install pyuipc` for the IPC solver (Linux or Windows x86 with an NVIDIA GPU).
- Docs: https://genesis-world.readthedocs.io/

License and cost: the source is Apache-2.0 and free.

Caveat: older tutorials use the former name and repository path (`Genesis-Embodied-AI/Genesis`).

Related in this index: MuJoCo, a smaller and longer-established engine focused on joints and contact.
