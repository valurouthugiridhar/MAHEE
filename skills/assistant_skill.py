"""
Greeting Skill for MAHEE
"""
from datetime import datetime
from skills.greeting_skill import GreetingSkill

class GreetingSkill:

    def __init__(self, assistant):
        self.assistant = assistant
        self.greeting = GreetingSkill(assistant)

    def hello(self):
        self.greeting.hello()