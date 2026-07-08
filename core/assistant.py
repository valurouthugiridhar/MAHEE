"""
Core Assistant Module
"""

from datetime import datetime
from modules.calculator import Calculator
from modules.memory import Memory

class MAHEEAssistant:
    """
    Main Assistant class.

    Responsible for:
    - Starting MAHEE
    - Greeting the user
    - Receiving commands
    - Handling simple built-in commands
    """

    def __init__(self):

        self.name = "MAHEE"
        self.version = "0.1 Alpha"
        self.running = True
        self.calculator = Calculator()
        self.memory = Memory()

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

    def process_command(self, command):

        command = command.lower().strip()

        if command == "hello":

            print("Hello!")

        elif command == "help":

            self.help()

        elif command == "time":

            current_time = datetime.now().strftime("%I:%M:%S %p")
            print(current_time)

        elif command == "date":

            today = datetime.now().strftime("%d-%m-%Y")
            print(today)

        elif command.startswith("calculate"):

            expression = command.replace("calculate", "").strip()

            result = self.calculator.calculate(expression)

            print(result)

        elif command == "exit":

            print("Shutting down MAHEE...")
            self.running = False
        elif command.startswith("remember"):

            text = command.replace("remember", "", 1).strip()

            if "=" in text:

                key, value = text.split("=", 1)

                response = self.memory.remember(
                    key.strip(),
                    value.strip()
                )

                print(response)

            else:

                print("Use this format:")
                print("remember key = value")

        elif command.startswith("recall"):

            key = command.replace("recall", "", 1).strip()

            value = self.memory.recall(key)

            if value:

                print(f"{key} = {value}")

            else:

                print("I don't know that yet.")        
        else:

            print("Sorry, I don't understand that command.")

    def start(self):

        self.startup_banner()

        self.greet()

        while self.running:

            command = input("You : ")

            self.process_command(command)