# ===================================================
# File: tests/test_analytics.py
# ===================================================

from habit import Habit

from analytics import (
    get_all_habits,
    get_habits_by_periodicity,
    get_completion_periods,
    get_longest_streak_for_habit,
    get_longest_streak_all
)


def test_get_all_habits():
    """
    Tests if all habits are returned.
    """

    habit_one = Habit(
        "Drink Water",
        "daily"
    )

    habit_two = Habit(
        "Clean Apartment",
        "weekly"
    )

    habits = [
        habit_one,
        habit_two
    ]

    result = get_all_habits(
        habits
    )

    assert len(result) == 2
    assert result[0].name == "Drink Water"
    assert result[1].name == "Clean Apartment"


def test_get_daily_habits():
    """
    Tests filtering habits by daily periodicity.
    """

    habits = [
        Habit(
            "Drink Water",
            "daily"
        ),
        Habit(
            "Read",
            "daily"
        ),
        Habit(
            "Clean Apartment",
            "weekly"
        )
    ]

    result = get_habits_by_periodicity(
        habits,
        "daily"
    )

    assert len(result) == 2

    assert all(
        habit.periodicity == "daily"
        for habit in result
    )


def test_get_weekly_habits():
    """
    Tests filtering habits by weekly periodicity.
    """

    habits = [
        Habit(
            "Drink Water",
            "daily"
        ),
        Habit(
            "Clean Apartment",
            "weekly"
        ),
        Habit(
            "Call Family",
            "weekly"
        )
    ]

    result = get_habits_by_periodicity(
        habits,
        "weekly"
    )

    assert len(result) == 2

    assert all(
        habit.periodicity == "weekly"
        for habit in result
    )


def test_daily_longest_streak():
    """
    Tests calculation of a daily streak.
    """

    habit = Habit(
        "Drink Water",
        "daily"
    )

    habit.completions = [
        "2026-08-03T10:00:00",
        "2026-08-04T10:00:00",
        "2026-08-05T10:00:00",
        "2026-08-07T10:00:00"
    ]

    streak = get_longest_streak_for_habit(
        habit
    )

    assert streak == 3


def test_daily_streak_with_one_completion():
    """
    Tests a streak with only one completion.
    """

    habit = Habit(
        "Read",
        "daily"
    )

    habit.completions = [
        "2026-08-03T10:00:00"
    ]

    streak = get_longest_streak_for_habit(
        habit
    )

    assert streak == 1


def test_no_completion_streak():
    """
    Tests a habit without completions.
    """

    habit = Habit(
        "Exercise",
        "daily"
    )

    streak = get_longest_streak_for_habit(
        habit
    )

    assert streak == 0


def test_weekly_longest_streak():
    """
    Tests calculation of a weekly streak.
    """

    habit = Habit(
        "Clean Apartment",
        "weekly"
    )

    habit.completions = [
        "2026-08-03T10:00:00",
        "2026-08-10T10:00:00",
        "2026-08-17T10:00:00",
        "2026-08-31T10:00:00"
    ]

    streak = get_longest_streak_for_habit(
        habit
    )

    assert streak == 3


def test_weekly_dates_in_same_week():
    """
    Tests if multiple dates from the same week
    are treated as one period.
    """

    habit = Habit(
        "Clean Apartment",
        "weekly"
    )

    habit.completions = [
        "2026-08-03T10:00:00",
        "2026-08-05T10:00:00"
    ]

    periods = get_completion_periods(
        habit
    )

    assert len(periods) == 1


def test_longest_streak_all_habits():
    """
    Tests which habit has the longest streak.
    """

    daily_habit = Habit(
        "Drink Water",
        "daily"
    )

    daily_habit.completions = [
        "2026-08-03T10:00:00",
        "2026-08-04T10:00:00",
        "2026-08-05T10:00:00",
        "2026-08-06T10:00:00"
    ]

    weekly_habit = Habit(
        "Clean Apartment",
        "weekly"
    )

    weekly_habit.completions = [
        "2026-08-03T10:00:00",
        "2026-08-10T10:00:00"
    ]

    habits = [
        daily_habit,
        weekly_habit
    ]

    habit, streak = get_longest_streak_all(
        habits
    )

    assert habit.name == "Drink Water"
    assert streak == 4


def test_longest_streak_empty_habit_list():
    """
    Tests analytics with an empty habit list.
    """

    habit, streak = get_longest_streak_all(
        []
    )

    assert habit is None
    assert streak == 0