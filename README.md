# Habit Tracker

A command-line habit tracking application developed in Python.

The application allows users to create and manage daily and weekly habits, record habit completions, store tracking data persistently, review habit history, and analyse habit streaks.

The project was developed as part of the IU course **Object Oriented and Functional Programming with Python (DLBDSOOFPP01)**.

---

## Features

The Habit Tracker provides the following functionality:

- Create new habits
- Choose between daily and weekly periodicity
- Complete habits using the current date and time
- Complete habits for a specific date and time
- Remove individual completions
- Update existing habits
- Delete habits
- Display all currently tracked habits
- Display the complete habit history
- Display the history of a selected habit
- Filter habits by periodicity
- Calculate the longest streak across all habits
- Calculate the longest streak for a selected habit
- Store habit data persistently using JSON
- Switch between Normal and Test operation modes

---

## Requirements

The application requires:

- Python 3.7 or newer
- pytest for running the unit tests

The Habit Tracker itself does not require additional third-party libraries.

---

## Installation

### 1. Download the project

Download or clone the project repository and open the project folder.

### 2. Check the Python installation

Open a terminal in the project folder and run:

```bash
python --version
```

Python 3.7 or newer is required.

### 3. Install pytest for testing

pytest is only required for running the unit tests:

```bash
pip install pytest
```

---

## Running the Application

### Running with Python

Open a terminal in the project folder and run:

```bash
python main.py
```

### Running the Windows Executable

A standalone Windows executable is located in the `dist` directory:

```text
dist/HabitTracker.exe
```

The executable can be started directly on a Windows system.

---

## Operation Modes

When the application starts, the user can select an operation mode.

### Normal Mode

Normal Mode uses:

```text
dist/habits.json
```

This file contains the user's normal habit tracking data.

### Test Mode

Test Mode uses:

```text
dist/test_habits.json
```

This file contains predefined test habits with four weeks of example tracking data.

The test data can be used to demonstrate and verify the analytics functionality without modifying the user's normal habit data.

The application contains five predefined test habits with both supported periodicities:

- Drink water — daily
- Read 20 minutes — daily
- Exercise — daily
- Call family — weekly
- Clean apartment — weekly

Normal and test data are stored separately.

The currently active operation mode is displayed directly in the main menu:

```text
10 - Operation Mode: Normal
```

or:

```text
10 - Operation Mode: Test
```

Selecting option `10` switches between the two operation modes and loads the corresponding JSON file.

---

## Main Menu

The main menu provides the following options:

```text
=============================
        HABIT TRACKER
=============================

 1 - Show all habits
 2 - Create new habit
 3 - Complete habit
 4 - Complete habit for date and time
 5 - Remove completion
 6 - Update habit
 7 - Delete habit
 8 - Show habit history
 9 - Analytics
10 - Operation Mode: Normal
11 - Exit

=============================
```

The operation mode shown in option `10` changes depending on the currently selected mode.

---

## Creating a Habit

Select:

```text
2 - Create new habit
```

Enter a name and one of the supported periodicities:

```text
daily
```

or:

```text
weekly
```

Example:

```text
Habit name: Read
Periodicity (daily/weekly): daily
```

The creation date and time are automatically stored when the habit is created.

---

## Completing a Habit

### Complete with the Current Date and Time

Select:

```text
3 - Complete habit
```

Choose the habit that should be completed.

The application automatically records the current date and time.

A daily habit can only be completed once per day.

A weekly habit can only be completed once per ISO calendar week.

---

## Completing a Habit for a Specific Date and Time

Select:

```text
4 - Complete habit for date and time
```

Choose a habit and enter the completion date and time using the following format:

```text
YYYY-MM-DD HH:MM:SS
```

Example:

```text
2026-09-03 14:30:45
```

The application stores the selected date and time as the completion timestamp.

The daily and weekly completion rules are still applied. Changing only the time does not allow a second completion during the same daily or weekly period.

---

## Removing a Completion

Select:

```text
5 - Remove completion
```

Choose a habit and then select the completion that should be removed.

The application displays the stored completion timestamps so that the correct completion can be selected.

---

## Updating a Habit

Select:

```text
6 - Update habit
```

A habit can be updated by entering a new name and periodicity.

Supported periodicities are:

```text
daily
weekly
```

---

## Deleting a Habit

Select:

```text
7 - Delete habit
```

Choose the habit that should be removed.

The updated habit list is saved to the currently active JSON file.

---

## Habit History

Select:

```text
8 - Show habit history
```

The history menu provides options for displaying:

- the complete history of all habits
- the history of one selected habit

The history includes:

- habit name
- periodicity
- creation date and time
- completion dates and times

Timestamps are displayed in a human-readable format such as:

```text
2026-09-03 14:30:45
```

---

## Analytics

Select:

```text
9 - Analytics
```

The analytics menu provides:

```text
1 - Show habits by periodicity
2 - Show longest streak overall
3 - Show longest streak for one habit
4 - Back to main menu
```

### Habits by Periodicity

Habits can be filtered by:

```text
daily
```

or:

```text
weekly
```

Only habits with the selected periodicity are returned.

### Longest Streak Overall

The application compares the streaks of all currently loaded habits and returns the habit with the longest streak.

For daily habits, consecutive calendar days are evaluated.

For weekly habits, consecutive ISO calendar weeks are evaluated.

### Longest Streak for One Habit

The user can select an individual habit and calculate its longest streak.

The result is displayed in days for daily habits and weeks for weekly habits.

---

## Data Storage

Habit data is stored persistently using JSON files.

The application uses two separate files:

```text
dist/habits.json
dist/test_habits.json
```

`habits.json` contains normal user data.

`test_habits.json` contains the predefined test fixture.

Both the Python application and the Windows executable use the JSON files located in the `dist` directory.

Each stored habit contains:

```text
name
periodicity
created_at
completions
```

The `created_at` value stores the creation timestamp.

The `completions` list stores the completion timestamps.

Example:

```json
{
    "name": "Read",
    "periodicity": "daily",
    "created_at": "2026-09-03T10:15:30",
    "completions": [
        "2026-09-03T14:30:45"
    ]
}
```

This allows habit data to remain available after the application is closed and restarted.

---

## Object-Oriented Programming

The central habit concept is implemented using the `Habit` class in:

```text
habit.py
```

A `Habit` object contains information such as:

- name
- periodicity
- creation timestamp
- completion history

The class is responsible for habit-specific behaviour such as:

- validating periodicity
- checking whether a completion is allowed
- recording completions
- removing completions
- converting habit objects to and from dictionary representations

This separates the habit model from application control, persistence, and analytics.

---

## Functional Programming

The analytics functionality is implemented in:

```text
analytics.py
```

Functional programming concepts are used for analysing collections of habits and completion data.

The analytics module includes functionality for:

- returning all currently tracked habits
- filtering habits by periodicity
- calculating the longest streak of a selected habit
- calculating the longest streak across all habits

Functional constructs such as `filter()`, `map()`, and lambda expressions are used where appropriate.

---

## Project Structure

```text
Habit_Tracker/
│
├── analytics.py
├── habit.py
├── main.py
├── storage.py
├── tracker.py
├── HabitTracker.spec
├── habit_tracker.ico
├── README.md
│
├── dist/
│   ├── HabitTracker.exe
│   ├── habits.json
│   └── test_habits.json
│
└── tests/
    ├── test_habit.py
    └── test_analytics.py
```

Temporary development folders and files such as virtual environments, cache directories, build files, and shortcuts are not required to run the submitted source code.

---

## Unit Tests

The project includes unit tests for the core Habit Tracker functionality.

The tests cover important functionality including:

- habit creation
- periodicity validation
- daily completion rules
- weekly completion rules
- completion for a specific date and time
- prevention of duplicate completions
- removal of completions
- conversion to and from dictionary representations
- filtering habits by periodicity
- daily streak calculation
- weekly streak calculation
- longest streak calculation across habits
- handling empty habit collections

To run all tests, open a terminal in the project folder and execute:

```bash
python -m pytest -q
```

The current test suite contains **25 tests**.

A successful test run should therefore report:

```text
25 passed
```

---

## Test Data

The predefined test fixture contains five habits with daily and weekly periodicities.

Each predefined habit contains example tracking data covering four weeks.

The test fixture is stored in:

```text
dist/test_habits.json
```

The test data is intended to demonstrate the behaviour of the application and its analytics functions while remaining separate from normal user data.

---

## Documentation

The source code contains docstrings that describe the purpose and behaviour of the main classes and functions.

The project is separated into modules according to their responsibilities:

- `habit.py` — Habit model and completion logic
- `tracker.py` — Habit management operations
- `storage.py` — JSON persistence
- `analytics.py` — Analytics and streak calculations
- `main.py` — Command-line interface and application control
- `tests/` — Unit tests

This modular structure separates the data model, application logic, persistence, analytics, and user interface.

---

## Author

Lydia Demandt

Developed as a portfolio project for the IU course:

**Object Oriented and Functional Programming with Python (DLBDSOOFPP01)**