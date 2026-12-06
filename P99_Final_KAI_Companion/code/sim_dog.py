"""
sim_dog.py — fake Pidog for testing logic on a laptop (KAI_SIM=1).
Prints what the robot would do. Type 'obstacle' / 'clear' / 'touch' as commands
are NOT needed — instead edit SIM_DISTANCE below or call set_distance() in a REPL.
"""
import time
import random


class _Touch:
    def __init__(self):
        self.value = "N"

    def read(self):
        v, self.value = self.value, "N"
        return v


class _RGB:
    def set_mode(self, *a, **k):
        pass


class SimDog:
    def __init__(self):
        self.distance = 80.0
        self.dual_touch = _Touch()
        self.rgb_strip = _RGB()
        print("[sim] SimDog created (no hardware)")

    def do_action(self, name, step_count=1, speed=50):
        print(f"[sim] do_action({name!r}, steps={step_count}, speed={speed})")
        # walking forward gets you closer to the "wall"
        if name == "forward":
            self.distance = max(5.0, self.distance - 12 * step_count)
        elif name == "backward":
            self.distance += 12 * step_count

    def wait_all_done(self):
        time.sleep(0.2)

    def body_stop(self):
        print("[sim] body_stop()")

    def read_distance(self):
        return self.distance + random.uniform(-1, 1)

    def speak(self, name, volume=50):
        print(f"[sim] *{name}*")

    def close(self):
        print("[sim] closed")
