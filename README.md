# To-Do-List

This is a small program in which you can create a To-Do-List

## Features:
- Add tasks
- View list
- Remove tasks
- Save/Load list

## Installation

### Requirements
- Python 3.7 or higher

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/Ukulele95/todo-app.git
   cd todo-app
   ```

2. Run the app:
   ```bash
   python todo_app.py
   ```

## How to use:
- Program runs in the terminal
- Shows you a menu
- Select the number you want to use
- Follow the instructions
- Your tasks will be automatically saved and can be loaded when you restart the program

## Future ideas:
- Clear screen after every selection
- Give tasks due-dates

# todo-app — Changelog

### Major Changes (Architecture Upgrade)

- Migrated from simple string-based tasks to structured task objects  
  - Before: `"Buy milk"`  
  - Now: `{"name": "Buy milk", "status": True}`

- Switched persistence format from `tasks.txt` (plain text) to `tasks.json` (structured JSON storage)

---

## Features

### Add Task
- Users can add new tasks via CLI
- Each task is stored as a dictionary with:
  - `name` (string)
  - `status` (boolean, default: True)

---

### View Tasks
- Displays all tasks in a numbered list
- Converts internal status into readable format:
  - True → Not done
  - False → Done
- Shows only user-relevant information (no raw data structures)

---

### Remove Task
- Users can remove tasks by selecting a number
- Validates input range
- Displays confirmation using task name only
- Automatically saves changes after removal

---

### Save System
- Automatically saves after:
  - Adding a task
  - Removing a task
  - Resetting the task list
- Uses JSON format for persistent storage

---

### Load System
- Loads tasks from `tasks.json` on startup
- Handles:
  - Missing file (FileNotFoundError)
  - Invalid JSON (JSONDecodeError)
- Falls back to recovery mode if loading fails

---

### Recovery Mode (Broken File Handler)
- If the file is missing or invalid:
  - User can exit the program
  - Or reset to a new empty task list
- Ensures program always starts in a usable state

---

### Checking Tasks as done
- In a new option in the main menu, you can now check tasks as completed.

---

### Added Start sequence
- A start sequence will now guide you after opening the program
- It checks wether or not you already have a saved list
     - It'll lead you through the process depending on the result

---

## Improvements Made

- Replaced raw string storage with structured task objects
- Fixed inconsistent task display in view function
- Standardized output formatting across all features
- Introduced persistent JSON-based storage
- Improved consistency between all user-facing outputs
- Added Start sequence
- Tasks can now be marked as complete

---

## Current Data Model

Tasks are stored as:

```python
{"name": str, "status": bool}
