# Lab 11: Voice Interaction and Speech Processing

**ITAI 2374 · Robot Operating Systems & Platforms · Professor Ayyagari · Krhystopher Killingsworth** · November 14, 2026

## Problem
Give PiDog a voice interface: hear speech, turn it into text, decide what to do, and answer out loud or with a movement.

## Approach
Tested each stage of the pipeline on its own before combining them:
1. **Audio hardware:** `arecord`/`aplay` found the mic as the Google voiceHAT card (card 2, device 0).
2. **Speech-to-text:** wrote `test_stt_vosk.py` to run Vosk offline on the Pi.
3. **Language model:** wrote `test_llm_ollama.py` using `from pidog.llm import Ollama`.
4. **Full loop:** SunFounder's `19_voice_active_dog_ollama.py` with the wake word "hey buddy".

## Results
| Stage | Result |
|---|---|
| Vosk STT | "hello" and "hey buddy" recognized correctly; "ole buddy" and fragments ("you", "oh") from room noise |
| Ollama LLM | Greeted me; "Bark" returned "WOOF!" |
| Full voice dog | `heard: hey buddy` → `Waked, Listening ...` → "what's your favorite trick" → answered in character ("shake hands"), and moved with the RGB strip changing color |

| Problem | Cause → fix |
|---|---|
| `NameError: name 'Ollama' is not defined` | The import line was lost when pasting into nano → recreated the file and checked it with `head -1` |
| `can't open file ...test_llm_ollama.pysudo` | The command was pasted twice on one line → re-ran it once |
| A run-on transcript mixing in nearby voices | The mic kept listening → restarted and waited for `Waked, Listening ...` before speaking |

## How to run
```bash
arecord -l                                     # confirm the voiceHAT capture device
cd ~/pidog/examples
sudo python3 19_voice_active_dog_ollama.py     # say "hey buddy", then a question
```
This requires the Vosk and Ollama setup in [SunFounder's documentation](https://docs.sunfounder.com/projects/pidog/en/latest/).

## Data access
No dataset; audio is captured live from the voiceHAT microphone.

## What I learned / next steps
A voice interface is a pipeline, and each stage can fail on its own. Recognition accuracy depends more on the room than on the code, and the wake word is what keeps the dog usable in a noisy classroom. An LLM lets the dog answer open questions, at the cost of a slower response. Those trade-offs led to my final project's design: an LLM planner with a keyword fallback.

📄 Original write-up with terminal photos: [PDF](results/Lab11_Voice_Interaction.pdf)

### Build photos

<table><tr><td width="50%"><img src="results/vosk_terminal.jpg" alt="Audio device check and Vosk speech-to-text test"><br><sub>Audio device check and Vosk speech-to-text test</sub></td><td width="50%"><img src="results/voice_exchange.jpg" alt="PiDog standing, RGB strip lit, during a voice exchange"><br><sub>PiDog standing, RGB strip lit, during a voice exchange</sub></td></tr></table>

---
[← Back to portfolio home](../../README.md)
