import pyttsx3
import threading

engine = pyttsx3.init()
speech_lock = threading.Lock()

def speak(text):
    with speech_lock:
        try:
            engine.stop()
            engine.say(text)
            engine.runAndWait()
        except RuntimeError:
            pass

def speak_async(text):
    threading.Thread(
        target=speak,
        args=(text,),
        daemon=True
    ).start()