"""
Assistant Skill for MAHEE
"""

from datetime import datetime


class AssistantSkill:

    FEATURES = [
        "Tell the current time",
        "Tell today's date",
        "Perform calculations",
        "Remember information",
        "Recall saved memories",
        "Forget memories",
        "List all memories",
        "Open applications",
        "Have basic conversations"
    ]

    def show_capabilities(self):
        response = "I can currently:\n\n"
        for feature in self.FEATURES:
            response += f"• {feature}\n"

        self.assistant.speak(response)

    def identity(self):
        """Introduce MAHEE."""
        self.assistant.speak(
            "I am MAHEE, your personal AI assistant."
        )

        self.assistant.speak(
            "I was built in Python with a modular architecture to help with productivity, learning, and automation."
        )

    def __init__(self, assistant):
        self.assistant = assistant

    def hello(self):
        self.assistant.speak("Hello!")

    def show_time(self):
        current_time = datetime.now().strftime("%I:%M:%S %p")
        self.assistant.speak(current_time)

    def show_date(self):
        today = datetime.now().strftime("%d-%m-%Y")
        self.assistant.speak(today)

    def goodbye(self):
        self.assistant.speak("Goodbye! Have a great day.")

    def thanks(self):
        self.assistant.speak("You're welcome!")

    def help(self):

        commands = [
            "Available Commands",
            "Hello",
            "Help",
            "Time",
            "Date",
            "Calculate",
            "Remember",
            "Recall",
            "Open",
            "Exit"
        ]

        for command in commands:
            self.assistant.speak(command)