# ===================================================
# File: storage.py
# ===================================================

import json
import os
import sys

from habit import Habit


NORMAL_FILE = "habits.json"
TEST_FILE = "test_habits.json"


def get_base_path():
    """
    Returns the folder that contains the JSON files.

    When the application runs as an executable, the JSON files
    are stored next to the executable.

    When main.py is started with Python, the JSON files are
    loaded from the dist folder.

    Returns:
        str: Folder path for the JSON files.
    """

    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)

    project_folder = os.path.dirname(
        os.path.abspath(__file__)
    )

    return os.path.join(
        project_folder,
        "dist"
    )


def get_file_path(file_name):
    """
    Returns the complete path of a JSON file.

    Args:
        file_name (str): Name of the JSON file.

    Returns:
        str: Complete file path.
    """

    base_path = get_base_path()

    return os.path.join(
        base_path,
        file_name
    )


def save_habits(habits, file_name=NORMAL_FILE):
    """
    Saves all habits to the selected JSON file.

    Args:
        habits (list): List of Habit objects.
        file_name (str): Name of the JSON file.
    """

    data = []

    for habit in habits:
        data.append(
            habit.to_dict()
        )

    file_path = get_file_path(
        file_name
    )

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )

    print(
        f"[STORAGE] Habits saved to {file_name}."
    )


def load_habits(file_name=NORMAL_FILE):
    """
    Loads habits from the selected JSON file.

    Args:
        file_name (str): Name of the JSON file.

    Returns:
        list: List of loaded Habit objects.
    """

    file_path = get_file_path(
        file_name
    )

    if not os.path.exists(
        file_path
    ):
        print(
            f"[STORAGE] {file_name} not found."
        )

        return []

    try:
        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(
                file
            )

    except json.JSONDecodeError:
        print(
            f"[STORAGE] Could not read {file_name}."
        )

        return []

    habits = []

    for habit_data in data:
        habit = Habit.from_dict(
            habit_data
        )

        habits.append(
            habit
        )

    print(
        f"[STORAGE] "
        f"{len(habits)} habit(s) "
        f"loaded from {file_name}."
    )

    return habits