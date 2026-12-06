"""
actions.py — the fixed action library.

This is the ONLY place that talks to the PiDog motors. The LLM can never call
servos directly; it can only name an action from ALLOWED_ACTIONS, and the
controller decides whether to run it.
"""
import os
import time
import config

# ------------------------------------------------------------------
# Hardware or simulator
# ------------------------------------------------------------------
if config.SIMULATE:
    from sim_dog import SimDog as Pidog
else:
    from pidog import Pidog


class ActionLibrary:
    # Actions that move the body forward and must pass the safety check
    FORWARD_ACTIONS = {"walk_forward"}

    def __init__(self, safety=None):
        self.dog = Pidog()
        self.safety = safety          # set later by main.py
        self.dog.do_action("stand", speed=config.POSE_SPEED)
        self.dog.wait_all_done()

        # name -> (function, short description used in the LLM prompt)
        self.actions = {
            "walk_forward":  (self.walk_forward,  "walk forward a few steps"),
            "walk_backward": (self.walk_backward, "walk backward a few steps"),
            "turn_left":     (self.turn_left,     "turn left in place"),
            "turn_right":    (self.turn_right,    "turn right in place"),
            "sit":           (self.sit,           "sit down"),
            "stand":         (self.stand,         "stand up"),
            "lie_down":      (self.lie_down,      "lie down"),
            "wag_tail":      (self.wag_tail,      "wag tail happily"),
            "bark":          (self.bark,          "bark once"),
            "none":          (self.idle,          "do nothing (unclear or unsafe request)"),
            "dance":         (self.dance,         "dance to music: head shakes and tail wags, then push-ups when the beat drops"),
        }
        self._presets = {}     # SunFounder preset functions that loaded, by our name
        self._load_extras()
        if hasattr(self.dog, "legs_move"):
            self.actions["beg"] = (self.beg, "sit and beg: paws go up and down one at a time while whining")

    # ---------------- extra tricks from SunFounder's preset actions ----------------
    # our name -> (SunFounder function name, description for the LLM, sit first?)
    EXTRAS = {
        "shake_hands": ("hand_shake", "sit and offer a paw to shake hands", True),
        "high_five":   ("high_five",  "sit and give a high five", True),
        "shake_head":  ("shake_head", "shake head side to side, like saying no", False),
        "push_up":     ("push_up",    "do push-ups", False),
        "stretch":     ("stretch",    "stretch the body", False),
        "howl":        ("howling",    "howl", False),
    }

    def _load_extras(self):
        """Add only the tricks your installed pidog library actually has."""
        pa = None
        try:
            from pidog import preset_actions as pa
        except Exception:
            import os, sys
            user = os.environ.get("SUDO_USER", "")
            for folder in (os.path.expanduser(f"~{user}/pidog/examples"),
                           os.path.expanduser("~/pidog/examples")):
                if os.path.isfile(os.path.join(folder, "preset_actions.py")):
                    sys.path.insert(0, folder)
                    try:
                        import preset_actions as pa
                    except Exception as e:
                        print(f"[actions] couldn't load preset actions: {e}")
                    break
        loaded = []
        for name, (fn_name, desc, sit_first) in self.EXTRAS.items():
            fn = getattr(pa, fn_name, None) if pa else None
            if callable(fn):
                self._presets[name] = fn
                self.actions[name] = (self._make_preset(fn, sit_first), desc)
                loaded.append(name)
        if "push_up" in self.actions:
            fn = getattr(pa, "push_up")
            reps = getattr(config, "PUSHUP_REPS", 10)
            self.actions["push_up"] = (self._pushup_routine(fn),
                                       f"push-up workout: {reps} push-ups, barking after each one")
        print(f"[actions] extra tricks loaded: {', '.join(loaded) if loaded else 'none'}")

    def _pushup_routine(self, fn):
        """Custom routine: push-up + bark, repeated. Head touch stops it between reps."""
        def run():
            reps = getattr(config, "PUSHUP_REPS", 10)
            for i in range(reps):
                if self.safety and self.safety.estop:
                    self.stop()
                    return False, f"Stopped after {i} push-ups: touch e-stop."
                fn(self.dog)
                self.dog.wait_all_done()
                self.bark()
                print(f"[actions] push-up {i + 1}/{reps}")
            return True, f"Did {reps} push-ups."
        return run

    def _make_preset(self, fn, sit_first):
        def run():
            if sit_first:
                self.dog.do_action("sit", speed=config.POSE_SPEED)
                self.dog.wait_all_done()
            fn(self.dog)
            self.dog.wait_all_done()
            return True, f"Did {fn.__name__}."
        return run

    # ---------------- public ----------------
    @property
    def allowed(self):
        return set(self.actions.keys())

    def describe(self):
        """Text list of actions for the LLM prompt."""
        return "\n".join(f"- {k}: {v[1]}" for k, v in self.actions.items())

    def run(self, name):
        """Run an action by name. Returns (ok, message)."""
        if name not in self.actions:
            return False, f"Unknown action '{name}' rejected."
        if self.safety and self.safety.estop:
            return False, "Emergency stop active: type 'reset' first."
        if name in self.FORWARD_ACTIONS and self.safety and self.safety.blocked:
            self.bark()
            return False, "Obstacle ahead: forward motion blocked."
        fn, _ = self.actions[name]
        return fn()

    def stop(self):
        """Emergency stop: clear queued motion and hold position."""
        try:
            self.dog.body_stop()
        except AttributeError:
            # fallback if your library version lacks body_stop()
            self.dog.do_action("stand", speed=100)
        print("[actions] STOP")

    def close(self):
        self.dog.close()

    # ---------------- individual actions ----------------
    def walk_forward(self):
        """Walk step by step, re-checking safety between steps."""
        for _ in range(config.WALK_STEPS):
            if self.safety and self.safety.blocked:
                self.stop()
                self.bark()
                return False, "Stopped mid-walk: obstacle detected."
            if self.safety and self.safety.estop:
                self.stop()
                return False, "Stopped: touch e-stop."
            self.dog.do_action("forward", step_count=config.STEPS_PER_CHECK, speed=config.WALK_SPEED)
            self.dog.wait_all_done()
        return True, "Walked forward."

    def walk_backward(self):
        self.dog.do_action("backward", step_count=config.WALK_STEPS, speed=config.WALK_SPEED)
        self.dog.wait_all_done()
        return True, "Walked backward."

    def turn_left(self):
        self.dog.do_action("turn_left", step_count=config.TURN_STEPS, speed=config.WALK_SPEED)
        self.dog.wait_all_done()
        return True, "Turned left."

    def turn_right(self):
        self.dog.do_action("turn_right", step_count=config.TURN_STEPS, speed=config.WALK_SPEED)
        self.dog.wait_all_done()
        return True, "Turned right."

    def sit(self):
        self.dog.do_action("sit", speed=config.POSE_SPEED)
        self.dog.wait_all_done()
        return True, "Sitting."

    def stand(self):
        self.dog.do_action("stand", speed=config.POSE_SPEED)
        self.dog.wait_all_done()
        return True, "Standing."

    def lie_down(self):
        self.dog.do_action("lie", speed=config.POSE_SPEED)
        self.dog.wait_all_done()
        return True, "Lying down."

    def wag_tail(self):
        self.dog.do_action("wag_tail", step_count=5, speed=100)
        self.dog.wait_all_done()
        return True, "Wagging tail."

    def bark(self):
        try:
            self.dog.speak("single_bark_1", volume=config.BARK_VOLUME)
        except Exception as e:  # sound file names vary by library version
            print(f"[actions] bark sound failed: {e}")
        time.sleep(0.3)
        return True, "Woof."

    # ---------------- dance to music ----------------
    def _find_song(self):
        """Use config.DANCE_SONG if set, else the first .mp3/.wav in the songs folder."""
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "songs")
        chosen = getattr(config, "DANCE_SONG", "")
        if chosen:
            path = chosen if os.path.isabs(chosen) else os.path.join(folder, chosen)
            return path if os.path.isfile(path) else None
        if os.path.isdir(folder):
            for f in sorted(os.listdir(folder)):
                if f.lower().endswith((".mp3", ".wav")):
                    return os.path.join(folder, f)
        return None

    def _start_music(self, song):
        try:
            from robot_hat import Music
            music = Music()
            try:
                music.music_set_volume(getattr(config, "MUSIC_VOLUME", 100))
            except Exception:
                pass
            music.music_play(song)
            print(f"[actions] playing {os.path.basename(song)}")
            return music
        except Exception as e:
            print(f"[actions] couldn't play music: {e}")
            return None

    def _reset_pose(self):
        """Stand straight and pause briefly."""
        self.dog.do_action("stand", speed=config.POSE_SPEED)
        self.dog.wait_all_done()
        time.sleep(getattr(config, "DANCE_PAUSE", 0.4))

    def dance(self):
        """Two-part routine timed to the song:
        part 1 (0s -> DANCE_SWITCH_SECONDS): alternate head shake and tail wag
        part 2 (switch -> DANCE_SECONDS): push-ups until the end
        A head touch stops the music and the dance at any time."""
        d = self.dog
        sp = getattr(config, "DANCE_SPEED", 60)
        switch_at = getattr(config, "DANCE_SWITCH_SECONDS", 14)
        total = getattr(config, "DANCE_SECONDS", 60)

        def wag():
            d.do_action("wag_tail", step_count=6, speed=sp)
            d.wait_all_done()

        part1 = []
        if "shake_head" in self._presets:
            part1.append(("shake_head", lambda: (self._presets["shake_head"](d), d.wait_all_done())))
        part1.append(("wag", wag))
        push = self._presets.get("push_up")

        song = self._find_song()
        if not song:
            print("[actions] no .mp3 in the songs folder: dancing without music")
        music = self._start_music(song) if song else None
        start = time.time()
        moves, stopped, part = 0, False, 1

        while time.time() - start < total:
            if self.safety and self.safety.estop:
                stopped = True
                break
            if part == 1 and time.time() - start >= switch_at:
                part = 2
                print(f"[actions] {time.time() - start:.1f}s: switching to push-ups")
                self._reset_pose()
            try:
                if part == 1 or push is None:
                    name, move = part1[moves % len(part1)]
                    move()
                else:
                    push(d)
                    d.wait_all_done()
                moves += 1
            except Exception as e:
                print(f"[actions] dance move failed: {e}")
                moves += 1

        if music:
            try:
                music.music_stop()
            except Exception:
                pass
        if stopped:
            self.stop()
            return False, f"Dance stopped by head touch after {moves} moves."
        self.stand()
        return True, f"Danced for {total} seconds ({moves} moves)."

    # ---------------- beg ----------------
    # Angles copied from SunFounder's hand_shake: 8 numbers = 4 legs x 2 joints.
    # Indices 0-1 = one front leg, 2-3 = the other (mirror image, signs flipped), 4-7 = back legs.
    SIT_POSE = [30, 60, -30, -60, 80, -45, -80, 45]

    def _pose(self, side, upper, lower, lean=False):
        """Sitting pose with one front paw moved. Angles are given for the right paw;
        the left paw uses the same angles mirrored. lean = the back-leg shift hand_shake uses."""
        p = list(self.SIT_POSE)
        if side == "right":
            p[2], p[3] = upper, lower
            if lean:
                p[7] = 38
        else:
            p[0], p[1] = -upper, -lower
            if lean:
                p[5] = -38
        return p

    def _beg_paw(self, side):
        d, sp = self.dog, 80
        d.legs_move([self._pose(side, -20, 65, True)], immediately=False, speed=sp)      # lift
        d.wait_all_done()
        for _ in range(getattr(config, "BEG_WIGGLES", 2)):                               # paw up and down
            d.legs_move([self._pose(side, 10, -25, True), self._pose(side, 10, -35, True)],
                        immediately=False, speed=90)
            d.wait_all_done()
        self._beg_sound()
        d.legs_move([self._pose(side, -40, 30, True)], immediately=False, speed=sp)      # pull back
        d.legs_move([self._pose(side, -30, -40), self._pose(side, -30, -50),
                     self._pose(side, -30, -58), self._pose(side, -30, -60)],             # paw down
                    immediately=False, speed=sp)
        d.wait_all_done()

    def _beg_sound(self):
        try:
            self.dog.speak(getattr(config, "BEG_SOUND", "single_bark_1"),
                           volume=config.BARK_VOLUME)
        except Exception as e:
            print(f"[actions] beg sound failed: {e}")

    def beg(self):
        """Sit, then alternate paws so one front paw always stays on the ground."""
        self.dog.do_action("sit", speed=config.POSE_SPEED)
        self.dog.wait_all_done()
        rounds = getattr(config, "BEG_ROUNDS", 3)
        for i in range(rounds):
            for side in ("right", "left"):
                if self.safety and self.safety.estop:
                    self.stop()
                    return False, f"Begging stopped by head touch after {i} rounds."
                self._beg_paw(side)
        return True, f"Begged for {rounds} rounds."

    def idle(self):
        return True, "No action taken."
