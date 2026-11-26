# ===================================================
# File: tests/test_habit.py
# ===================================================

import pytest

from habit import Habit


def test_create_daily_habit():
    """
    Tests if a daily habit can be created correctly.
    """

    habit = Habit(
        "Drink Water",
        "daily"
    )

    assert habit.name == "Drink Water"
    assert habit.periodicity == "daily"
    assert habit.completions == []
    assert habit.created_at is not None


def test_create_weekly_habit():
    """
    Tests if a weekly habit can be created correctly.
    """

    habit = Habit(
        "Clean Apartment",
        "weekly"
    )

    assert habit.name == "Clean Apartment"
    assert habit.periodicity == "weekly"
    assert habit.completions == []


def test_invalid_periodicity():
    """
    Tests if an invalid periodicity raises an error.
    """

    with pytest.raises(ValueError):

        Habit(
            "Invalid Habit",
            "monthly"
        )


def test_daily_completion_for_date():
    """
    Tests if a daily completion can be added
    for a specific date.
    """

    habit = Habit(
        "Drink Water",
        "daily"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    assert len(habit.completions) == 1

    assert habit.completions[0].startswith(
        "2026-08-03"
    )


def test_daily_habit_only_once_per_day():
    """
    Tests that a daily habit cannot be completed
    more than once on the same day.
    """

    habit = Habit(
        "Drink Water",
        "daily"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    with pytest.raises(ValueError):

        habit.check_off_date(
            "2026-08-03"
        )


def test_daily_habit_different_days():
    """
    Tests that a daily habit can be completed
    on different days.
    """

    habit = Habit(
        "Read",
        "daily"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    habit.check_off_date(
        "2026-08-04"
    )

    assert len(habit.completions) == 2


def test_weekly_completion_for_date():
    """
    Tests if a weekly completion can be added.
    """

    habit = Habit(
        "Clean Apartment",
        "weekly"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    assert len(habit.completions) == 1


def test_weekly_habit_only_once_per_week():
    """
    Tests that a weekly habit cannot be completed
    more than once during the same week.
    """

    habit = Habit(
        "Clean Apartment",
        "weekly"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    with pytest.raises(ValueError):

        habit.check_off_date(
            "2026-08-05"
        )


def test_weekly_habit_different_weeks():
    """
    Tests that a weekly habit can be completed
    during different weeks.
    """

    habit = Habit(
        "Call Family",
        "weekly"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    habit.check_off_date(
        "2026-08-10"
    )

    assert len(habit.completions) == 2


def test_invalid_completion_date():
    """
    Tests if an invalid date format raises an error.
    """

    habit = Habit(
        "Exercise",
        "daily"
    )

    with pytest.raises(ValueError):

        habit.check_off_date(
            "03-08-2026"
        )


def test_remove_completion():
    """
    Tests if a completion can be removed
    using its number.
    """

    habit = Habit(
        "Exercise",
        "daily"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    habit.check_off_date(
        "2026-08-04"
    )

    assert len(habit.completions) == 2

    habit.remove_completion(
        1
    )

    assert len(habit.completions) == 1

    assert habit.completions[0].startswith(
        "2026-08-04"
    )


def test_remove_invalid_completion():
    """
    Tests if an invalid completion number
    raises an error.
    """

    habit = Habit(
        "Exercise",
        "daily"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    with pytest.raises(ValueError):

        habit.remove_completion(
            2
        )


def test_habit_to_dict():
    """
    Tests conversion of a Habit object
    into a dictionary.
    """

    habit = Habit(
        "Read",
        "daily"
    )

    habit.check_off_date(
        "2026-08-03"
    )

    data = habit.to_dict()

    assert data["name"] == "Read"
    assert data["periodicity"] == "daily"
    assert len(data["completions"]) == 1


def test_habit_from_dict():
    """
    Tests creation of a Habit object
    from stored dictionary data.
    """

    data = {
        "name": "Call Family",
        "periodicity": "weekly",
        "created_at": "2026-08-01T10:00:00",
        "completions": [
            "2026-08-03T10:00:00",
            "2026-08-10T10:00:00"
        ]
    }

    habit = Habit.from_dict(
        data
    )

    assert habit.name == "Call Family"
    assert habit.periodicity == "weekly"
    assert habit.created_at == "2026-08-01T10:00:00"
    assert len(habit.completions) == 2


def test_check_off_specific_datetime():
    habit = Habit("Read", "daily")

    message = habit.check_off_date(
        "2026-09-03 14:30:45"
    )

    assert habit.completions == [
        "2026-09-03T14:30:45"
    ]

    assert "2026-09-03 14:30:45" in message