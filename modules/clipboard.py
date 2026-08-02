"""
Clipboard Module
Handles clipboard operations.
"""

import pyperclip


class ClipboardModule:
    """
    Provides clipboard functionality.
    """

    @staticmethod
    def copy_text(text: str):
        """
        Copies text to the system clipboard.
        """
        pyperclip.copy(text)

    @staticmethod
    def get_text() -> str:
        """
        Returns the current clipboard text.
        """
        return pyperclip.paste()