"""
Webcam Module
Handles webcam operations.
"""

from pathlib import Path
from datetime import datetime
import cv2


class WebcamModule:
    """
    Provides webcam functionality.
    """

    def __init__(self):

        self.folder = Path("photos")
        self.folder.mkdir(exist_ok=True)

    def capture_photo(self):
        """
        Captures one photo from the default webcam.
        """

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            return "Failed to access webcam."

        success, frame = camera.read()

        if not success:
            camera.release()
            return "Failed to capture photo."

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filename = self.folder / f"photo_{timestamp}.jpg"

        cv2.imwrite(str(filename), frame)

        camera.release()

        return filename