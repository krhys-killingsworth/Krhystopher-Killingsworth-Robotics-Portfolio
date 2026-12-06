# Data access

K.A.I. Companion doesn't use a dataset. All of its input is live:

| Input | Source |
|---|---|
| Commands | Typed in the terminal, or spoken into the PiDog's voiceHAT microphone and transcribed by Google's free speech recognition service |
| Distance | The ultrasonic sensor on the PiDog's head, read every 0.05 s |
| Touch | The dual touch sensor on the head |
| Action choice | OpenAI `gpt-4o-mini`, called with your own `OPENAI_API_KEY` (optional) |

Without the robot, `sim_dog.py` stands in for all sensors. It starts 80 cm from a virtual wall, and each forward step moves it closer. Without an API key, `KAI_USE_LLM=0` switches to keyword matching.

Recorded results from my sessions are in [`results/`](results/): a simulation run, the test output, and the full final write-up with the robot test logs.
