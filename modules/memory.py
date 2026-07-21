"""
Memory Module
Stores and retrieves information permanently.
"""

import json
from pathlib import Path


class Memory:

    def __init__(self):

        self.file = Path("memory") / "memory.json"

        # Create the file if it doesn't exist
        if not Path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump({}, f, indent=4)

    def load(self):
        try:
            with open(self.file, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}

    def save(self, data):

        with open(self.file, "w") as f:
            json.dump(data, f, indent=4)

    def remember(self, key, value):

        data = self.load()

        data[key] = value

        self.save(data)

        return "I'll remember that."

        



    def recall(self, key):

        data = self.load()

        return data.get(key)

    def forget(self, key):

        data = self.load()

        if key in data:

            del data[key]

            self.save(data)

            return f"I forgot '{key}'."

        return "I don't know that."


    def list_all(self):

        data = self.load()

        return data