"""
MAHEE Personal AI Assistant

Application entry point.

Author: Giridhar
Version: 0.7 Alpha
"""

from core.assistant import MAHEEAssistant


def main():
    """
    Entry point of the application.
    Creates and starts the assistant.
    """
    assistant = MAHEEAssistant()
    assistant.start()


if __name__ == "__main__":
    main()