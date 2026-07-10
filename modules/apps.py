"""
Applications Module
Launches Windows applications.
"""

import subprocess


class AppLauncher:

    def __init__(self):
        pass

    def open_app(self, app):

        app = app.lower().strip()

        apps = {

            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",

            "notepad": "notepad.exe",

            "calculator": "calc.exe",

            "paint": "mspaint.exe",

            "cmd": "cmd.exe",

            "vscode": r"C:\Users\hp\AppData\Local\Programs\Microsoft VS Code\Code.exe"

        }

        if app in apps:

            try:

                subprocess.Popen(apps[app])

                return f"Opening {app}..."

            except Exception as e:

                return str(e)

        return "Application not found."