import sys
from pathlib import Path
import mss

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.screenshot import ScreenshotModule


screenshot = ScreenshotModule()

result = screenshot.take_screenshot()

print(result)