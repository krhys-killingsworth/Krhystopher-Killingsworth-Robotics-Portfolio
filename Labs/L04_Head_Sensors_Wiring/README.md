# Lab 4: Building PiDog's Head, Sensors and Wiring

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · October 18, 2026

## Problem
Every sensor the code reads has to be mounted and wired correctly first, or the code has nothing to read. This lab covered the assembly video from 13:30 to 22:29.

## Approach
- Built the **three-servo neck** (yaw, roll, pitch), zeroing each servo so the head starts facing straight ahead.
- Used brass standoffs to space the brackets so the head turns without binding.
- Installed the head's sensor package: the **camera** on the front, the **ultrasonic sensor** on top as the "eyes", and the **touch switch** on the back.
- Plugged each servo into its numbered PWM channel, then bundled the wiring in spiral wrap with slack at the neck.

## Results
| Sensor | Connection |
|---|---|
| Camera | Ribbon cable to the Pi's camera port |
| Ultrasonic, touch switch | Jumper wires to the Robot HAT's digital pins |
| 6-DOF IMU, RGB light board | Shared I2C bus (`0x36`, `0x74`) |

All 12 servos were in place: 8 legs, 3 neck, 1 tail.

## How to reproduce
```bash
sudo i2cdetect -y 1        # IMU at 0x36 and RGB board at 0x74; a missing address means a loose or misplaced cable
```
SunFounder's sensor tests isolate each part. An ultrasonic reading of `-1` means the sensor or its wiring has failed.

## Data access
No dataset; this was a hardware lab.

## What I learned / next steps
Servo plugs must match their channel, because the software assumes a fixed channel for each joint. Cable management is also a safety step, since a loose wire can snag a moving leg. Next: `basic_examples/`, RGB modes, and a numbered menu like SunFounder's Function Demonstration.

📄 Original write-up with photos: [PDF](results/Lab4_Head_Sensors_Wiring.pdf) · [Word](results/Lab4_Head_Sensors_Wiring.docx)

### Build photos

<table><tr><td width="50%"><img src="results/neck_servo.jpg" alt="Neck servo bracket"><br><sub>Neck servo bracket</sub></td><td width="50%"><img src="results/head_ultrasonic.jpg" alt="Head with the ultrasonic "eyes""><br><sub>Head with the ultrasonic "eyes"</sub></td></tr><tr><td width="50%"><img src="results/head_camera.jpg" alt="Camera installed in the head"><br><sub>Camera installed in the head</sub></td><td width="50%"><img src="results/wired_body.jpg" alt="Wiring routed back to the Robot HAT"><br><sub>Wiring routed back to the Robot HAT</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
