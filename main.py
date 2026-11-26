# ===================================================
# File: main.py
# ===================================================

from storage import (
    load_habits,
    NORMAL_FILE,
    TEST_FILE
)

from tracker import (
    create_habit,
    delete_habit,
    complete_habit,
    complete_habit_date,
    remove_completion,
    update_habit,
    get_habit_list_text,
    get_completion_list_text,
    get_habit_history_text,
    get_single_habit_history_text
)

from analytics import (
    get_habits_by_periodicity,
    get_longest_streak_all,
    get_longest_streak_for_habit
)


def wait_for_enter():
    """
    Waits until the user presses Enter.
    """

    input(
        "\nPress Enter to continue..."
    )


def select_data_file():
    """
    Lets the user select normal or test data.

    Returns:
        str: Selected JSON file name or None.
    """

    while True:

        print("""
=============================
      OPERATION MODE
=============================

1 - Normal
2 - Test
3 - Exit

=============================
""")

        choice = input(
            "Select an option: "
        ).strip()

        if choice == "1":

            print(
                "\nNormal operation mode selected."
            )

            return NORMAL_FILE

        elif choice == "2":

            print(
                "\nTest operation mode selected."
            )

            return TEST_FILE

        elif choice == "3":

            return None

        else:

            print(
                "Invalid option."
            )

            wait_for_enter()


def print_menu(
    file_name
):
    """
    Displays the main menu.

    Args:
        file_name (str): Currently selected data file.
    """

    if file_name == TEST_FILE:

        mode = "Test"

    else:

        mode = "Normal"

    print(
        f"""
=============================
        HABIT TRACKER
=============================

1  - Show all habits
2  - Create new habit
3  - Complete habit
4  - Complete habit for date and time
5  - Remove completion
6  - Update habit
7  - Delete habit
8  - Show habit history
9  - Analytics
10 - Operation Mode: {mode}
11 - Exit

=============================
"""
    )


def show_history_menu(
    habits
):
    """
    Displays the habit history submenu.

    Args:
        habits (list): List of Habit objects.
    """

    while True:

        print("""
=============================
        HABIT HISTORY
=============================

1 - Show complete history
2 - Show history for one habit
3 - Back to main menu

=============================
""")

        history_choice = input(
            "Select an option: "
        ).strip()

        if history_choice == "1":

            print(
                get_habit_history_text(
                    habits
                )
            )

            wait_for_enter()

        elif history_choice == "2":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            if (
                habit_index < 1
                or habit_index > len(habits)
            ):

                print(
                    "Invalid habit number."
                )

                wait_for_enter()
                continue

            selected_habit = habits[
                habit_index - 1
            ]

            print(
                get_single_habit_history_text(
                    selected_habit
                )
            )

            wait_for_enter()

        elif history_choice == "3":

            break

        else:

            print(
                "Invalid option."
            )

            wait_for_enter()


def show_analytics_menu(
    habits
):
    """
    Displays the analytics submenu.

    Args:
        habits (list): List of Habit objects.
    """

    while True:

        print("""
=============================
          ANALYTICS
=============================

1 - Show habits by periodicity
2 - Show longest streak overall
3 - Show longest streak for one habit
4 - Back to main menu

=============================
""")

        analytics_choice = input(
            "Select an option: "
        ).strip()

        if analytics_choice == "1":

            periodicity = input(
                "Periodicity (daily/weekly): "
            ).strip().lower()

            try:

                matching_habits = (
                    get_habits_by_periodicity(
                        habits,
                        periodicity
                    )
                )

            except ValueError as error:

                print(error)

                wait_for_enter()
                continue

            if not matching_habits:

                print(
                    f"No {periodicity} habits found."
                )

                wait_for_enter()
                continue

            print(
                f"\n"
                f"{periodicity.capitalize()} "
                f"habits:\n"
            )

            for number, habit in enumerate(
                matching_habits,
                start=1
            ):

                print(
                    f"{number}. "
                    f"{habit.name}"
                )

            wait_for_enter()

        elif analytics_choice == "2":

            habit, streak = (
                get_longest_streak_all(
                    habits
                )
            )

            if habit is None:

                print(
                    "No habits found."
                )

            else:

                if habit.periodicity == "daily":

                    unit = "day(s)"

                else:

                    unit = "week(s)"

                print(
                    "\nLongest streak overall:"
                )

                print(
                    f"Habit: "
                    f"{habit.name}"
                )

                print(
                    f"Periodicity: "
                    f"{habit.periodicity}"
                )

                print(
                    f"Streak: "
                    f"{streak} {unit}"
                )

            wait_for_enter()

        elif analytics_choice == "3":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            if (
                habit_index < 1
                or habit_index > len(habits)
            ):

                print(
                    "Invalid habit number."
                )

                wait_for_enter()
                continue

            selected_habit = habits[
                habit_index - 1
            ]

            streak = (
                get_longest_streak_for_habit(
                    selected_habit
                )
            )

            if (
                selected_habit.periodicity
                == "daily"
            ):

                unit = "day(s)"

            else:

                unit = "week(s)"

            print(
                f'\nLongest streak for '
                f'"{selected_habit.name}": '
                f'{streak} {unit}'
            )

            wait_for_enter()

        elif analytics_choice == "4":

            break

        else:

            print(
                "Invalid option."
            )

            wait_for_enter()


def main():
    """
    Starts the Habit Tracker application.
    """

    file_name = select_data_file()

    if file_name is None:

        print(
            "[MAIN] Habit Tracker closed."
        )

        return

    habits = load_habits(
        file_name
    )

    print(
        "[MAIN] Habit Tracker started."
    )

    while True:

        print_menu(
            file_name
        )

        choice = input(
            "Select an option: "
        ).strip()

        # ---------------------------------------
        # Option 1: Show all habits
        # ---------------------------------------

        if choice == "1":

            print(
                get_habit_list_text(
                    habits
                )
            )

            wait_for_enter()

        # ---------------------------------------
        # Option 2: Create habit
        # ---------------------------------------

        elif choice == "2":

            name = input(
                "Habit name: "
            ).strip()

            periodicity = input(
                "Periodicity (daily/weekly): "
            ).strip().lower()

            success, message = create_habit(
                habits,
                name,
                periodicity,
                file_name
            )

            print(message)

            wait_for_enter()

        # ---------------------------------------
        # Option 3: Complete habit
        # ---------------------------------------

        elif choice == "3":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number to complete: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            success, message = complete_habit(
                habits,
                habit_index,
                file_name
            )

            print(message)

            wait_for_enter()

        # ---------------------------------------
        # Option 4: Complete habit for date and time
        # ---------------------------------------

        elif choice == "4":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            if (
                habit_index < 1
                or habit_index > len(habits)
            ):

                print(
                    "Invalid habit number."
                )

                wait_for_enter()
                continue

            selected_habit = habits[
                habit_index - 1
            ]

            print(
                get_completion_list_text(
                    selected_habit
                )
            )

            completion_date = input(
                "Date and time to complete "
                "(YYYY-MM-DD HH:MM:SS): "
            ).strip()

            success, message = complete_habit_date(
                habits,
                habit_index,
                completion_date,
                file_name
            )

            print(message)

            wait_for_enter()

        # ---------------------------------------
        # Option 5: Remove completion
        # ---------------------------------------

        elif choice == "5":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            if (
                habit_index < 1
                or habit_index > len(habits)
            ):

                print(
                    "Invalid habit number."
                )

                wait_for_enter()
                continue

            selected_habit = habits[
                habit_index - 1
            ]

            print(
                get_completion_list_text(
                    selected_habit
                )
            )

            if not selected_habit.completions:

                wait_for_enter()
                continue

            try:

                completion_index = int(
                    input(
                        "Completion number to remove: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            success, message = remove_completion(
                habits,
                habit_index,
                completion_index,
                file_name
            )

            print(message)

            wait_for_enter()

        # ---------------------------------------
        # Option 6: Update habit
        # ---------------------------------------

        elif choice == "6":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number to update: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            new_name = input(
                "New habit name: "
            ).strip()

            new_periodicity = input(
                "New periodicity (daily/weekly): "
            ).strip().lower()

            success, message = update_habit(
                habits,
                habit_index,
                new_name,
                new_periodicity,
                file_name
            )

            print(message)

            wait_for_enter()

        # ---------------------------------------
        # Option 7: Delete habit
        # ---------------------------------------

        elif choice == "7":

            print(
                get_habit_list_text(
                    habits
                )
            )

            if not habits:

                wait_for_enter()
                continue

            try:

                habit_index = int(
                    input(
                        "Habit number to delete: "
                    )
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

                wait_for_enter()
                continue

            success, message = delete_habit(
                habits,
                habit_index,
                file_name
            )

            print(message)

            wait_for_enter()

        # ---------------------------------------
        # Option 8: Habit history
        # ---------------------------------------

        elif choice == "8":

            if not habits:

                print(
                    "No habits found."
                )

                wait_for_enter()
                continue

            show_history_menu(
                habits
            )

        # ---------------------------------------
        # Option 9: Analytics
        # ---------------------------------------

        elif choice == "9":

            if not habits:

                print(
                    "No habits found."
                )

                wait_for_enter()
                continue

            show_analytics_menu(
                habits
            )

        # ---------------------------------------
        # Option 10: Operation Mode
        # ---------------------------------------

        elif choice == "10":

            if file_name == NORMAL_FILE:

                file_name = TEST_FILE

                print(
                    "\nOperation Mode changed to Test."
                )

            else:

                file_name = NORMAL_FILE

                print(
                    "\nOperation Mode changed to Normal."
                )

            habits = load_habits(
                file_name
            )

            wait_for_enter()

        # ---------------------------------------
        # Option 11: Exit
        # ---------------------------------------

        elif choice == "11":

            print(
                "[MAIN] Habit Tracker closed."
            )

            break

        else:

            print(
                "Invalid option. Please try again."
            )

            wait_for_enter()


if __name__ == "__main__":
    main()