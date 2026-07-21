"""
Screenshot Module
Captures screenshots of the desktop.
"""

from pathlib import Path
from datetime import datetime
from mss import mss


class ScreenshotModule:
    """
    Handles screenshot capture operations.
    """

    def __init__(self):

        self.folder = Path("screenshots")

        self.folder.mkdir(exist_ok=True)

    def take_screenshot(self):
        """
        Captures the current screen and saves it
        with a timestamped filename.
        """

        try:

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            filename = self.folder / f"screenshot_{timestamp}.png"

            with mss() as sct:

                sct.shot(output=str(filename))

            return filename

        except Exception as e:

            return f"Failed to take screenshot: {e}"