"""
Command Parser
Routes user commands to the correct module.
"""


class CommandParser:

    Screen_shot = {
        "take screen shot" ,
        "get me a screenshot" ,
        "have a screenshot" ,
        "capture screen" ,
        "screenshot" ,
        "save screen" 
    }

    WEBCAM = {
        "take photo",
        "capture photo",
        "take selfie",
        "camera photo" , 
        "get me a pic " ,
        "have a photo " , 
        "have a pic "
    }


    GREETINGS = {
        "hello",
        "hi",
        "hey"
    }

    FAREWELLS = {
        "bye",
        "goodbye"
    }

    THANKS = {
        "thanks",
        "thank you"
    }

    CAPABILITIES = {
        "what can you do",
        "what are your features",
        "what can i ask you"
    }

    IDENTITY = {
        "who are you",
        "what is your name"
    }

    def __init__(self, assistant):

        self.assistant = assistant

    def parse(self, command):

        command = command.lower().strip()

        

        # -------------------
        # Greeting
        # -------------------

        if command in self.GREETINGS:
            self.assistant.skill_manager.hello()

        elif command in self.CAPABILITIES:

            self.assistant.skill_manager.show_capabilities()

        # -------------------
        # Help
        # -------------------

        elif command in self.IDENTITY:

            self.assistant.skill_manager.identity()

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

        elif command == "list memories" :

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

        elif command in self.FAREWELLS:
            self.assistant.skill_manager.goodbye()

        elif command in self.THANKS:
            self.assistant.skill_manager.thanks()

        elif command in ("battery", "battery status"):

            self.assistant.skill_manager.battery()

        elif command in (
            "system info",
            "computer info",
            "os info"
        ):

            self.assistant.skill_manager.system_info()

        elif command in (
            "uptime",
            "system uptime",
            "computer uptime",
            "how long has the computer been on"
        ):

            self.assistant.skill_manager.uptime()

        elif command in (
            "cpu",
            "cpu usage",
            "processor usage"
        ):

            self.assistant.skill_manager.cpu_usage()

        elif command in (
            "ram",
            "ram usage",
            "memory usage"
        ):

            self.assistant.skill_manager.ram_usage()

        elif command in (
            "disk",
            "disk usage",
            "storage",
            "storage usage"
        ):

            self.assistant.skill_manager.disk_usage()

        elif command in self.Screen_shot :

            self.assistant.skill_manager.take_screenshot()

        elif command.startswith("copy "):
            text = command[5:].strip()

            if text:
                self.assistant.skill_manager.copy_to_clipboard(text)
            else:
                self.assistant.speak("Please provide some text to copy.")

            return

        elif command == "clipboard":
            self.assistant.skill_manager.show_clipboard()
            return

        elif command in self.WEBCAM:

            self.assistant.skill_manager.capture_photo()

        else:

            self.assistant.speak("repeat again!")

