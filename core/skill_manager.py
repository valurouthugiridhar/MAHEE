"""
Skill Manager for MAHEE
"""
from datetime import datetime

class SkillManager:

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

    def help(self):
        commands = [
            "Available commands",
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