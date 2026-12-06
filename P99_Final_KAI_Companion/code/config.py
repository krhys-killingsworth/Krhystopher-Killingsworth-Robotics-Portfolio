"""
config.py — K.A.I. Companion settings
All tunable numbers live here so you can adjust behavior without touching logic.
"""
import os

# ---- Safety ----
OBSTACLE_STOP_CM = 20        # block forward motion when closer than this
OBSTACLE_CLEAR_CM = 25       # only count the path as clear again past this (hysteresis)
SAFETY_POLL_SEC = 0.05       # how often the safety thread reads the ultrasonic sensor
IGNORE_DISTANCE_BELOW = 2    # ultrasonic readings below this are treated as sensor noise

# ---- Motion ----
DEFAULT_SPEED = 90           # 0-100, passed to Pidog.do_action
WALK_SPEED = 100             # walking and turning speed (0-100)
POSE_SPEED = 80              # sit / stand / lie speed (lower = smoother)
STEPS_PER_CHECK = 2          # steps taken between safety checks (more = smoother, less cautious)
BARK_VOLUME = 100            # 0-100
WALK_STEPS = 2               # steps per "walk forward/back" command
TURN_STEPS = 4               # steps per "turn" command

# ---- Routines (push-ups, dance, begging) ----
# actions.py reads these with getattr(); the values below are the defaults it already used.
PUSHUP_REPS = 10             # push-ups in the workout, with a bark after each one
DANCE_SPEED = 60             # speed of the dance moves (0-100)
DANCE_SWITCH_SECONDS = 14    # when the dance switches from head shakes/tail wags to push-ups
DANCE_SECONDS = 60           # total dance length
DANCE_PAUSE = 0.4            # pause after resetting to a standing pose
DANCE_SONG = ""              # file in songs/ (blank = first .mp3/.wav found there)
MUSIC_VOLUME = 100           # 0-100
BEG_ROUNDS = 3               # rounds of begging (right paw, then left paw)
BEG_WIGGLES = 2              # paw wiggles per lift
BEG_SOUND = "single_bark_1"  # sound played while begging

# ---- Voice ----
# "text" = type commands in the terminal (best for testing)
# "mic"  = speech_recognition with a USB mic / PiDog mic
VOICE_MODE = os.getenv("KAI_VOICE_MODE", "text")
LISTEN_TIMEOUT_SEC = 6

# ---- LLM ----
USE_LLM = os.getenv("KAI_USE_LLM", "1") == "1"   # set KAI_USE_LLM=0 to run keyword-only
LLM_MODEL = os.getenv("KAI_LLM_MODEL", "gpt-4o-mini")
LLM_TIMEOUT_SEC = 10
# API key is read from the OPENAI_API_KEY environment variable — never hard-code it.

# ---- Simulation ----
# KAI_SIM=1 runs without the robot (prints actions instead of moving servos)
SIMULATE = os.getenv("KAI_SIM", "0") == "1"
