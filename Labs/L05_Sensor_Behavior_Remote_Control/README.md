# Lab 5: Sensor Hardware for Behavior and Remote Control

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · October 28, 2026

## Problem
A behavior like "react to touch" is only as reliable as the sensor's mounting and wiring. This lab connected sensor input to robot actions and set up remote control.

## Approach
Built and wired the three sensors these behaviors depend on, then planned the control loop and the SSH remote-control setup.

## Results
| Sensor | Connection | Behavior it enables |
|---|---|---|
| Touch switch (back of head) | Robot HAT digital pins; reads LOW when touched | Front touch → alert, back touch → enjoyment |
| Sound direction (under the Pi) | SPI | Turn the head toward a sound |
| Ultrasonic ("eyes") | White → GPIO 17, yellow → GPIO 4; `-1` = not working | Distance to obstacles |

**Every reactive behavior is the same loop:** read a sensor, decide, act, repeat. A keyboard key can replace the sensor as the trigger, and a key press sent over the network turns that into remote control.

## How to reproduce
```bash
ssh <user>@<hostname>.local          # SSH enabled in Raspberry Pi Imager before first boot
cd ~/pidog/examples
sudo python3 4_response.py           # seeded example: touch and ultrasonic reactions
```

## Data access
No dataset; all input comes from live sensors.

## What I learned / next steps
Remote control adds network delay, so sensor-driven behaviors belong on the robot itself, while a laptop over SSH is best for starting and supervising scripts. This shaped my final project, where the safety monitor runs on the Pi in its own thread.

📄 Original write-up with photos: [PDF](results/Lab5_Sensor_Driven_Behavior_Remote_Control.pdf)

### Build photos

<table><tr><td width="50%"><img src="results/ultrasonic_eyes.jpg" alt="Ultrasonic sensor mounted as the "eyes""><br><sub>Ultrasonic sensor mounted as the "eyes"</sub></td><td width="50%"><img src="results/ultrasonic_back.jpg" alt="Back of the ultrasonic board"><br><sub>Back of the ultrasonic board</sub></td></tr><tr><td width="50%"><img src="results/sensor_wires.jpg" alt="Sensor wires on the HAT's digital pins"><br><sub>Sensor wires on the HAT's digital pins</sub></td><td width="50%"><img src="results/top_view.jpg" alt="Sensor cables running back to the HAT"><br><sub>Sensor cables running back to the HAT</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
