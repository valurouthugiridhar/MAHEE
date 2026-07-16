from skills.assistant_skill import AssistantSkill


class SkillManager:

    def __init__(self, assistant):

        self.assistant = assistant

        self.assistant_skill = AssistantSkill(assistant)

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

    def show_capabilities(self):
        self.assistant_skill.show_capabilities()

    def help(self):
        self.show_capabilities()

    def identity(self):
        self.assistant_skill.identity()