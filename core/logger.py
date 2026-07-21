"""
Logger Module
Handles all logging for MAHEE.
"""

from datetime import datetime


class Logger:

    def __init__(self):

        from pathlib import Path

        self.log_file = Path("logs") / "conversation.log"

        self.log_file.parent.mkdir(exist_ok=True)

    def write(self, speaker, message):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.log_file, "a", encoding="utf-8") as file:

            file.write(
                f"[{timestamp}] {speaker}: {message}\n"
            )