# Krhystopher Killingsworth · Robotics Portfolio

**ITAI 2374 · Robot Operating Systems & Platforms** · Houston City College · Professor Ayyagari · Fall 2026

<img src="docs/images/pidog_hero.jpg" alt="My SunFounder PiDog V2" width="300" align="right">

I'm an AI student who builds robots that are **safe by design**. This semester I assembled, calibrated and programmed a SunFounder PiDog V2 quadruped from a box of parts, then gave it vision, voice and an LLM brain. My final project, **K.A.I. Companion**, lets a language model choose the robot's actions while an independent safety layer keeps the final say.

I'm pursuing an A.A.T. in Artificial Intelligence (Spring 2027), then a B.A.T. in AI & Robotics. I'm an AWS AI & ML Scholar on the Agent Developer track, and before HCC I spent 13 years in healthcare and customer support, which is where my focus on safety and people comes from.

<br clear="right">

## ⭐ Featured project: [K.A.I. Companion](P99_Final_KAI_Companion/)

> **The LLM suggests, the controller decides, and safety can always say no.**

A voice-controlled PiDog that uses `gpt-4o-mini` to turn loose commands ("take a seat", "bark and shake your head") into 1–3 actions from a fixed list. Every reply is validated, and a separate safety thread blocks forward walking under 20 cm and treats a head tap as an emergency stop.

| | |
|---|---|
| **Stack** | Python · Raspberry Pi 5 · SunFounder `pidog` · OpenAI API · SpeechRecognition · threading |
| **Design** | State machine · LLM output validation · keyword fallback · hysteresis · simulation mode |
| **Results** | Every safety test refused or stopped, 5 tries in a row · 5 of 5 voice commands · **19 of 19 unit tests pass** |
| **Try it** | Runs on a laptop with no robot and no API key: [how to run](P99_Final_KAI_Companion/README.md#how-to-run) |

<img src="docs/images/kai_architecture.png" alt="K.A.I. Companion architecture" width="640">

## 📂 What's in this repo

| Folder | What it is |
|---|---|
| [`P99_Final_KAI_Companion/`](P99_Final_KAI_Companion/) | **Final project:** code, notebook, tests, results and full write-up |
| **Demo** | [Watch the 3½-minute video](https://www.youtube.com/watch?v=pRTq-f4QFcQ) |
| [`P01_Midterm_PiDog_V2/`](P01_Midterm_PiDog_V2/) | Midterm: assembled and calibrated PiDog, custom `dance_sing.py` routine, [demo video](https://youtu.be/bTWrYbqN7kU) |
| [`Labs/`](Labs/) | 11 weekly labs, from assembly to computer vision, sensor fusion and voice |
| [`Assignments/`](Assignments/) | Robot analysis, Robot HAT documentation, AI glossary, Raspberry Pi 5 presentation |
| [`docs/`](docs/) | Shared images and diagrams |

### The semester at a glance

| Stage | Labs | What I built or learned |
|---|---|---|
| **Build** | [L01](Labs/L01_Robotics_Hardware_Software/) · [L02](Labs/L02_Assembly_Calibration/) · [L03](Labs/L03_Leg_Assembly_Motion_Control/) · [L04](Labs/L04_Head_Sensors_Wiring/) | Assembled the PiDog V2: zeroed and installed 12 servos, built the legs and neck, wired the camera, ultrasonic, touch and IMU |
| **Behave** | [L05](Labs/L05_Sensor_Behavior_Remote_Control/) · [L06](Labs/L06_Web_Control_Camera/) · [L07](Labs/L07_Balance_Recovery_IMU/) · [Midterm](P01_Midterm_PiDog_V2/) | Sense-decide-act loops, SSH remote control, web streaming, balance; calibrated the robot and wrote custom actions |
| **Perceive** | [L08](Labs/L08_Computer_Vision_Fundamentals/) · [L09](Labs/L09_Face_Tracking/) | Face and color tracking with `vilib`; proportional head control with dead zones |
| **Think** | [L10](Labs/L10_Autonomous_Navigation_Sensor_Fusion/) · [L11](Labs/L11_Voice_Interaction/) | Multi-sensor fusion, speech-to-text, wake words, LLM-driven behavior |
| **Integrate** | [Final](P99_Final_KAI_Companion/) | All of the above in one safe, original system |

## 🛠 Skills and technologies

- **Robotics:** quadruped assembly and servo calibration · PWM and I2C · ultrasonic, IMU, touch and sound-direction sensors · sensor fusion · obstacle avoidance
- **AI:** LLM tool selection with structured JSON output · prompt engineering · output validation · speech-to-text (Vosk, Google) · local LLMs (Ollama) · computer vision (face and color detection)
- **Software:** Python · threading · state machines · unit testing with `pytest` · simulation for hardware-free testing · Jupyter
- **Platforms:** Raspberry Pi 5 / Raspberry Pi OS · SunFounder Robot HAT, `pidog`, `vilib` · SSH and Linux CLI · Flask concepts · Git

## ▶️ Quick start

```bash
git clone https://github.com/krhys-killingsworth/Krhystopher-Killingsworth-Robotics-Portfolio.git
cd Krhystopher-Killingsworth-Robotics-Portfolio/P99_Final_KAI_Companion

# Run the robot's logic in simulation (Python 3.9+, nothing else to install):
cd code && KAI_SIM=1 KAI_USE_LLM=0 python3 main.py      # type: sit, forward, bark, quit

# Run the tests:
cd .. && pip install pytest && python -m pytest tests -v
```

Running on the real PiDog: see each project's **How to run** section. Lab code uses SunFounder's seeded examples in `~/pidog/examples`.

## 📫 Contact

- **GitHub:** [@krhys-killingsworth](https://github.com/krhys-killingsworth)
- **LinkedIn:** [linkedin.com/in/krhystopher-killingsworth-045573191](https://www.linkedin.com/in/krhystopher-killingsworth-045573191/)
- **Email:** killingsworthaistudio@gmail.com

---
<sub>Hardware: SunFounder PiDog V2 kit. Seeded examples and libraries © SunFounder; see their [documentation](https://docs.sunfounder.com/projects/pidog/en/latest/). Original code in this repo by Krhystopher Killingsworth.</sub>
