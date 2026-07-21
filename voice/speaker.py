"""
Voice Engine for MAHEE
"""

import pyttsx3


class Speaker:

    def __init__(self):
        print("[VOICE] Initializing engine...")
        

    def speak(self, text):
        try:
            engine = pyttsx3.init()

            engine.setProperty("rate", 175)
            engine.setProperty("volume", 1.0)
            

            engine.say(text)
            engine.runAndWait()
            engine.stop()

        except Exception as e:
            print("[VOICE ERROR]", e)