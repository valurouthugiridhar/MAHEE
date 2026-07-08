"""
Core Assistant Module
"""

from datetime import datetime
from modules.calculator import Calculator
from modules.memory import Memory
from core.parser import CommandParser
from core.logger import Logger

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

        
    def __init__(self):

        self.name = "MAHEE"
        self.version = "0.1 Alpha"
        self.running = True
        self.calculator = Calculator()
        self.memory = Memory()
        self.parser = CommandParser(self)
        self.logger = Logger()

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

        print(f"\n{greeting}!")
        print("I am MAHEE.")
        print("How can I help you today?\n")

    def help(self):

        print("\nAvailable Commands")
        print("--------------------------")
        print("hello")
        print("help")
        print("time")
        print("date")
        print("exit")
        print()

    def show_time(self):

        current_time = datetime.now().strftime("%I:%M:%S %p")

        print(current_time)


    def show_date(self):

        today = datetime.now().strftime("%d-%m-%Y")

        print(today)

    def process_command(self, command):

        self.parser.parse(command)

    def start(self):

        self.startup_banner()

        self.greet()

        while self.running:

            command = input("You : ")
            self.logger.write("USER", command)

            self.process_command(command)