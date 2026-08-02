"""
Webcam Skill
Handles webcam-related assistant features.
"""


class WebcamSkill:

    def __init__(self, assistant):
        self.assistant = assistant

    def capture_photo(self):

        result = self.assistant.webcam.capture_photo()

        if isinstance(result, str) and result.startswith("Failed"):

            self.assistant.speak(result)
            return

        self.assistant.speak("Photo captured successfully.")

        self.assistant.speak(
            f"Location: {result}"
        )