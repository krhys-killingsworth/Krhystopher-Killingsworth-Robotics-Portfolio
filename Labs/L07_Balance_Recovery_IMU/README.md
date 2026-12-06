# Lab 7: Hardware for Balance, Recovery and Motion

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · October 28, 2026

## Problem
Detect when PiDog falls, run a "get up" recovery action, and refine motion so falls happen less often.

## Approach
Studied how the 6-DOF IMU, the 12 servos and the battery placement work together to keep the robot balanced.

## Results
| Topic | Finding |
|---|---|
| IMU | Accelerometer (tilt, 3 axes) and gyroscope (rotation speed, 3 axes), on the side of the body, over I2C at `0x36` |
| Fall detection | A threshold check: tilt past a set angle means the dog has likely fallen, so the code stops the current action and runs recovery |
| Stability | 8 leg servos hold matching angles, 3 neck servos keep the head's weight centered, and the battery sits low and centered under the chassis |
| Wobbly walking | SunFounder's common causes: servos not installed at 0°, angles that don't match the calibration ruler, a low battery, loose servo screws |
| Speed | Fast actions look lively but shift weight quickly, which makes falls more likely |

**Obstacle avoidance strategy:** walk forward, check the ultrasonic distance, and if something is too close, stop, back up and turn.

## How to reproduce
```bash
cd ~/pidog/examples
sudo python3 0_calibration.py    # match all 12 servos to the calibration ruler first
```
Then run SunFounder's IMU examples to read tilt and test fall recovery.

## Data access
No dataset; tilt and rotation come live from the IMU.

## What I learned / next steps
Good balance starts with a straight, evenly built body before any code corrects it. The speed trade-off came back in my final project: at maximum speed the jolts shook cables loose, so I tuned the speeds down until motion was smooth.

---
[← Back to portfolio home](../../README.md)
