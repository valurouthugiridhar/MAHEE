# MAHEE - Personal AI Assistant
## Project Development Guide

---

# Project Name

MAHEE

---

# Project Vision

MAHEE is a professional, modular, Windows-based personal assistant built entirely in Python.

The goal is not to make just another chatbot.

The goal is to build a complete software system that can eventually become comparable to a lightweight JARVIS.

The project starts as a rule-based assistant and gradually evolves into a fully AI-powered personal assistant.

---

# Final Objectives

By the end of the project, MAHEE should be able to:

✔ Talk with the user

✔ Remember previous conversations

✔ Learn new information

✔ Answer from its own knowledge

✔ Open Windows applications

✔ Control the computer

✔ Perform calculations

✔ Read and write files

✔ Take notes

✔ Manage reminders

✔ Search the Internet

✔ Report weather

✔ Play music

✔ Speak using Text-to-Speech

✔ Listen through the microphone

✔ Maintain conversation history

✔ Integrate with AI models (OpenAI/Ollama)

✔ Be easily expandable through modules

---

# Development Philosophy

This project will NOT be built as one giant Python file.

Instead, it will be built exactly like professional software.

Every module will have one responsibility.

Every version will improve the previous version.

Nothing will be rewritten from scratch.

Everything will be expandable.

---

# Planned Development Versions

v0.1
Project Startup Engine

v0.2
Command Parser

v0.3
Memory System

v0.4
Calculator

v0.5
Windows Application Control

v0.6
Voice Engine

v0.7
Internet Search

v0.8
Weather

v0.9
AI Ready Architecture

v1.0
Complete Rule-Based Assistant

v2.0
OpenAI/Ollama Integration

v3.0
Vision + OCR

v4.0
Automation System

v5.0
JARVIS-Level Assistant

---

# Estimated Project Size

Python Files:
25–40

Estimated Code:
3000–5000+ Lines

Difficulty:
Intermediate → Advanced

Development Time:
Several weeks depending on learning pace

---

# Programming Concepts That Will Be Learned

Python Fundamentals

Functions

Classes

Object-Oriented Programming

Modules

Packages

JSON

File Handling

Logging

Error Handling

Exception Handling

Type Hints

Docstrings

Speech Recognition

Text-to-Speech

API Integration

HTTP Requests

Windows Automation

Software Architecture

Debugging

Testing

Git

GitHub

AI Integration

---

# Project Folder Structure

MAHEE/

│

├── main.py

├── README.md

├── requirements.txt

│

├── core/

├── modules/

├── voice/

├── config/

├── memory/

├── logs/

├── tests/

└── assets/

---

# Purpose of Each Folder

core/

Contains the brain of MAHEE.

Responsible for:

• Assistant

• Memory

• Parser

• Logger

• Utilities

--------------------------------

modules/

Contains independent features.

Examples:

Calculator

Weather

Music

Files

Internet

Apps

--------------------------------

voice/

Everything related to speaking and listening.

--------------------------------

config/

Settings

Configuration files

Application paths

--------------------------------

memory/

Stores

Conversation history

Knowledge

Remembered facts

--------------------------------

logs/

Stores activity logs and errors.

--------------------------------

tests/

Testing every module.

--------------------------------

assets/

Icons

Sounds

Images

Future GUI resources

---

# Development Workflow

User

↓

main.py

↓

Assistant

↓

Parser

↓

Memory Check

↓

Module Execution

↓

Response

↓

Voice/Text Output

↓

Wait for Next Command

---

# Coding Standards

The project follows these principles:

One responsibility per file.

Readable variable names.

Professional architecture.

Proper documentation.

Comments where necessary.

Type hints.

Exception handling.

Logging.

Reusable functions.

No duplicate code.

---

# Environment Setup

Python Version

Python 3.14.6

---

Visual Studio Code

Extensions Installed

Python

Pylance

Python Debugger

Error Lens

GitLens (Optional)

---

Virtual Environment

Created using

python -m venv .venv

Activated using PowerShell

& ".\.venv\Scripts\Activate.ps1"

If blocked

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

---

Libraries

Installed

pyttsx3

SpeechRecognition

requests

wikipedia

colorama

psutil

---

Save Dependencies

pip freeze > requirements.txt

---

# Current Project Status

✔ Python Installed

✔ VS Code Installed

✔ Project Folder Created

✔ Folder Structure Created

✔ Virtual Environment Created

✔ Virtual Environment Activated

✔ Initial Libraries Installed

Project is now ready for coding.

---

# Teaching Method

The project will not be built by copying thousands of lines of code.

Every lesson will include:

1. Theory

2. Objective

3. Code

4. Line-by-Line Explanation

5. Testing

6. Debugging

7. Improvements

Only after understanding one lesson will we move to the next.

---

# Long-Term Goal

The final MAHEE assistant should be:

Professional

Modular

AI Powered

Easy to Maintain

Easy to Expand

Portfolio Quality

Open Source Ready

Industry-Level Architecture

---

# Motto

"Build it once.

Build it correctly.

Understand every line.

Keep improving forever."
