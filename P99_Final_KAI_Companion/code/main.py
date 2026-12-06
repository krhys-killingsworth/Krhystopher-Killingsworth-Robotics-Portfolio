"""
main.py — K.A.I. Companion state machine.

States:  LISTENING -> THINKING -> ACTING -> (back to LISTENING)
         any state -> BLOCKED / ESTOP via the safety layer

Run on the robot:       python3 main.py
Run on a laptop (sim):  KAI_SIM=1 KAI_USE_LLM=0 python3 main.py
"""
import time
from enum import Enum

import config
from actions import ActionLibrary
from safety import SafetyMonitor
from llm_planner import Planner
import voice


class State(Enum):
    LISTENING = "listening"
    THINKING = "thinking"
    ACTING = "acting"
    ESTOP = "estop"


# Optional RGB feedback per state (stretch goal — safe to leave as-is)
STATE_COLORS = {
    State.LISTENING: ("breath", "cyan"),
    State.THINKING:  ("boom",   "yellow"),
    State.ACTING:    ("breath", "green"),
    State.ESTOP:     ("boom",   "red"),
}


class KaiCompanion:
    def __init__(self):
        self.lib = ActionLibrary()
        self.safety = SafetyMonitor(self.lib.dog, on_estop=self.lib.stop)
        self.lib.safety = self.safety
        self.planner = Planner(self.lib.allowed, self.lib.describe())
        self.state = None
        self.log = []   # (time, command, action, source, result) — useful for the write-up

    def set_state(self, s):
        self.state = s
        print(f"--- state: {s.value.upper()} ---")
        try:
            style, color = STATE_COLORS[s]
            self.lib.dog.rgb_strip.set_mode(style, color, bps=1)
        except Exception:
            pass  # lights are optional

    def run(self):
        self.safety.start()
        print("\nK.A.I. Companion ready. Touch the head anytime for emergency stop.")
        try:
            while True:
                # ---- ESTOP: wait for explicit reset ----
                if self.safety.estop:
                    self.set_state(State.ESTOP)
                    cmd = voice.listen()
                    if cmd and ("reset" in cmd or "okay" in cmd):
                        self.safety.reset_estop()
                        self.lib.stand()
                    elif cmd == "quit":
                        break
                    continue

                # ---- LISTENING ----
                self.set_state(State.LISTENING)
                cmd = voice.listen()
                if not cmd:
                    continue
                if cmd in ("quit", "exit"):
                    break
                if "stop" in cmd:          # spoken stop never needs the LLM
                    self.lib.stop()
                    continue

                # ---- THINKING ----
                self.set_state(State.THINKING)
                sensors = self.safety.snapshot()
                actions, source, reason = self.planner.plan(cmd, sensors)
                print(f"[plan] '{cmd}' -> {' + '.join(actions)}  (via {source}: {reason})")

                # ---- ACTING ----
                self.set_state(State.ACTING)
                msgs = []
                for action in actions:
                    ok, msg = self.lib.run(action)
                    print(f"[result] {'OK' if ok else 'BLOCKED'}: {msg}")
                    msgs.append(msg)
                    if not ok:
                        break   # stop the combo if a step is blocked or e-stopped
                self.log.append((time.strftime("%H:%M:%S"), cmd, " + ".join(actions), source, " ".join(msgs)))
        except KeyboardInterrupt:
            print("\nCtrl+C")
        finally:
            self.shutdown()

    def shutdown(self):
        print("\nShutting down...")
        self.safety.stop()
        self.lib.stop()
        self.lib.close()
        print("\nSession log:")
        for row in self.log:
            print("  ", " | ".join(row))


if __name__ == "__main__":
    KaiCompanion().run()
