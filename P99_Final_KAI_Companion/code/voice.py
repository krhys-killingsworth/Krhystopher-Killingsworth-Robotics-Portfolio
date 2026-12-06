"""
voice.py — get a command as text.

Two modes (set VOICE_MODE in config.py or KAI_VOICE_MODE env var):
  text : type commands in the terminal — use this for Days 2-5 testing
  mic  : speech_recognition library (pip install SpeechRecognition pyaudio)
"""
import config


def listen():
    """Return the user's command as lowercase text, or None."""
    if config.VOICE_MODE == "mic":
        return _listen_mic()
    return _listen_text()


def _listen_text():
    try:
        text = input("\n🎤 Command (or 'reset' / 'quit'): ").strip()
    except EOFError:
        return "quit"
    return text.lower() or None


_recognizer = None
_mic = None


def _listen_mic():
    global _recognizer, _mic
    import speech_recognition as sr
    if _recognizer is None:
        _recognizer = sr.Recognizer()
        idx = None
        for i, name in enumerate(sr.Microphone.list_microphone_names()):
            if "voicehat" in name.lower():
                idx = i
                break
        print(f"[voice] using mic index {idx}")
        _mic = sr.Microphone(device_index=idx)
        _recognizer.dynamic_energy_threshold = False
        with _mic as source:
            print("[voice] calibrating for background noise...")
            _recognizer.adjust_for_ambient_noise(source, duration=1)
            _recognizer.energy_threshold = max(50, _recognizer.energy_threshold * 0.7)  # quiet mic

    with _mic as source:
        print("\n🎤 Listening...")
        try:
            audio = _recognizer.listen(source, timeout=config.LISTEN_TIMEOUT_SEC,
                                       phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return None
    try:
        text = _recognizer.recognize_google(audio)   # needs internet
        print(f"[voice] heard: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("[voice] couldn't understand")
        return None
    except sr.RequestError as e:
        print(f"[voice] speech service error: {e}")
        return None
