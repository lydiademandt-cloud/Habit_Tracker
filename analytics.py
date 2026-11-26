# ===================================================
# File: analytics.py
# ===================================================

from datetime import datetime, timedelta


def get_all_habits(habits):
    """
    Returns all currently tracked habits.

    Args:
        habits (list): List of Habit objects.

    Returns:
        list: Copy of the habit list.
    """

    return list(habits)


def get_habits_by_periodicity(
    habits,
    periodicity
):
    """
    Returns all habits with the selected periodicity.

    Args:
        habits (list): List of Habit objects.
        periodicity (str): Either "daily" or "weekly".

    Returns:
        list: Matching habits.

    Raises:
        ValueError: If the periodicity is invalid.
    """

    if periodicity not in [
        "daily",
        "weekly"
    ]:
        raise ValueError(
            "Periodicity must be 'daily' or 'weekly'."
        )

    # Functional programming with filter()
    result = list(
        filter(
            lambda habit:
                habit.periodicity == periodicity,
            habits
        )
    )

    return result


def get_completion_periods(habit):
    """
    Converts completion timestamps into periods.

    Daily habits use the completion date.
    Weekly habits use the Monday of the week.

    Args:
        habit (Habit): Habit to analyse.

    Returns:
        list: Sorted completion periods.
    """

    # Functional programming with map()
    completion_dates = list(
        map(
            lambda completion:
                datetime.fromisoformat(
                    completion
                ).date(),
            habit.completions
        )
    )

    if habit.periodicity == "daily":

        periods = completion_dates

    elif habit.periodicity == "weekly":

        # Convert every date into the Monday
        # of the corresponding week
        periods = list(
            map(
                lambda completion_date:
                    completion_date
                    - timedelta(
                        days=completion_date.weekday()
                    ),
                completion_dates
            )
        )

    else:

        raise ValueError(
            "Habit periodicity must be "
            "'daily' or 'weekly'."
        )

    # Remove duplicates and sort the periods
    return sorted(
        set(periods)
    )


def get_longest_streak_for_habit(habit):
    """
    Calculates the longest streak for one habit.

    Daily habits require consecutive days.
    Weekly habits require consecutive weeks.

    Args:
        habit (Habit): Habit to analyse.

    Returns:
        int: Longest streak.
    """

    periods = get_completion_periods(
        habit
    )

    if not periods:
        return 0

    if habit.periodicity == "daily":

        expected_difference = timedelta(
            days=1
        )

    else:

        expected_difference = timedelta(
            days=7
        )

    longest_streak = 1
    current_streak = 1

    for index in range(
        1,
        len(periods)
    ):

        previous_period = periods[
            index - 1
        ]

        current_period = periods[
            index
        ]

        difference = (
            current_period
            - previous_period
        )

        if difference == expected_difference:

            current_streak += 1

        else:

            current_streak = 1

        if current_streak > longest_streak:

            longest_streak = current_streak

    return longest_streak


def get_longest_streak_all(habits):
    """
    Finds the habit with the longest streak.

    Args:
        habits (list): List of Habit objects.

    Returns:
        tuple: Habit object and streak length.
    """

    if not habits:
        return (
            None,
            0
        )

    # Functional programming with map()
    habit_streaks = list(
        map(
            lambda habit: (
                habit,
                get_longest_streak_for_habit(
                    habit
                )
            ),
            habits
        )
    )

    habit, streak = max(
        habit_streaks,
        key=lambda item: item[1]
    )

    return (
        habit,
        streak
    )