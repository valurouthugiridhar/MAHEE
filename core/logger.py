"""
Logger Module
Handles all logging for MAHEE.
"""

from datetime import datetime


class Logger:

    def __init__(self):

        self.log_file = "logs/conversation.log"

    def write(self, speaker, message):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.log_file, "a", encoding="utf-8") as file:

            file.write(
                f"[{timestamp}] {speaker}: {message}\n"
            )