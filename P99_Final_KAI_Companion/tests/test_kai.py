"""
Tests for K.A.I. Companion that run on any laptop: no robot, no API key, no internet.

    cd P99_Final_KAI_Companion
    pip install pytest
    python -m pytest tests -v

They cover the parts of the design that keep the dog safe:
keyword fallback, LLM reply validation, obstacle hysteresis and the head-touch e-stop.
"""
import os
import sys
import time

# Simulation mode and keyword-only planning, set before the project modules load.
os.environ["KAI_SIM"] = "1"
os.environ["KAI_USE_LLM"] = "0"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code"))

import pytest  # noqa: E402

import config  # noqa: E402
from actions import ActionLibrary  # noqa: E402
from llm_planner import Planner  # noqa: E402
from safety import SafetyMonitor  # noqa: E402

ALLOWED = {"walk_forward", "walk_backward", "turn_left", "turn_right", "sit",
           "stand", "lie_down", "wag_tail", "bark", "none", "dance"}


@pytest.fixture
def planner():
    return Planner(ALLOWED, "")


# ---------------- keyword fallback ----------------
@pytest.mark.parametrize("command, expected", [
    ("sit", "sit"),
    ("come here", "walk_forward"),
    ("turn left", "turn_left"),
    ("good boy", "wag_tail"),
    ("bark", "bark"),
    ("do a backflip", "none"),      # dev log #1: 'back' must not match inside 'backflip'
])
def test_keyword_match(planner, command, expected):
    assert planner.keyword_match(command) == expected


# ---------------- LLM reply validation ----------------
def test_validate_accepts_allowed_actions(planner):
    actions, source, _ = planner._validate('{"actions": ["bark", "sit"], "reason": "combo"}')
    assert actions == ["bark", "sit"] and source == "llm"


@pytest.mark.parametrize("raw", [
    "not json at all",                                         # malformed
    '{"actions": ["backflip"], "reason": "made up"}',          # not in the allowed list
    '{"actions": ["sit", "stand", "bark", "wag_tail"]}',       # more than 3 actions
    '{"actions": []}',                                         # empty
])
def test_validate_rejects_bad_replies(planner, raw):
    assert planner._validate(raw) is None


def test_validate_drops_none_from_combos(planner):
    actions, _, _ = planner._validate('{"actions": ["none", "bark"]}')
    assert actions == ["bark"]


# ---------------- safety layer ----------------
class FakeDog:
    def __init__(self, distance=80.0, touch="N"):
        self.distance = distance
        self.dual_touch = self
        self.touch = touch

    def read_distance(self):
        return self.distance

    def read(self):
        return self.touch


def test_obstacle_hysteresis():
    dog = FakeDog()
    s = SafetyMonitor(dog)
    for d, expected in [(30, False), (19, True), (22, True), (24, True), (26, False), (21, False)]:
        dog.distance = d
        s._check_distance()
        assert s.blocked is expected, f"at {d} cm"


def test_bad_readings_are_ignored():
    dog = FakeDog(distance=15)
    s = SafetyMonitor(dog)
    s._check_distance()
    dog.distance = 0          # below IGNORE_DISTANCE_BELOW: sensor noise
    s._check_distance()
    assert s.blocked and s.distance_cm == 15


def test_head_touch_sets_estop_and_calls_stop():
    stops = []
    s = SafetyMonitor(FakeDog(touch="L"), on_estop=lambda: stops.append(1))
    s._check_touch()
    assert s.estop and stops == [1]
    s.reset_estop()
    assert not s.estop


# ---------------- action library (simulated dog) ----------------
@pytest.fixture
def lib():
    library = ActionLibrary()
    library.safety = SafetyMonitor(FakeDog())
    yield library
    library.close()


def test_unknown_action_refused(lib):
    ok, msg = lib.run("backflip")
    assert not ok and "rejected" in msg


def test_estop_blocks_every_action(lib):
    lib.safety.estop = True
    ok, _ = lib.run("sit")
    assert not ok


def test_forward_blocked_by_obstacle(lib):
    lib.safety.blocked = True
    ok, msg = lib.run("walk_forward")
    assert not ok and "Obstacle" in msg


def test_sit_runs_when_clear(lib):
    ok, _ = lib.run("sit")
    assert ok
