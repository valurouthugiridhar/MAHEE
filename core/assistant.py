"""
Core Assistant Module
"""

from datetime import datetime
from modules.calculator import Calculator
from modules.memory import Memory
from core.parser import CommandParser
from core.logger import Logger
from modules.apps import AppLauncher
from voice.speaker import Speaker
from core.skill_manager import SkillManager
from modules.system import SystemModule
from modules.screenshot import ScreenshotModule
from modules.clipboard import ClipboardModule
from modules.webcam import WebcamModule

class MAHEEAssistant:
    """
    Main Assistant class.

    Responsible for:
    - Starting MAHEE
    - Greeting the user
    - Receiving commands
    - Handling simple built-in commands
    """
    def speak(self, message):

        print(f"MAHEE : {message}")

        self.logger.write("MAHEE", message)
        self.speaker.speak(message)


    def __init__(self):

        self.name = "MAHEE"
        self.version = "0.7 Alpha"
        self.running = True
        self.calculator = Calculator()
        self.memory = Memory()
        self.parser = CommandParser(self)
        self.logger = Logger()
        self.apps = AppLauncher()
        self.speaker = Speaker()
        self.skill_manager = SkillManager(self)
        self.system = SystemModule()
        self.screenshot = ScreenshotModule()
        self.clipboard = ClipboardModule()
        self.webcam = WebcamModule()
        

    def startup_banner(self):

        print("=" * 60)
        print(f"{self.name} Personal Assistant")
        print(f"Version : {self.version}")
        print("=" * 60)

    def greet(self):

        hour = datetime.now().hour

        if hour < 12:
            greeting = "Good Morning"

        elif hour < 18:
            greeting = "Good Afternoon"

        else:
            greeting = "Good Evening"

        self.speak(f"\n{greeting}!")
        self.speak("I am MAHEE.")
        self.speak("How can I help you today?\n")



    def process_command(self, command):

        self.parser.parse(command)

    def start(self):

        self.startup_banner()

        self.greet()

        while self.running:

            command = input("You : ")
            self.logger.write("USER", command)

            self.process_command(command)