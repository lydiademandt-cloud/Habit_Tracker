# ===================================================
# File: habit.py
# ===================================================

from datetime import datetime


class Habit:
    """
    Represents a habit with a name, periodicity
    and completion history.
    """

    def __init__(self, name, periodicity):
        """
        Creates a new habit.

        Args:
            name (str): Name of the habit.
            periodicity (str): Either "daily" or "weekly".
        """

        if periodicity not in ["daily", "weekly"]:
            raise ValueError(
                "Periodicity must be 'daily' or 'weekly'."
            )

        self.name = name
        self.periodicity = periodicity

        self.created_at = datetime.now().isoformat(
            timespec="seconds"
        )

        self.completions = []


    def can_complete(self, completion_date):
        """
        Checks if the habit can be completed for a date.

        Daily habits can be completed once per day.
        Weekly habits can be completed once per week.

        Args:
            completion_date (date): Date to check.

        Returns:
            bool: True if completion is allowed.
        """

        for completion in self.completions:

            saved_date = datetime.fromisoformat(
                completion
            ).date()

            # Daily habit
            if self.periodicity == "daily":

                if saved_date == completion_date:
                    return False

            # Weekly habit
            elif self.periodicity == "weekly":

                saved_year, saved_week, _ = (
                    saved_date.isocalendar()
                )
                selected_year, selected_week, _ = (
                    completion_date.isocalendar()
                )

                if (
                    saved_year == selected_year
                    and saved_week == selected_week
                ):
                    return False

        return True


    def check_off(self):
        """
        Marks the habit as completed for today.

        Returns:
            str: Confirmation message.

        Raises:
            ValueError: If the habit was already completed
                during the current period.
        """

        now = datetime.now()
        today = now.date()

        if not self.can_complete(today):

            if self.periodicity == "daily":
                raise ValueError(
                    f'Habit "{self.name}" was already '
                    f'completed today.'
                )

            raise ValueError(
                f'Habit "{self.name}" was already '
                f'completed this week.'
            )

        completion_time = now.isoformat(
            timespec="seconds"
        )

        self.completions.append(
            completion_time
        )

        message = (
            f'Habit "{self.name}" completed at '
            f'{completion_time}.'
        )

        print(
            f'[HABIT] Added completion timestamp '
            f'"{completion_time}" to habit "{self.name}".'
        )

        return message


    def check_off_date(self, completion_date):
        """
        Marks the habit as completed for a specific date and time.

        The preferred format is YYYY-MM-DD HH:MM:SS.
        For compatibility, YYYY-MM-DD is also accepted and uses
        the current time for that selected date.

        Args:
            completion_date (str): Completion date and time.

        Returns:
            str: Confirmation message.

        Raises:
            ValueError: If the date/time is invalid or the habit
                was already completed during that period.
        """

        try:
            completion_datetime = datetime.strptime(
                completion_date,
                "%Y-%m-%d %H:%M:%S"
            )

        except ValueError:
            try:
                selected_date = datetime.strptime(
                    completion_date,
                    "%Y-%m-%d"
                ).date()

                completion_datetime = datetime.combine(
                    selected_date,
                    datetime.now().time()
                )

            except ValueError:
                raise ValueError(
                    "Date and time must use "
                    "YYYY-MM-DD HH:MM:SS format."
                )

        selected_date = completion_datetime.date()

        if not self.can_complete(selected_date):

            if self.periodicity == "daily":
                raise ValueError(
                    f'Habit "{self.name}" was already '
                    f'completed on {selected_date}.'
                )

            raise ValueError(
                f'Habit "{self.name}" was already '
                f'completed during this week.'
            )

        completion_timestamp = completion_datetime.isoformat(
            timespec="seconds"
        )

        self.completions.append(
            completion_timestamp
        )

        formatted_completion = completion_datetime.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        message = (
            f'Habit "{self.name}" completed for '
            f'{formatted_completion}.'
        )

        print(
            f'[HABIT] Added completion timestamp '
            f'"{completion_timestamp}" to habit "{self.name}".'
        )

        return message


    def remove_completion(self, index):
        """
        Removes a completion by its number.

        Args:
            index (int): Completion number starting at 1.

        Returns:
            str: Confirmation message.

        Raises:
            ValueError: If the completion number is invalid.
        """

        if index < 1 or index > len(self.completions):
            raise ValueError(
                "Invalid completion number."
            )

        removed_completion = self.completions.pop(
            index - 1
        )

        message = (
            f'Completion "{removed_completion}" '
            f'for habit "{self.name}" removed successfully.'
        )

        print(
            f'[HABIT] Removed completion timestamp '
            f'"{removed_completion}" from habit "{self.name}".'
        )

        return message


    def to_dict(self):
        """
        Converts the Habit object into a dictionary.

        Returns:
            dict: Habit data.
        """

        return {
            "name": self.name,
            "periodicity": self.periodicity,
            "created_at": self.created_at,
            "completions": self.completions
        }


    @classmethod
    def from_dict(cls, data):
        """
        Creates a Habit object from stored data.

        Args:
            data (dict): Stored habit data.

        Returns:
            Habit: Restored Habit object.
        """

        habit = cls(
            data["name"],
            data["periodicity"]
        )

        habit.created_at = data["created_at"]
        habit.completions = data["completions"]

        return habit