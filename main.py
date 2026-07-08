"""
==========================================
MAHEE Personal AI Assistant
Version : 0.1 Alpha
Author  : Tony Stark
==========================================
"""

from core.assistant import MAHEEAssistant

 
def main():
    """
    Entry point of the program.
    Creates and starts the assistant.
    """

    assistant = MAHEEAssistant()
    assistant.start()


if __name__ == "__main__":
    main()


