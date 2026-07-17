"""
System Skill
Handles system-related assistant features.
"""


class SystemSkill:

    def __init__(self, assistant):

        self.assistant = assistant

    def cpu_usage(self):

        usage = self.assistant.system.get_cpu_usage()

        self.assistant.speak(
            f"CPU usage is {usage}%."
        )

    def ram_usage(self):

        usage = self.assistant.system.get_ram_usage()

        self.assistant.speak(
            f"RAM usage is {usage}%."
        )


    def disk_usage(self):

        usage = self.assistant.system.get_disk_usage()

        self.assistant.speak(
            f"Disk usage is {usage}%."
        )

    def uptime(self):

        uptime = self.assistant.system.get_uptime()

        days = uptime.days

        hours = uptime.seconds // 3600

        minutes = (uptime.seconds % 3600) // 60

        self.assistant.speak(

            f"Your computer has been running for "
            f"{days} days, "
            f"{hours} hours and "
            f"{minutes} minutes."

        )

    def system_info(self):

        info = self.assistant.system.get_system_info()

        self.assistant.speak("System Information")

        self.assistant.speak(f"Operating System : {info['os']}")
        self.assistant.speak(f"OS Release : {info['release']}")
        self.assistant.speak(f"OS Version : {info['version']}")
        self.assistant.speak(f"Machine : {info['machine']}")
        self.assistant.speak(f"Processor : {info['processor']}")
        self.assistant.speak(f"Python Version : {info['python']}")
        self.assistant.speak(f"Computer Name : {info['hostname']}")

    def battery(self):

        battery = self.assistant.system.get_battery_status()

        if battery is None:

            self.assistant.speak(
                "No battery was detected."
            )

            return

        status = "charging" if battery["charging"] else "not charging"

        self.assistant.speak(
            f"Battery is at {battery['percent']}% and is {status}."
        )