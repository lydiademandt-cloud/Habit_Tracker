# ===================================================
# File: tracker.py
# ===================================================

from datetime import datetime

from habit import Habit

from storage import (
    save_habits,
    NORMAL_FILE
)


def create_habit(
    habits,
    name,
    periodicity,
    file_name=NORMAL_FILE
):
    """
    Creates a new habit.

    Args:
        habits (list): List of Habit objects.
        name (str): Name of the new habit.
        periodicity (str): Daily or weekly.
        file_name (str): File used for saving.

    Returns:
        tuple: Success status and message.
    """

    name = name.strip()
    periodicity = periodicity.strip().lower()

    if not name:

        return (
            False,
            "Habit name cannot be empty."
        )

    for habit in habits:

        if habit.name.lower() == name.lower():

            return (
                False,
                "A habit with this name already exists."
            )

    try:

        habit = Habit(
            name,
            periodicity
        )

    except ValueError as error:

        return (
            False,
            str(error)
        )

    habits.append(
        habit
    )

    save_habits(
        habits,
        file_name
    )

    message = (
        f'Habit "{name}" created successfully.'
    )

    print(
        f'[TRACKER] Added habit "{name}" '
        f'with periodicity "{periodicity}" to the habit list.'
    )

    return (
        True,
        message
    )


def delete_habit(
    habits,
    index,
    file_name=NORMAL_FILE
):
    """
    Deletes a habit using its number.

    Args:
        habits (list): List of Habit objects.
        index (int): Habit number.
        file_name (str): File used for saving.

    Returns:
        tuple: Success status and message.
    """

    if (
        index < 1
        or index > len(habits)
    ):

        return (
            False,
            "Invalid habit number."
        )

    removed_habit = habits.pop(
        index - 1
    )

    save_habits(
        habits,
        file_name
    )

    message = (
        f'Habit "{removed_habit.name}" '
        f'deleted successfully.'
    )

    print(
        f'[TRACKER] Removed habit "{removed_habit.name}" '
        f'from the habit list.'
    )

    return (
        True,
        message
    )


def complete_habit(
    habits,
    index,
    file_name=NORMAL_FILE
):
    """
    Completes a habit for the current date.

    Args:
        habits (list): List of Habit objects.
        index (int): Habit number.
        file_name (str): File used for saving.

    Returns:
        tuple: Success status and message.
    """

    if (
        index < 1
        or index > len(habits)
    ):

        return (
            False,
            "Invalid habit number."
        )

    habit = habits[
        index - 1
    ]

    try:

        message = habit.check_off()

    except ValueError as error:

        return (
            False,
            str(error)
        )

    save_habits(
        habits,
        file_name
    )

    print(
        f'[TRACKER] Recorded a current completion for habit '
        f'"{habit.name}".'
    )

    return (
        True,
        message
    )


def complete_habit_date(
    habits,
    index,
    completion_date,
    file_name=NORMAL_FILE
):
    """
    Completes a habit for a selected date.

    Args:
        habits (list): List of Habit objects.
        index (int): Habit number.
        completion_date (str): Date/time in YYYY-MM-DD HH:MM:SS format.
        file_name (str): File used for saving.

    Returns:
        tuple: Success status and message.
    """

    if (
        index < 1
        or index > len(habits)
    ):

        return (
            False,
            "Invalid habit number."
        )

    habit = habits[
        index - 1
    ]

    try:

        message = habit.check_off_date(
            completion_date
        )

    except ValueError as error:

        return (
            False,
            str(error)
        )

    save_habits(
        habits,
        file_name
    )

    print(
        f'[TRACKER] Recorded a dated completion for habit '
        f'"{habit.name}".'
    )

    return (
        True,
        message
    )


def remove_completion(
    habits,
    habit_index,
    completion_index,
    file_name=NORMAL_FILE
):
    """
    Removes one completion from a habit.

    Args:
        habits (list): List of Habit objects.
        habit_index (int): Habit number.
        completion_index (int): Completion number.
        file_name (str): File used for saving.

    Returns:
        tuple: Success status and message.
    """

    if (
        habit_index < 1
        or habit_index > len(habits)
    ):

        return (
            False,
            "Invalid habit number."
        )

    habit = habits[
        habit_index - 1
    ]

    try:

        message = habit.remove_completion(
            completion_index
        )

    except ValueError as error:

        return (
            False,
            str(error)
        )

    save_habits(
        habits,
        file_name
    )

    print(
        f'[TRACKER] Removed one completion from the history of '
        f'habit "{habit.name}".'
    )

    return (
        True,
        message
    )


def update_habit(
    habits,
    index,
    new_name,
    new_periodicity,
    file_name=NORMAL_FILE
):
    """
    Updates the name and periodicity of a habit.

    Args:
        habits (list): List of Habit objects.
        index (int): Habit number.
        new_name (str): New habit name.
        new_periodicity (str): Daily or weekly.
        file_name (str): File used for saving.

    Returns:
        tuple: Success status and message.
    """

    if (
        index < 1
        or index > len(habits)
    ):

        return (
            False,
            "Invalid habit number."
        )

    new_name = new_name.strip()
    new_periodicity = (
        new_periodicity
        .strip()
        .lower()
    )

    if not new_name:

        return (
            False,
            "Habit name cannot be empty."
        )

    if new_periodicity not in [
        "daily",
        "weekly"
    ]:

        return (
            False,
            "Periodicity must be 'daily' or 'weekly'."
        )

    for number, habit in enumerate(
        habits,
        start=1
    ):

        if number == index:
            continue

        if (
            habit.name.lower()
            == new_name.lower()
        ):

            return (
                False,
                "A habit with this name already exists."
            )

    habit = habits[
        index - 1
    ]

    old_name = habit.name
    old_periodicity = habit.periodicity

    habit.name = new_name
    habit.periodicity = new_periodicity

    save_habits(
        habits,
        file_name
    )

    message = (
        f'Habit "{new_name}" updated successfully.'
    )

    print(
        f'[TRACKER] Changed habit "{old_name}" '
        f'({old_periodicity}) to "{new_name}" '
        f'({new_periodicity}).'
    )

    return (
        True,
        message
    )


def get_habit_list_text(habits):
    """
    Creates a numbered text list of all habits.

    Args:
        habits (list): List of Habit objects.

    Returns:
        str: Formatted habit list.
    """

    if not habits:

        return "No habits found."

    text = "\nCurrent habits:\n\n"

    for number, habit in enumerate(
        habits,
        start=1
    ):

        text += (
            f"{number}. "
            f"{habit.name} "
            f"({habit.periodicity})\n"
        )

    return text


def get_completion_list_text(habit):
    """
    Creates a numbered list of all completion timestamps.

    Args:
        habit (Habit): Selected habit.

    Returns:
        str: Formatted completion list.
    """

    if not habit.completions:

        return (
            f'\nNo completions found for '
            f'"{habit.name}".'
        )

    text = (
        f'\nCompletions for '
        f'"{habit.name}":\n\n'
    )

    for number, completion in enumerate(
        habit.completions,
        start=1
    ):

        completion_datetime = datetime.fromisoformat(
            completion
        )

        formatted_completion = completion_datetime.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        text += (
            f"{number}. "
            f"{formatted_completion}\n"
        )

    return text


def get_habit_history_text(habits):
    """
    Creates the complete habit history.

    Args:
        habits (list): List of Habit objects.

    Returns:
        str: Complete habit history.
    """

    if not habits:

        return "No habits found."

    text = "\nComplete habit history:\n"

    for number, habit in enumerate(
        habits,
        start=1
    ):

        created_datetime = datetime.fromisoformat(
            habit.created_at
        )

        formatted_created = created_datetime.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        text += (
            f"\n{number}. {habit.name}\n"
        )

        text += (
            f"   Periodicity: "
            f"{habit.periodicity}\n"
        )

        text += (
            f"   Created: "
            f"{formatted_created}\n"
        )

        if not habit.completions:

            text += (
                "   Completions: None\n"
            )

        else:

            text += (
                "   Completions:\n"
            )

            for completion in habit.completions:

                completion_datetime = datetime.fromisoformat(
                    completion
                )

                formatted_completion = completion_datetime.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                text += (
                    f"   - "
                    f"{formatted_completion}\n"
                )

    return text


def get_single_habit_history_text(habit):
    """
    Creates the history of one selected habit.

    Args:
        habit (Habit): Selected habit.

    Returns:
        str: Formatted habit history.
    """

    created_datetime = datetime.fromisoformat(
        habit.created_at
    )

    formatted_created = created_datetime.strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    text = (
        f'\nHistory for "{habit.name}":\n\n'
    )

    text += (
        f"Periodicity: "
        f"{habit.periodicity}\n"
    )

    text += (
        f"Created: "
        f"{formatted_created}\n"
    )

    if not habit.completions:

        text += (
            "Completions: None\n"
        )

        return text

    text += (
        "Completions:\n"
    )

    for number, completion in enumerate(
        habit.completions,
        start=1
    ):

        completion_datetime = datetime.fromisoformat(
            completion
        )

        formatted_completion = completion_datetime.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        text += (
            f"{number}. "
            f"{formatted_completion}\n"
        )

    return text