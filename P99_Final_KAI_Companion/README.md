# K.A.I. Companion: an LLM-guided robot dog that safety can always overrule

**ITAI 2374 · Robot Operating Systems & Platforms · Lab 14 Final Project · Krhystopher Killingsworth**

<img src="results/kai_pidog_front.jpg" alt="The PiDog V2 running K.A.I. Companion" width="360" align="right">

A SunFounder PiDog V2 that takes spoken or typed commands. An LLM chooses what the dog should do, and every choice is checked against a fixed list of actions and live sensor readings before any motor moves.

> **The LLM suggests, the controller decides, and safety can always say no.**

**Quick links:** [Code](code/) · [Notebook version](KAI_Companion.ipynb) · [Tests](tests/test_kai.py) · [Full write-up (PDF)](results/KAI_Companion_Final_Project_WriteUp.pdf) · [Simulation run](results/simulation_run.txt)

<br clear="right">

## Problem

LLMs are good at understanding loose phrases like "take a seat", "come here" or "make some noise". But an LLM can also make things up, return broken output, or take too long to answer. On a robot that walks around people, the language model can't be the part that drives the motors or decides whether it's safe to move.

The project had to combine **motion**, **at least one sensor beyond motion**, and **vision, voice or an LLM**, using an original design rather than a straight tutorial run. K.A.I. Companion uses both voice and an LLM.

## Approach

<img src="results/architecture.png" alt="K.A.I. Companion architecture: voice, LLM planner and actions inside the main state machine, with an independent safety thread" width="720">

Every command passes through a **state machine** (`LISTENING → THINKING → ACTING`), and a **separate safety thread** can block or stop any action at any time.

| Layer | File | What it does |
|---|---|---|
| Input | [`voice.py`](code/voice.py) | Typed commands for testing, or the voiceHAT mic (found by name) with Google speech recognition |
| Planning | [`llm_planner.py`](code/llm_planner.py) | `gpt-4o-mini` picks 1–3 actions as JSON. `_validate()` rejects malformed replies, unknown actions and lists that are too long. A **keyword fallback** keeps the dog working offline. |
| Safety | [`safety.py`](code/safety.py) | Its own thread polls every 0.05 s. It blocks forward walking under **20 cm** and only clears past **25 cm** (hysteresis). A **head touch is an e-stop** that lasts until `reset`. |
| Action | [`actions.py`](code/actions.py) | The **only** code that moves the motors. It refuses unknown actions, a blocked path or an active e-stop. It also holds the push-up workout, the timed dance and begging. |
| Control | [`main.py`](code/main.py) | The state machine, with an `ESTOP` state, plus a session log printed at shutdown |
| Settings | [`config.py`](code/config.py) | Every tunable number: distances, speeds, reps, dance timing, volume |
| Testing | [`sim_dog.py`](code/sim_dog.py), [`test_hardware.py`](code/test_hardware.py), [`tests/`](tests/) | A simulated dog for laptop testing, the on-robot hardware checklist, and unit tests |

**What's original to this project:** the LLM-to-action validation layer, the independent safety thread, the state machine, sensor readings passed into the prompt, combo commands (up to 3 actions, stopping if any step is blocked), the 10-rep push-up workout with a bark after each rep, a dance timed to the song's beat drop, begging with mirrored paw angles so one front paw stays down, step-chunked walking, the keyword fallback and simulation mode.

**What comes from SunFounder:** the `pidog` library calls (`do_action`, `read_distance`, `dual_touch.read`, `speak`) and the preset tricks (`hand_shake`, `high_five`, `shake_head`, `push_up`, `stretch`, `howling`).

## Results

All features were tested on the robot. The only first-run failure was the microphone, and it was fixed in a later session.

| Test session | What was tested | Result |
|---|---|---|
| Hardware check | Motion, ultrasonic, touch, speaker, RGB lights, microphone | 5 of 6 passed; the mic needed software installed first |
| Typed commands | sit, stand, left, right, forward, back, wag, bark | 8 of 8 worked |
| Safety | Box in front of the dog; box placed mid-walk; head tap mid-walk; "sit" during e-stop; "reset" | Refused or stopped every time, 5 tries in a row |
| LLM | "take a seat" → `sit`, "come to me" → `walk_forward`, "spin left" → `turn_left`, "do a backflip" → `none` | All correct after a prompt fix |
| Voice | Spoken commands through the voiceHAT mic | 5 of 5 recognized and carried out |
| Tricks and routines | Shake hands, combo commands, push-up workout, timed dance, begging | All working; a head tap stops both routines |

Log from a session on the robot:

```
18:20:02 | spin left       | turn_left    | llm | Turned left.
18:20:15 | come to me      | walk_forward | llm | Stopped mid-walk: obstacle detected.
18:20:28 | make some noise | bark         | llm | Woof.
18:20:32 | do a backflip   | none         | llm | No action taken.
```

The tests in [`tests/test_kai.py`](tests/test_kai.py) need no robot and no API key. **19 of 19 pass** ([output](results/test_results.txt)). They cover the keyword fallback, LLM reply validation, obstacle hysteresis, the e-stop, and the action library's refusals.

<img src="results/kai_safety_monitor_terminal.jpg" alt="Terminal showing the safety monitor blocking forward motion" width="420">

*The safety monitor on the robot, blocking forward motion and stopping the dog mid-walk.*

**Demo video (3½ min):** [youtube.com/watch?v=pRTq-f4QFcQ](https://www.youtube.com/watch?v=pRTq-f4QFcQ). Shows walking, obstacle stops, the head-touch e-stop, the dance and begging.

## How to run

### On a laptop: simulation, no robot or API key

```bash
cd P99_Final_KAI_Companion/code
printf 'sit\nforward\nforward\nforward\nback\ndo a backflip\nbark\nquit\n' | KAI_SIM=1 KAI_USE_LLM=0 python3 main.py
```

The simulated dog starts 80 cm from a virtual wall. The third `forward` gets blocked, and `back` clears the path again. Compare your output with [`results/simulation_run.txt`](results/simulation_run.txt). To type commands yourself, leave off the `printf ... |` part.

To run the tests:

```bash
cd P99_Final_KAI_Companion
pip install pytest
python -m pytest tests -v
```

### On the PiDog's Raspberry Pi

1. Install SunFounder's `robot-hat`, `vilib` and `pidog` libraries ([install guide](https://docs.sunfounder.com/projects/pidog/en/latest/)), then:
   ```bash
   sudo pip3 install openai --break-system-packages --ignore-installed typing_extensions
   sudo pip3 install SpeechRecognition --break-system-packages
   sudo apt install -y python3-pyaudio flac
   ```
2. Load your API key. This happens once per login, and nothing shows on screen while you paste:
   ```bash
   read -s OPENAI_API_KEY && export OPENAI_API_KEY
   ```
3. Run it from `code/`:

| Mode | Command |
|---|---|
| Voice + LLM | `sudo OPENAI_API_KEY="$OPENAI_API_KEY" KAI_VOICE_MODE=mic python3 main.py 2>/dev/null` |
| Typed + LLM | `sudo OPENAI_API_KEY="$OPENAI_API_KEY" python3 main.py` |
| Keyword only (offline) | `sudo KAI_USE_LLM=0 python3 main.py` |
| Hardware checklist | `sudo python3 test_hardware.py` |

Tap the head for an emergency stop, then say or type `reset`. Say or type `quit`, or press Ctrl + C, to stop. To dance with music, add a song to [`code/songs/`](code/songs/). The API key is never stored in the code; it's passed in through an environment variable at start-up.

The whole project is also in [`KAI_Companion.ipynb`](KAI_Companion.ipynb). Its code cells write each file with `%%writefile`, and its last cell runs the simulation.

## Data

There's no dataset. All input is live: speech or typed text, the ultrasonic sensor and the touch sensor. See [`Data_Access.md`](Data_Access.md).

## Development log: problems and fixes

Testing in simulation and on the robot found 11 problems. Each was fixed and retested. Here are the main ones:

| Problem | Cause | Fix |
|---|---|---|
| "Do a backflip" made the dog walk backward | The keyword search found "back" inside "backflip" | Whole-word matching (`\b...\b`) |
| A command typed after a head tap still ran | `run()` didn't check the e-stop flag | Every action now refuses while the e-stop is active |
| The dog walked to 12 cm instead of stopping at 20 | Readings near 20 cm flickered between blocked and clear | Hysteresis: block under 20 cm, clear only past 25 cm |
| "Spin left" returned `none` | The prompt told the LLM to refuse anything unclear | The prompt now asks for the closest match, with examples |
| Walking was choppy | A safety check after every single step | `STEPS_PER_CHECK = 2` and separate walk and pose speeds |
| The first dance knocked the dog over | Turns went straight into push-ups | Removed the turns and redesigned it as two timed parts |
| At top speed, the jolts shook cables loose | Servo moves were too abrupt | Tuned to `POSE_SPEED 80`, `TURN_STEPS 4`, `DANCE_SPEED 60` |

All 11 are in the [full write-up](results/KAI_Companion_Final_Project_WriteUp.pdf).

## What I learned

- **An LLM is a planner, not a controller.** Treating its reply as a suggestion that gets validated meant that a made-up action, broken JSON or a timeout never turned into motor movement.
- **Safety needs its own thread.** The dog has to notice an obstacle while it's waiting on the LLM, so the stop can't depend on the AI's reply. In SunFounder's seeded example, an obstacle becomes a message for the AI. In mine, the safety monitor stops the legs directly.
- **Thresholds need a buffer.** A single 20 cm cutoff flickered. Two thresholds (hysteresis) made the stop reliable, the same way a thermostat works.
- **Tuning is a trade-off.** Checking after every step is safest but choppy. Maximum speed looks lively but shakes the hardware apart. I found the final values by testing on the real robot.

## Next steps

- Add vision: use the camera's face tracking from Labs 8–9 so "come here" walks toward the person.
- Run speech recognition offline with Vosk, as in Lab 11, so voice mode works without internet.
- Add rear and side awareness by using the sound direction sensor as a second safety input.
- Log sessions to a file automatically for longer-term testing.
