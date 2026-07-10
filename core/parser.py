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
            self.assistant.skill_manager.hello()

        # -------------------
        # Help
        # -------------------

        elif command == "help":

            self.assistant.skill_manager.help()

        # -------------------
        # Time
        # -------------------

        elif command == "time":

            self.assistant.skill_manager.show_time()

        # -------------------
        # Date
        # -------------------

        elif command == "date":

            self.assistant.skill_manager.show_date()

        # -------------------
        # Calculator
        # -------------------

        elif command.startswith("calculate"):

            expression = command.replace("calculate", "").strip()

            self.assistant.speak(
                self.assistant.calculator.calculate(expression)
            )

        # -------------------
        # Memory
        # -------------------

        elif command.startswith("remember"):

            text = command.replace("remember", "", 1).strip()

            if "=" in text:

                key, value = text.split("=", 1)

                self.assistant.speak(
                    self.assistant.memory.remember(
                        key.strip(),
                        value.strip()
                    )
                )

            else:

                self.assistant.speak("Use: remember key = value")

        # -------------------
        # Recall
        # -------------------

        elif command.startswith("recall"):

            key = command.replace("recall", "", 1).strip()

            value = self.assistant.memory.recall(key)

            if value:

                self.assistant.speak(f"{key} = {value}")

            else:

                self.assistant.speak("I don't know that yet.")

                # -------------------
        # Forget
        # -------------------

        elif command.startswith("forget"):

            key = command.replace("forget", "", 1).strip()

            self.assistant.speak(

                self.assistant.memory.forget(key)

            )

                # -------------------
        # List Memories
        # -------------------

        elif command == "list memories":

            memories = self.assistant.memory.list_all()

            if memories:

                for key, value in memories.items():

                    self.assistant.speak(f"{key} = {value}")

            else:

                self.assistant.speak("Memory is empty.")
                
        elif command.startswith("open"):

            app = command.replace("open", "", 1).strip()

            self.assistant.speak(
                self.assistant.apps.open_app(app)
            )
        # -------------------
        # Exit
        # -------------------

        elif command == "exit":

            self.assistant.speak("Shutting down MAHEE...")

            self.assistant.running = False

        else:

            self.assistant.speak("Sorry, I don't understand.")