# System 32 - Legacy Desktop Environment Simulator

## Overview
System 32 is a text-based desktop environment simulator inspired by early 2000s operating systems. This legacy version is intentionally written as monolithic "spaghetti code" to provide students with a realistic refactoring challenge.

## How to Run
```bash
cd legacy
python3 system32.py
```

## Features
- **Desktop Interface**: ASCII-based desktop with icons and taskbar
- **Applications**:
  - Calculator: Basic arithmetic operations
  - Notepad: Simple text editor with save/load functionality
  - Paint: ASCII art editor with drawing tools
  - Solitaire: Simplified card game
- **File System**: Simulated directory structure with file browsing
- **System Utilities**:
  - Software installation simulator
  - Virus scanner with random detection
  - Disk cleanup utility
  - System information display
- **Settings**: Username changes, time adjustment, system configuration

## Game Mechanics
- **System Health**: Decreases randomly or from "virus" installations
- **Virus Detection**: Some software installations may contain "malware"
- **File Management**: Create, save, and load text files and artwork
- **Time System**: Simulated system clock that can be adjusted

## Controls
- Use number keys (0-9) to navigate menus
- Follow on-screen prompts for application-specific controls
- Type 'exit' or use menu options to close applications
- Use Ctrl+C for emergency shutdown

## Educational Purpose
⚠️ **WARNING**: This code contains intentional bad practices including:
- Global variables everywhere
- Poor function organization
- Mixed responsibilities
- Dangerous `eval()` usage
- No proper error handling
- Inefficient algorithms
- Hardcoded values
- No separation of concerns

## Refactoring Challenge
Students should identify these issues and refactor the code into proper modules:
- `desktop_logic.py`: Core desktop functionality and state management
- `display.py`: UI rendering and screen management
- `data.py`: File system simulation and data persistence  
- `main.py`: Clean entry point and main loop

## System Requirements
- Python 3.6+
- Terminal/console with basic text display capabilities
- No external dependencies required

## Tips for Playing
1. Start by exploring the desktop and opening different applications
2. Try installing software (some may be "infected"!)
3. Use the virus scanner if your system health gets low
4. Save your work in Notepad and Paint before closing applications
5. Experiment with the file browser to understand the simulated file system

Have fun exploring this retro desktop environment!