"""
Applications Module
Launches Windows applications.
"""
from pathlib import Path
import subprocess
import os

class AppLauncher:

    def __init__(self):

        self.apps = {

            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",

            "notepad": "notepad.exe",

            "calculator": "calc.exe",

            "paint": "mspaint.exe",

            "cmd": "cmd.exe",

            "vscode": r"C:\Users\hp\AppData\Local\Programs\Microsoft VS Code\Code.exe"

        }

        self.folders = {

            "desktop": Path.home() / "Desktop",

            "downloads": Path.home() / "Downloads",

            "documents": Path.home() / "Documents",

            "pictures": Path.home() / "Pictures",

            "music": Path.home() / "Music",

            "videos": Path.home() / "Videos"

        }

    def open_app(self, app):

        app = app.lower().strip()

        if app in self.apps:

            try:

                subprocess.Popen(self.apps[app])

                return f"Opening {app}..."

            except Exception as e:

                return f"Failed to open {app}: {e}"

        

        if app in self.folders:

            try:

                os.startfile(self.folders[app])

                return f"Opening {app}..."

            except Exception as e:

                return f"Failed to open {app}: {e}"

        return f"I don't know how to open '{app}'."