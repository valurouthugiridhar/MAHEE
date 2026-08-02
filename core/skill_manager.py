from skills.assistant_skill import AssistantSkill
"""
System Skill
Handles system-related assistant features.
"""


from skills.system_skill import SystemSkill
from skills.screenshot_skill import ScreenshotSkill
from skills.clipboard_skill import ClipboardSkill
from skills.webcam_skill import WebcamSkill


class SkillManager:

    def __init__(self, assistant):

        self.assistant = assistant
        self.screenshot_skill = ScreenshotSkill(assistant)
        self.assistant_skill = AssistantSkill(assistant)
        self.system_skill = SystemSkill(assistant)
        self.clipboard_skill = ClipboardSkill(assistant)
        self.webcam_skill = WebcamSkill(assistant)

    def hello(self):
        self.assistant_skill.hello()

    def show_time(self):
        self.assistant_skill.show_time()

    def show_date(self):
        self.assistant_skill.show_date()

    def goodbye(self):
        self.assistant_skill.goodbye()

    def thanks(self):
        self.assistant_skill.thanks()

    def take_screenshot(self):
        self.screenshot_skill.take_screenshot()
        
    def show_capabilities(self):
        self.assistant_skill.show_capabilities()

    def help(self):
        self.show_capabilities()

    def identity(self):
        self.assistant_skill.identity()

    def battery(self):
        self.system_skill.battery()

    def system_info(self):
        self.system_skill.system_info()

    def cpu_usage(self):
        self.system_skill.cpu_usage()

    def ram_usage(self):
        self.system_skill.ram_usage()

    def disk_usage(self):
        self.system_skill.disk_usage()

    def uptime(self):
        self.system_skill.uptime()

    def copy_to_clipboard(self, text):
        self.clipboard_skill.copy(text)

    def show_clipboard(self):
        self.clipboard_skill.clipboard()

    def capture_photo(self):
        self.webcam_skill.capture_photo()