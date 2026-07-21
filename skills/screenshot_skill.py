"""
Screenshot Skill
Handles screenshot-related assistant features.
"""


class ScreenshotSkill:

    def __init__(self, assistant):

        self.assistant = assistant

    def take_screenshot(self):

        result = self.assistant.screenshot.take_screenshot()

        # If the module returned an error
        if isinstance(result, str) and result.startswith("Failed"):

            self.assistant.speak(result)

            return

        self.assistant.speak(
            f"Screenshot saved successfully."
        )

        self.assistant.speak(
            f"Location: {result}"
        )