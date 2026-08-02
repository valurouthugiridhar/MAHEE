class ClipboardSkill:

    def __init__(self, assistant):
        self.assistant = assistant

    def copy(self, text):
        self.assistant.clipboard.copy_text(text)
        self.assistant.speak("Copied to clipboard.")

    def clipboard(self):
        text = self.assistant.clipboard.get_text()

        if text.strip():
            self.assistant.speak(text)
        else:
            self.assistant.speak("Clipboard is empty.")