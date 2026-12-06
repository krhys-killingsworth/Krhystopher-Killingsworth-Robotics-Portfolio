"""
test_hardware.py — Day 1 checklist. Run on the robot: sudo python3 test_hardware.py
Tests each piece separately so you know what works before building on it.
"""
import time
from pidog import Pidog

dog = Pidog()
results = {}


def check(name, fn):
    print(f"\n=== {name} ===")
    try:
        fn()
        ok = input("Did it work? (y/n): ").strip().lower() == "y"
    except Exception as e:
        print(f"ERROR: {e}")
        ok = False
    results[name] = "PASS" if ok else "FAIL"


def motion():
    for a in ["stand", "sit", "stand"]:
        print("action:", a)
        dog.do_action(a, speed=80)
        dog.wait_all_done()
    dog.do_action("forward", step_count=2, speed=80); dog.wait_all_done()
    dog.do_action("turn_left", step_count=2, speed=80); dog.wait_all_done()
    dog.do_action("wag_tail", step_count=5, speed=100); dog.wait_all_done()


def ultrasonic():
    print("Move your hand toward and away from the 'eyes' for 5 seconds...")
    end = time.time() + 5
    while time.time() < end:
        print(f"  distance: {dog.read_distance():.1f} cm")
        time.sleep(0.3)


def touch():
    print("Touch the head sensor within 8 seconds...")
    end = time.time() + 8
    while time.time() < end:
        v = dog.dual_touch.read()
        if v != "N":
            print("  touched:", v)
            return
        time.sleep(0.05)
    print("  no touch detected")


def speaker():
    dog.speak("single_bark_1", volume=80)
    time.sleep(1)


def lights():
    dog.rgb_strip.set_mode("breath", "cyan", bps=1)
    time.sleep(2)
    dog.rgb_strip.set_mode("boom", "red", bps=2)
    time.sleep(2)


def microphone():
    import speech_recognition as sr
    r = sr.Recognizer()
    with sr.Microphone() as src:
        r.adjust_for_ambient_noise(src, duration=1)
        print("Say something...")
        audio = r.listen(src, timeout=6, phrase_time_limit=4)
    print("  heard:", r.recognize_google(audio))


try:
    for name, fn in [("Motion", motion), ("Ultrasonic", ultrasonic), ("Touch", touch),
                     ("Speaker", speaker), ("RGB lights", lights), ("Microphone/STT", microphone)]:
        check(name, fn)
finally:
    dog.close()
    print("\n===== RESULTS =====")
    for k, v in results.items():
        print(f"{k:18} {v}")
