# Lab 1: Robotics Hardware and Software Introduction

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · October 18, 2026

## Problem
Before the PiDog can move, I needed to understand how its three layers fit together: Python code on the Raspberry Pi, the Robot HAT that turns commands into electrical signals, and the servos and sensors that do the physical work.

## Approach
- Studied SunFounder's OS installation, module installation and FAQ pages.
- Downloaded Raspberry Pi OS (64-bit) for the robot's microSD card.
- Mapped the hardware: the Raspberry Pi 5 is the brain, the Robot HAT is the nervous system, and 12 metal-gear servos (8 legs, 3 neck, 1 tail) do the moving.

## Results: key concepts
| Concept | What I learned |
|---|---|
| Libraries | `robot-hat` controls low-level servos, PWM, pins and audio. `pidog` builds on it with the `Pidog` class for whole actions like stand, sit and walk. |
| 64-bit OS | Required. Some dependencies, including the `piper-tts` speech package, only install on 64-bit systems. |
| Raspberry Pi Imager | Sets the hostname, username, Wi-Fi and SSH before first boot, so the Pi can run without a monitor |
| PWM | A servo's angle is set by the length of a repeating pulse. Each servo has its own numbered PWM channel on the HAT. |
| I2C | A two-wire bus (SDA, SCL) shared by many devices, each with its own address. On PiDog the IMU is at `0x36` and the RGB light board at `0x74`. |

## How to reproduce
```bash
# Flash Raspberry Pi OS (64-bit) with Raspberry Pi Imager (enable SSH, set Wi-Fi), then on the Pi:
git clone https://github.com/sunfounder/pidog.git   # plus robot-hat and vilib, per SunFounder's install guide
sudo i2cdetect -y 1                                 # IMU should appear at 0x36, RGB board at 0x74
cd ~/pidog/examples && sudo python3 1_wake_up.py    # first demo: wake up, sit, wag tail
```

## Data access
No dataset. Reference: [SunFounder PiDog documentation](https://docs.sunfounder.com/projects/pidog/en/latest/).

## What I learned / next steps
A robot is a stack, and each layer depends on the one below it. Python basics carry straight over: variables hold angles, loops repeat a walk cycle, and `if` statements decide when to stop. Next: install the OS and libraries, run `i2samp.sh` to enable the speaker, and run `1_wake_up.py`.

📄 Original write-up: [PDF](results/Lab1_Robotics_Hardware_Software.pdf) · [Word](results/Lab1_Robotics_Hardware_Software.docx)

---
[← Back to portfolio home](../../README.md)
