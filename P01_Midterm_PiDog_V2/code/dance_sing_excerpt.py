"""
dance_sing.py (EXCERPT): custom "dance" and "sing" actions for the PiDog V2.

This is the core of the routine as printed in my midterm lab notebook
(results/PiDog_V2_Midterm_Lab_Notebook.pdf). It is an excerpt for reading,
not the complete runnable script: the helper _lights(), the sing() routine,
argument parsing (dance / sing / step mode) and the voice-assistant hook are
described in the notebook but not reproduced here.

Full script usage on the robot (over SSH):
    sudo python3 dance_sing.py              # dance
    sudo python3 dance_sing.py sing         # sing
    sudo python3 dance_sing.py dance step   # one move per Enter press
"""
from time import sleep

STEP_MODE = False   # True when run with "step": pause for Enter before every move


def _do(dog, name, steps=1, speed=60):
    """Run one preset action, wait for it to finish, then pause briefly."""
    if STEP_MODE:
        input(f"Next move: {name} (press Enter)")
    print(f"  -> {name}")
    dog.do_action(name, step_count=steps, speed=speed)
    dog.wait_all_done()
    sleep(0.2)


def dance(self):
    """Gentle dance: slower speeds (40-80), no push-ups or fast spins, so it stays stable on carpet."""
    dog = self.dog_obj
    _lights(dog, "boom", "pink", bps=3)          # noqa: F821 (helper defined in the full script)
    _do(dog, "stand", speed=50)
    for _ in range(2):
        _do(dog, "tilting_head_left", speed=70)
        _do(dog, "wag_tail", steps=3, speed=80)
        _do(dog, "tilting_head_right", speed=70)
        _do(dog, "wag_tail", steps=3, speed=80)
    _do(dog, "head_up_down", steps=2, speed=70)
    _do(dog, "stretch", speed=50)
    _do(dog, "stand", speed=50)
    _lights(dog, "breath", "cyan", bps=1)        # noqa: F821
