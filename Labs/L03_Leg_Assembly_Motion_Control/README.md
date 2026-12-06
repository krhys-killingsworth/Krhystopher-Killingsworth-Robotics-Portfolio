# Lab 3: Building PiDog's Legs for Motion Control

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · September 30, 2026

## Problem
Code can only command joints that were built straight and zeroed correctly. This lab built the leg system that every gait and preset action depends on (assembly video 4:30 to 13:30).

## Approach
- Built four **two-joint legs** (hip/shoulder + knee): 8 of PiDog's 12 servos.
- Zeroed each servo with the HAT button before fastening the horn.
- Checked left/right and front/back orientation against the video before tightening, since mirrored parts still fit but move the wrong way.
- Left slack in the servo wires for the full range of motion, and tightened screws snug but not stripped.

## Results
PiDog **stood on all four legs for the first time** at the end of this session.

How the build maps to the software:
| Hardware | Software |
|---|---|
| Legs, head and tail servo groups | Separate groups in the `pidog` library, each on its own daemon thread, so legs, head and tail can move at once |
| Zero positions | The reference every gait angle is measured from |
| A gait | A list of target angles for the 8 leg servos; presets like `stand` and `sit` are stored in `actions_dictionary.py` |

## How to reproduce
Follow the [assembly guide](https://docs.sunfounder.com/projects/pidog/en/latest/). With the power off, move each joint by hand. It should turn smoothly without grinding.

## Data access
No dataset; this was a hardware lab.

## What I learned / next steps
Calibration fixes small offsets, but it can't fix a leg mounted in the wrong orientation, so careful assembly comes first. Next: finish the build, run calibration, then work through `basic_examples/`.

📄 Original write-up with all 20 photos: [PDF](results/Lab3_Foundational_Motion_Action_Control.pdf)

### Build photos

<table><tr><td width="50%"><img src="results/workspace.jpg" alt="Workspace: hardware sorted by bag"><br><sub>Workspace: hardware sorted by bag</sub></td><td width="50%"><img src="results/legs_assembled.jpg" alt="Leg servos wired to the Robot HAT"><br><sub>Two-joint legs with knee servos</sub></td></tr><tr><td width="50%"><img src="results/first_stand.jpg" alt="Both sides mounted: PiDog stands for the first time"><br><sub>Both sides mounted: PiDog stands for the first time</sub></td><td width="50%"><img src="results/front_view.jpg" alt="Front view: four legs, battery underneath"><br><sub>Front view: four legs, battery underneath</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
