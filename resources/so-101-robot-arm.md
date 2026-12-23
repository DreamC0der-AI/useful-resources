---
title: SO-101 — a low-cost robot arm you can 3D print
url: https://github.com/TheRobotStudio/SO-ARM100
topic: simulation-robotics
tags: [robotics, 3d-printing, hardware, robot-arm, open-hardware, robot-learning, open-source]
summary: Apache-2.0 design for a small robot arm: printable parts, a parts list with prices, and assembly instructions. One arm costs about 122 USD in parts, or about 230 USD for a pair where one arm steers the other.
date_added: 2026-12-24
type: repo
author: The Robot Studio and Hugging Face
---

**When to use it:** a first real robot for learning or AI experiments. The design files are free; the motors and electronics are not. It is made to work with [LeRobot](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/lerobot.md).

What to buy, by the README's US prices (it lists sources in other regions too):
- **One arm that follows (about 122 USD):** 6 STS3215 servos, a motor control board, power supply, USB-C cable and table clamps.
- **A pair, leader and follower (about 230 USD):** 12 servos in three gear ratios, plus 2 boards. You move the leader by hand and the follower copies it, which is how you record training data.

Steps: print a small gauge first to check your printer's accuracy, print the parts, remove the supports, then follow the [assembly and setup guide](https://huggingface.co/docs/lerobot/so101).

Optional parts in the repo: camera mounts, softer grippers, touch sensing, other bases. Kits and printed parts are sold by several shops if you have no printer.

Caveats:
- Prices exclude printing, shipping and tax, and change.
- Match the gear ratios to the right joints when you build the leader arm.
- The repo is still called SO-ARM100. SO-101 is the newer version, so build that one.

Popularity: about 8,600 GitHub stars when checked on 2026-12-24.
