# Lab 9: Vision-Guided Behavior with Face Tracking

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · November 12, 2026

## Problem
Use the camera to detect a face, turn the head to keep it centered, and greet the person with a tail wag and a bark, all smoothly and in real time.

## Approach
Studied how SunFounder's Face Track example (Project 7) connects detection to the neck servos:
1. `Vilib.camera_start()` and `Vilib.human_detect_switch(True)` start the camera and face detection.
2. Each loop reads `human_n`, `human_x` and `human_y` from the 640 × 480 frame.
3. It measures the error from center (320, 240). Outside a **15 px** horizontal or **25 px** vertical dead zone, it adjusts yaw or pitch, with step size growing as the error grows.
4. `head_move([[yaw, 0, pitch]], pitch_comp=-40, immediately=True, speed=100)` sends the angles. Yaw is clamped to ±80° and pitch to ±30° to protect the servos.
5. The loop repeats every 0.05 s.

On the first detection, PiDog wags and barks once. With no face in view, the chest strip runs a slow pink "breath" light and the head turns toward claps.

## Results
A 14-second test video showed the blue box locking onto a teammate's face and the head keeping it centered as he moved. Issues the video revealed:
- **Color tint:** a purple/teal cast, likely white balance under classroom lights or swapped color channels. Detection still worked.
- **Motion blur:** fast head turns blurred frames and dropped detection. Smaller steps or a lower speed would keep frames sharp.

| Problem | Fix |
|---|---|
| No video at start-up | Reseat the camera ribbon cable and check its orientation (SunFounder FAQ Q11) |
| Permission or GPIO errors | Run with `sudo python3` |
| Head moves the wrong way | Check `vflip`/`hflip` in `Vilib.camera_start()` |
| Head jitters around the face | Raise the dead zones or shrink the step size |
| Head lags behind the face | Keep the 0.05 s loop and `speed=100`; close other programs |

## How to run
```bash
cd ~/pidog/examples
sudo python3 7_face_track.py
# live view: http://<PiDog IP>:9000/mjpg
```

## Data access
No dataset; frames come live from the camera.

## What I learned / next steps
The tracking loop is a **proportional controller**: the bigger the error, the bigger the correction. Dead zones stop jitter, and clamps protect the hardware. Debugging is easier when you split the problem: first confirm detection in the stream (is the box there?), then check movement (does the head follow?).

📄 Original write-up: [PDF](results/Lab9_Face_Tracking.pdf)

---
[← Back to portfolio home](../../README.md)
