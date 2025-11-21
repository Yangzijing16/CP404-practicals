"""Module for UnreliableCar class - a car that may fail to drive."""

from car import Car
import random


class UnreliableCar(Car):
    """Represent a car that drives unreliably based on a reliability percentage."""

    def __init__(self, name: str, fuel: float, reliability: float):
        """Initialise an UnreliableCar.

        Args:
            name (str): Name of the car
            fuel (float): Initial fuel
            reliability (float): Percentage chance (0-100) the car will drive
        """
        super().__init__(name, fuel)
        self.reliability = reliability

    def drive(self, distance: float) -> float:
        """Drive the car only if random chance is below reliability.

        Returns 0 if the car fails to start.
        """
        if random.uniform(0, 100) < self.reliability:
            return super().drive(distance)
        return 0.0

    def __str__(self):
        """Return string representation including reliability."""
        return f"{super().__str__()}, reliability={self.reliability:.1f}%"