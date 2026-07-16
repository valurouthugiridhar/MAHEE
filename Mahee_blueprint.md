# MAHEE - Project Blueprint & Development History

---

# Project Name

**MAHEE - Personal AI Assistant**

---

# Project Objective

MAHEE is a desktop-based AI Personal Assistant built completely in Python.

The objective of this project is **not only to build an AI assistant**, but also to learn professional software engineering while building it.

Instead of copying code from tutorials, every feature is designed from scratch while understanding the reasoning behind the architecture.

The final vision is to create a fully capable desktop assistant similar to JARVIS that can:

* Talk with the user
* Remember information permanently
* Open and control applications
* Understand voice commands
* Use AI models
* Control the operating system
* Access the internet
* Understand images
* Perform automation tasks
* Become a complete productivity assistant

---

# Development Philosophy

During development, several principles were established.

## 1. Learn Python while Building

Instead of learning Python separately and then building MAHEE, both happen together.

Every new feature introduces one or more Python concepts.

Example:

* Classes
* Objects
* Functions
* Modules
* Dictionaries
* JSON
* OOP
* Software Architecture

---

## 2. Build Like a Professional Software Engineer

The goal is not simply making the program work.

The goal is writing software that is:

* Clean
* Maintainable
* Expandable
* Reusable
* Well-structured

---

## 3. Small Steps

Every feature is developed individually.

Each module is tested before moving to the next one.

No unnecessary code is added.

---

# Project Folder Structure

The project currently follows this structure.

```text
MAHEE/

│
├── assets/
│
├── config/
│
├── core/
│   ├── assistant.py
│   ├── parser.py
│   ├── logger.py
│   └── skill_manager.py
│
├── modules/
│   ├── calculator.py
│   ├── memory.py
│   └── apps.py
│
├── voice/
│   └── speaker.py
│
├── memory/
│   └── memory.json
│
├── logs/
│
├── tests/
│
├── main.py
│
└── README.md
```

---

# Architecture

The project currently follows this architecture.

```text
User
    │
    ▼
MAHEEAssistant
    │
    ▼
Command Parser
    │
    ▼
Skill Manager
    │
    ├── Calculator Module
    ├── Memory Module
    ├── App Launcher
    └── Assistant Functions
    │
    ▼
assistant.speak()
    │
    ▼
Voice Output + Logger
```

---

# Development Journey

---

## Step 1

Created project structure.

Created folders for:

* core
* modules
* voice
* memory
* logs
* assets
* tests

---

## Step 2

Created

main.py

Program entry point.

Responsibilities:

* Start assistant
* Create assistant object
* Run program

---

## Step 3

Created

MAHEEAssistant

Responsibilities:

* Startup
* Greeting
* Main loop
* Receive commands
* Speak responses

---

## Step 4

Created startup banner.

Displays:

* Assistant name
* Version
* Greeting

Example

```
MAHEE Personal Assistant
Version 0.5 Alpha
```

---

## Step 5

Implemented

Greeting System

Features:

* Good Morning
* Good Afternoon
* Good Evening

Based on current system time.

---

## Step 6

Created

Command Parser

Responsibilities:

Receive user input.

Identify command.

Route command to correct module.

Parser never performs business logic.

It only decides where commands should go.

---

## Step 7

Created

Logger

Stores conversation logs.

Example

```
USER : hello

MAHEE : Hello!
```

---

## Step 8

Integrated

Voice Engine

Using

pyttsx3

Major debugging performed.

Problems solved:

* Engine initialization
* Missing speak()
* Engine speaking only once
* Multiple speech issues
* Voice synchronization

Now voice works reliably.

---

## Step 9

Unified Output System

Created

assistant.speak()

Every response now goes through one function.

Benefits:

* Print
* Log
* Voice

All handled together.

---

## Step 10

Calculator Module

Created calculator.py

Supports:

```
calculate 24*53
```

Returns calculated answer.

---

## Step 11

Memory System Version 1

Created:

memory.json

Created methods:

* remember()
* recall()

Stores information permanently.

Example:

```
remember name = Tony
```

Later

```
recall name
```

Returns

```
Tony
```

---

## Step 12

Persistent JSON Memory

Implemented:

load()

save()

Memory survives program restart.

---

## Step 13

App Launcher

Created:

modules/apps.py

Supports

* Chrome
* Calculator
* Paint
* Notepad
* CMD
* VS Code

Command

```
open chrome
```

Launches Chrome.

---

## Step 14

Voice Debugging

Solved several pyttsx3 issues including:

* Engine creation
* Missing engine object
* Multiple speak calls
* Voice stopping after first command
* Attribute errors

Final implementation became stable.

---

## Step 15

Introduced

Skill Manager

Purpose

Separate assistant logic from parser.

Parser now delegates work.

Skill Manager handles assistant actions.

---

## Step 16

Architecture Discussions

Several architectures were explored.

Including:

GreetingSkill

AssistantSkill

Domain-based Skills

Eventually decided to postpone multiple skill classes.

Current decision:

Keep SkillManager simple until project becomes larger.

---

## Step 17

Memory Version 2

Added

forget()

list_all()

Current memory supports:

Create

Read

Update

Delete

(CRUD)

Commands:

```
remember

recall

forget

list memories
```

---

## Step 18

Python Learning

Throughout development the following concepts were learned:

Variables

Functions

Classes

Objects

Methods

Modules

Imports

OOP

JSON

Dictionaries

Dictionary loops

File Handling

Software Architecture

Responsibility Separation

---

## Step 19

Improved App Launcher Design

Moved

Application dictionary

from local variable

to

self.apps

Introduced idea of

Object-owned data.

Prepared module for future expansion.

---

## Step 20

Future Folder Support

Designed architecture for opening:

* Desktop
* Downloads
* Documents
* Pictures
* Music
* Videos

---

## Step 21

Professional Development Principles

Established several permanent rules.

### Rule 1

One class = One responsibility.

---

### Rule 2

One function = One responsibility.

---

### Rule 3

Modules return data.

Assistant decides how to display it.

---

### Rule 4

Parser routes.

Parser should never perform business logic.

---

### Rule 5

All user output goes through

assistant.speak()

---

### Rule 6

Refactor only when necessary.

Avoid premature abstraction.

---

## Current Features

MAHEE currently supports:

* Greeting
* Help
* Time
* Date
* Calculator
* Memory
* Recall
* Forget
* List memories
* Open applications
* Voice output
* Logging
* Persistent memory
* Exit

---

# Current Version

Version

0.5 Alpha

---

# Technologies Used

Python

pyttsx3

JSON

subprocess

os

datetime

Object-Oriented Programming

---

# Software Engineering Concepts Learned

* Clean Architecture
* Layered Design
* Modular Programming
* Separation of Concerns
* OOP
* Dictionaries
* JSON Storage
* CRUD Operations
* Incremental Development
* Professional Project Structure

---

# Roadmap

## Version 0.6

Conversation Layer

* Hi
* Hey
* Hello
* Bye
* Thanks
* Who are you
* How are you

---

## Version 0.7

System Layer

* Open folders
* Close applications
* Screenshot
* Battery
* Volume
* Brightness

---

## Version 0.8

Voice Recognition

* Speech-to-text
* Wake word
* Continuous listening

---

## Version 0.9

AI Integration

* LLM support
* Internet access
* Natural conversations

---

## Version 1.0

Stable Desktop Personal Assistant

Features include:

* Voice
* Memory
* AI
* System Control
* Internet
* Automation
* Vision (planned)

---

# Long-Term Vision

The ultimate goal is to transform MAHEE into a true desktop AI assistant similar to JARVIS.

Future capabilities include:

* Local AI + Cloud AI hybrid
* Computer vision
* File understanding
* Email automation
* PDF reading
* Smart scheduling
* Personal knowledge base
* Plugin system
* Smart home integration
* Cross-platform support
* Self-improving architecture

---

# Final Principle

This project is not just about building an assistant.

It is a complete journey to become a professional Python developer and software engineer by designing, implementing, testing, and continuously improving a real-world application from the ground up.
