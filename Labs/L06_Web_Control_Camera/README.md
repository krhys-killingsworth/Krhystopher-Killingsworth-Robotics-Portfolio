# Lab 6: Hardware Behind Web Control and the Camera Feed

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · October 28, 2026

## Problem
Control PiDog from a web page with movement buttons and a live camera feed, and chain actions into routines.

## Approach
Installed the hardware the web app depends on, then designed how the web layer maps onto the robot code.

## Results
| Component | Role in the web app |
|---|---|
| Raspberry Pi 5 | Web server: runs the Flask app and the robot code at the same time; any browser on the same Wi-Fi can reach it |
| Robot HAT | Carries out each command; a button press becomes a Python call that moves the servos |
| Camera (ribbon cable) | Live feed captured and streamed to the page by SunFounder's `vilib` |

Design concepts:
- **Flask maps URLs to functions.** For example, `/forward` calls a walking action.
- **Action composition** chains stand → walk → sit → wag into one script, waiting for each action to finish before the next starts.
- **A status panel** shows ultrasonic distance and battery level next to the controls.

## How to reproduce
```bash
cd ~/pidog/examples
sudo python3 7_face_track.py    # any vilib example serves the stream
# then open http://<PiDog IP>:9000/mjpg in a browser on the same network
```

## Data access
No dataset; video comes live from the robot's camera.

## What I learned / next steps
A web control panel is just a front end for the same code and hardware built in earlier labs. Power the Pi off before plugging in the camera cable. I used `vilib`'s stream in Labs 8–9 and in the midterm demo.

📄 Original write-up with photos: [PDF](results/Lab6_Web_Control_Camera.pdf)

### Build photos

<table><tr><td width="50%"><img src="results/pi5.jpg" alt="Raspberry Pi 5 (8 GB): the robot's computer and web server"><br><sub>Raspberry Pi 5 (8 GB): the robot's computer and web server</sub></td><td width="50%"><img src="results/camera_module.jpg" alt="Camera module on its ribbon cable"><br><sub>Camera module on its ribbon cable</sub></td></tr><tr><td width="50%"><img src="results/head_front.jpg" alt="Head with camera and ultrasonic sensor"><br><sub>Head with camera and ultrasonic sensor</sub></td><td width="50%"><img src="results/rear_view.jpg" alt="Rear view: Pi ports and speaker"><br><sub>Rear view: Pi ports and speaker</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
