# Lab 10: Autonomous Navigation and Multi-Sensor Fusion

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · November 19, 2026

## Problem
Move from reacting to one sensor at a time to navigating with several sensors working together.

## Approach
1. **Ultrasonic obstacle avoidance** in SunFounder's AI example `20_voice_active_dog_gpt.py`, where `TOO_CLOSE` (10 cm) injects a "too close" message and the dog backs up.
2. **Touch and sound direction:** the dual touch sensor reports stroke direction (`FRONT_TO_REAR` is liked, `REAR_TO_FRONT` is disliked), and `my_dog.ears.read()` returns a sound's direction (0–360°) for head yaw.
3. **Full fused run:** voice, vision, ultrasonic and touch in one loop.
4. **Extension:** ran the same safety idea in my own K.A.I. Companion code.

## Results
| Input | Sensor | Result |
|---|---|---|
| Hand in front of the face | Ultrasonic | `too close: 9.97cm` and `7.31cm` → `ACTIONS: backward` both times |
| Back-to-front stroke | Dual touch | `REAR_TO_FRONT` → `ACTIONS: shake head, fluster` |
| Clap beside the dog | Sound direction | The head turned toward the clap every time |
| "can you bark" | Microphone | `ACTIONS: bark` |

**Each sensor answers a different question.** Vision: what's in front? Ultrasonic: is anything close enough to back away from? Sound: did something happen beside or behind? Touch: is someone touching the dog, and which way?

**K.A.I. Companion extension** (`sudo KAI_USE_LLM=0 python3 main.py`):
```
[safety] OBSTACLE at 17 cm - forward blocked
[plan] 'forward' -> walk_forward (via keyword: matched keyword)
[actions] STOP
[result] BLOCKED: Stopped mid-walk: obstacle detected.
```
In SunFounder's version, an obstacle becomes a message for the AI to respond to. In mine, the safety monitor stops the legs directly, even mid-walk.

## How to run
```bash
cd ~/pidog/examples
sudo python3 20_voice_active_dog_gpt.py    # needs an OpenAI key set up per SunFounder's docs; wake word "hey buddy"
```
For the K.A.I. extension, see [the final project](../../P99_Final_KAI_Companion/).

## Data access
No dataset; all input comes from live sensors.

## Troubleshooting highlights
| Problem | Cause → fix |
|---|---|
| `[plan] 'forwardforward' -> none` | Typed while log lines were printing, so two inputs merged → retyped on its own line |
| Log flickered between "blocked" and "path clear" | Readings hovered at the limit → a buffer zone (**hysteresis**), which I added to the final project |

## What I learned / next steps
Autonomous navigation is a loop, not a single decision. Each sensor covers a gap the others leave, and fusing them is what makes the dog seem aware. **Where the safety decision lives matters:** for a robot near people, the hard stop shouldn't depend on the AI's reply.

📄 Original write-up with terminal photos: [PDF](results/Lab10_Autonomous_Navigation_Sensor_Fusion.pdf)

### Build photos

<table><tr><td width="50%"><img src="results/obstacle_walk.jpg" alt="Obstacle test: walking on open carpet"><br><sub>Obstacle test: walking on open carpet</sub></td><td width="50%"><img src="results/obstacle_hand.jpg" alt="A hand as the obstacle"><br><sub>A hand as the obstacle</sub></td></tr><tr><td width="50%"><img src="results/touch_test.jpg" alt="Touch test: stroking the head sensor"><br><sub>Touch test: stroking the head sensor</sub></td><td width="50%"><img src="results/led_response.jpg" alt="Chest LED strip responding to touch"><br><sub>Chest LED strip responding to touch</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
