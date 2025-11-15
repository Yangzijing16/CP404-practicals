from datetime import date


class Project:
    """Represent a project with name, start date, priority, cost estimate, and completion percentage."""

    def __init__(self, name, start_date, priority, cost_estimate, completion_percentage):

        self.name = name
        self.start_date = start_date
        self.priority = priority
        self.cost_estimate = cost_estimate
        self.completion_percentage = completion_percentage

    def __str__(self):
        """Return a readable string representation of the project."""
        return (f"{self.name}, start: {self.start_date.strftime('%d/%m/%Y')}, "
                f"priority {self.priority}, estimate: ${self.cost_estimate:,.2f}, "
                f"completion: {self.completion_percentage}%")

    def __lt__(self, other):
        """Sort projects by priority (ascending)."""
        return self.priority < other.priority

    def is_completed(self):
        """Return True if the project is fully completed."""
        return self.completion_percentage == 100

    def update_completion(self, new_percentage):
        """
        Update the project's completion percentage.

        Args:
            new_percentage (int): New completion percentage.
        """
        self.completion_percentage = new_percentage

    def update_priority(self, new_priority):
        """
        Update the project's priority.

        Args:
            new_priority (int): New priority ranking.
        """
        self.priority = new_priority

    def starts_after(self, filter_date):
        """
        Return True if the project starts after the given date.

        Args:
            filter_date (date): Date to compare.
        """
        return self.start_date > filter_date
