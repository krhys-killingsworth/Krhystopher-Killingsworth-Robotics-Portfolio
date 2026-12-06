# Lab 8: Computer Vision Fundamentals

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · November 19, 2026

## Problem
Give PiDog the ability to see: capture video, process each frame, find a target, and react to it.

## Approach
Worked over SSH in `~/pidog/examples` with SunFounder's `vilib` library, and ran and annotated two seeded examples:
1. **Face track** (`7_face_track.py`): `Vilib.human_detect_switch(True)`, then each loop reads `human_x`, `human_y` and `human_n` from `Vilib.detect_obj_parameter` and turns the head to re-center the face. A loud sound turns the head toward the noise.
2. **Red color detection** (`13_ball_track.py`): `Vilib.color_detect_switch(True)`, then reads `color_x`, `color_y` and `color_w`. The script subtracts the image center (320, 240) to get the offset. A width under 300 means the target is far enough away to walk toward.

## Results
| Test | What happened |
|---|---|
| Face, straight on | A blue bounding box followed my face, and the head kept it centered |
| Face, in profile | The box disappeared and the terminal showed `number: 0`; sound direction alone drove the head |
| Red target | No red ball available, so I used a water bottle's red label. It was boxed and tracked, and the dog stood and followed it. |

Reading the status line `direction: 73 | number: 0 | ex, ey: 0.0, 0.0 | yrp: -73, 0, 0` showed that when no face is found, the head yaw follows the sound direction.

**The image-processing pipeline behind color detection:** RGB → HSV (so hue holds up under different light) → blur (removes noise) → threshold mask (keep red pixels) → contours (largest region) → bounding box (center + width).

## How to run
```bash
cd ~/pidog/examples
sudo python3 7_face_track.py      # face + sound tracking
sudo python3 13_ball_track.py     # red color tracking
# watch the processed stream at http://<PiDog IP>:9000/mjpg
```
The `ALSA ... underrun occurred` message at start-up is a harmless audio warning.

## Data access
No dataset; frames come live from the camera at 640 × 480.

## What I learned / next steps
- Detection and movement are separate jobs: vilib finds the target, and the script decides what the dog does with it.
- The two detectors fail in opposite ways. Color detection is fast but can't tell a ball from a bottle label. Face detection is pickier about shape but loses a face in profile. Fluorescent classroom light affects both.
- The terminal output is as useful as the video, because it showed the dog was following noise rather than my face.
- Next: reading a target's position and size from vilib is the building block for making K.A.I. respond to what it sees.

📄 Original write-up: [text](results/Lab8_writeup.txt)

---
[← Back to portfolio home](../../README.md)
