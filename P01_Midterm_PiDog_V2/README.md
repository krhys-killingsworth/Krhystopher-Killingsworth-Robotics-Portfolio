# Midterm: PiDog V2 Assembled, Calibrated and Demonstrated

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · November 10, 2026

## Problem
Show a fully assembled and calibrated PiDog V2 that walks, turns, sits and stands on command, reacts to a sensor, runs a custom action, and can be controlled remotely, with a lab notebook documenting which seeded examples were used and changed.

## Approach
1. **Install:** `robot-hat`, `vilib` and `pidog` from SunFounder's GitHub.
2. **Zero:** all 12 servos set to 0° with the V2 HAT button before attaching the arms.
3. **Assemble:** frame, legs, head, tail and electronics, following the official videos.
4. **Calibrate:** `sudo python3 0_calibration.py`, adjusting each servo to the 60°/90° calibration ruler.
5. **Verify:** `sudo python3 1_wake_up.py`. The dog woke, sat and wagged, confirming all 12 servos.
6. **Custom action:** wrote `dance_sing.py`, which adds **dance** and **sing** routines and registers both with PiDog's voice-assistant action list.

## Results
🎥 **Demo video:** [youtu.be/bTWrYbqN7kU](https://youtu.be/bTWrYbqN7kU) (full 11-minute version)

| Time | What's shown | Rubric item |
|---|---|---|
| 0:00–3:00 | Stands, walks, turns and settles on carpet | Assembly & calibration, basic motion |
| ~3:00 | Hand touches the head sensor, robot reacts | Sensor-driven behavior |
| 3:40–4:40 | Camera feed streamed to the classroom display | Remote control (camera) |
| 4:40–6:00 | Commanded from the laptop over SSH | Remote control (SSH) |

**The custom `dance_sing.py`** ([excerpt](code/dance_sing_excerpt.py)):
- **Dance:** pink lights → stand → two rounds of head tilt and tail wag → head up/down → stretch → calm cyan lights.
- **Sing:** yellow breathing lights → sit → howl → head tilts → tail wag.
- **Changes from the presets:** a gentle version (speeds 40–80, no push-ups or fast spins), `wait_all_done()` plus a 0.2 s pause between moves, **step mode** to advance one move per Enter press, `try/except` around lights and sound, and `finally: d.close()` to always release the servos.

## How to run
```bash
ssh <PiDog IP>
cd ~/pidog/examples
sudo python3 0_calibration.py               # calibrate against the ruler
sudo python3 2_function_demonstration.py    # number + Enter runs an action (1 = stand, 2 = sit)
sudo python3 4_response.py                  # touch and ultrasonic reactions
sudo python3 dance_sing.py dance step       # my custom routine, one move per Enter
```

## Data access
No dataset; all input comes from live sensors and keyboard commands.

## Problems and fixes
| Problem | Fix |
|---|---|
| Demo video too large for Canvas (11 min) | Posted the full version as an unlisted YouTube video and uploaded a 6.5-minute robot-focus cut |
| Camera stream "refused to connect" at the end | The stream only runs while its script runs, so restart the script to reconnect |

## What I learned / next steps
Following SunFounder's order (install → zero → assemble → calibrate) made calibration quick, because every joint started from a known zero. Building `dance_sing.py` taught me how preset actions chain together and how to hook into PiDog's action list. That's the same idea behind K.A.I. Companion's allowed-action library in the [final project](../P99_Final_KAI_Companion/).

📄 Full lab notebook: [PDF](results/PiDog_V2_Midterm_Lab_Notebook.pdf)

---
[← Back to portfolio home](../README.md)
