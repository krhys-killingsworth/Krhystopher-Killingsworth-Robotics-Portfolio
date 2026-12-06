# Lab 2: Assembling and Calibrating the PiDog V2

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · September 30, 2026

## Problem
A robot's movement quality is decided during assembly, long before any code runs. A servo fastened at the wrong angle passes that error on to every movement afterward.

## Approach
Our team followed the official SunFounder PiDog V2 assembly video in order, through the first ~4.5 minutes:
- Mounted the Raspberry Pi 5, seated the Robot HAT on the 40-pin GPIO header, and installed the battery pack.
- Sorted screws, standoffs and servo horns by step to avoid using the wrong length.
- **Zeroed each servo before attaching its horn**, using the V2 Robot HAT's zeroing button (V1 kits use `servo_zeroing.py`).
- Zeroed and installed the tail servo, then attached servos to all four lower leg pieces.

## Results
| Outcome | Detail |
|---|---|
| Chassis core built | Pi 5, Robot HAT+ 5 and battery mounted; camera ribbon cable connected |
| Tail servo | Zeroed with the HAT button, then fastened |
| Lower legs | SF006PRO metal-gear servos installed on all four pieces |
| Key distinction | **Zeroing** is the mechanical starting point set during assembly. **Calibration** is fine-tuning in software against the calibration ruler afterward. |

## How to reproduce
Follow the [SunFounder PiDog V2 assembly guide](https://docs.sunfounder.com/projects/pidog/en/latest/). On a V2 HAT, press the zero button with each servo connected before attaching its horn. On V1: `cd ~/pidog/examples && sudo python3 servo_zeroing.py`.

## Data access
No dataset; this was a hardware lab.

## Troubleshooting
- **Isolate the layer that fails.** The zero button works on the HAT without the Pi. If zeroing works but code can't move a servo, check the Pi-to-HAT GPIO connection.
- **Wrong leg angle:** power on, press zero, then remove and reattach the limb.
- **Power down before plugging in cables**, especially the camera ribbon.

## What I learned / next steps
Following the official order keeps every screw and connector reachable. Zero first, then attach. Next: finish the upper legs, head and sensors, then calibrate all 12 servos.

📄 Original write-up with all 16 photos: [PDF](results/Lab2_Assembling_Calibrating_PiDog.pdf)

### Build photos

<table><tr><td width="50%"><img src="results/kit.jpg" alt="The SunFounder PiDog V2 kit"><br><sub>The SunFounder PiDog V2 kit</sub></td><td width="50%"><img src="results/robot_hat.jpg" alt="Robot HAT+ 5 seated, camera ribbon connected"><br><sub>Robot HAT+ 5 seated, camera ribbon connected</sub></td></tr><tr><td width="50%"><img src="results/tail_zeroed.jpg" alt="Tail attached after zeroing"><br><sub>Tail attached after zeroing</sub></td><td width="50%"><img src="results/lower_leg_servos.jpg" alt="Servos on the four lower leg pieces"><br><sub>Servos on the four lower leg pieces</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
