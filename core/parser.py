"""
Command Parser
Routes user commands to the correct module.
"""


class CommandParser:

    def __init__(self, assistant):

        self.assistant = assistant

    def parse(self, command):

        command = command.lower().strip()

        # -------------------
        # Greeting
        # -------------------

        if command == "hello":

            print("Hello!")

        # -------------------
        # Help
        # -------------------

        elif command == "help":

            self.assistant.help()

        # -------------------
        # Time
        # -------------------

        elif command == "time":

            self.assistant.show_time()

        # -------------------
        # Date
        # -------------------

        elif command == "date":

            self.assistant.show_date()

        # -------------------
        # Calculator
        # -------------------

        elif command.startswith("calculate"):

            expression = command.replace("calculate", "").strip()

            print(
                self.assistant.calculator.calculate(expression)
            )

        # -------------------
        # Memory
        # -------------------

        elif command.startswith("remember"):

            text = command.replace("remember", "", 1).strip()

            if "=" in text:

                key, value = text.split("=", 1)

                print(
                    self.assistant.memory.remember(
                        key.strip(),
                        value.strip()
                    )
                )

            else:

                print("Use: remember key = value")

        # -------------------
        # Recall
        # -------------------

        elif command.startswith("recall"):

            key = command.replace("recall", "", 1).strip()

            value = self.assistant.memory.recall(key)

            if value:

                print(f"{key} = {value}")

            else:

                print("I don't know that yet.")

        # -------------------
        # Exit
        # -------------------

        elif command == "exit":

            print("Shutting down MAHEE...")

            self.assistant.running = False

        else:

            print("Sorry, I don't understand.")