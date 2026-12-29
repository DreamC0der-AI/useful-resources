---
title: JSBSim — realistic flight physics for aircraft, rockets and drones
url: https://github.com/JSBSim-Team/jsbsim
topic: simulation-robotics
tags: [flight-simulation, physics-simulation, cpp, python, unreal-engine, drones, game-dev, reinforcement-learning, open-source]
summary: Free, open-source (LGPL 2.1) flight physics engine for planes, rockets and drones, usable from C++, Python, Matlab and Unreal Engine. Used by FlightGear and by the ArduPilot and PX4 autopilots. It calculates the flight and draws nothing.
date_added: 2026-12-29
type: tool
author: Jon S. Berndt and the JSBSim team
---

**Try it in Python.** Example aircraft are included:

```
pip install jsbsim
```
```python
import jsbsim
fdm = jsbsim.FGFDMExec(None)
fdm.load_script('scripts/c1723.xml')
fdm.run_ic()
while fdm.run():
    pass
```

- An aircraft is a set of XML files: shape, engines, controls, landing gear. The included `aeromatic` tool makes a first version from questions and answers.
- For a game, step the simulation each frame, then copy position and rotation to your model. For Unreal there is a [plugin](https://github.com/JSBSim-Team/jsbsim/blob/master/UnrealEngine/README.md).
- [Reference manual (PDF)](https://jsbsim.sourceforge.net/JSBSimReferenceManual.pdf)

**When not to use it:** an arcade flying game. Real flight is hard to control with a keyboard, and simple forces in your game engine feel better.

License: LGPL 2.1. You can use it in a closed game if players can replace the library, for example by linking it dynamically; changes to JSBSim itself must be shared.
