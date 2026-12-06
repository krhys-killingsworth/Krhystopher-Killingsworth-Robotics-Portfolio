"""
safety.py — independent sensor safety layer.

Runs in its own thread so it keeps watching sensors even while an action or
an LLM call is in progress. The LLM never sees or controls this layer; it can
only be told about sensor state as context.
"""
import threading
import time
import config


class SafetyMonitor:
    def __init__(self, dog, on_estop=None):
        self.dog = dog
        self.on_estop = on_estop        # callback, e.g. ActionLibrary.stop
        self.distance_cm = None
        self.blocked = False            # True when obstacle is too close
        self.estop = False              # True after head touch until reset
        self._running = False
        self._thread = None

    # ---------------- lifecycle ----------------
    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        print("[safety] monitor started")

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=1)

    def reset_estop(self):
        self.estop = False
        print("[safety] e-stop reset")

    # ---------------- state for the LLM prompt ----------------
    def snapshot(self):
        d = "unknown" if self.distance_cm is None else f"{self.distance_cm:.0f} cm"
        return {
            "front_distance": d,
            "obstacle_blocking_forward": self.blocked,
            "emergency_stop_active": self.estop,
        }

    # ---------------- background loop ----------------
    def _loop(self):
        while self._running:
            self._check_distance()
            self._check_touch()
            time.sleep(config.SAFETY_POLL_SEC)

    def _check_distance(self):
        try:
            d = self.dog.read_distance()
        except Exception as e:
            print(f"[safety] ultrasonic read failed: {e}")
            return
        if d is None or d < config.IGNORE_DISTANCE_BELOW:
            return  # bad / noisy reading — keep last known state
        self.distance_cm = d
        was_blocked = self.blocked
        if was_blocked:
            self.blocked = d < config.OBSTACLE_CLEAR_CM   # stay blocked until clearly past the buffer
        else:
            self.blocked = d < config.OBSTACLE_STOP_CM
        if self.blocked and not was_blocked:
            print(f"[safety] OBSTACLE at {d:.0f} cm — forward blocked")
        elif was_blocked and not self.blocked:
            print("[safety] path clear")

    def _check_touch(self):
        try:
            touch = self.dog.dual_touch.read()   # 'N' = none; 'L','R','LS','RS' = touched
        except Exception:
            return
        if touch != "N" and not self.estop:
            self.estop = True
            print(f"[safety] HEAD TOUCH ({touch}) — emergency stop")
            if self.on_estop:
                self.on_estop()
