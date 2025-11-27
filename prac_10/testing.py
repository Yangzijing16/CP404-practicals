"""
CP1404/CP5632 Practical 10
"""

import doctest
from prac_06.car import Car   # Change if your Car file is in a different folder


def repeat_string(s, n):
    """Return string s repeated n times, separated by spaces."""
    return " ".join([s] * n)
    # Example: repeat_string("hi", 2) -> "hi hi"


def is_long_word(word, length=5):
    """
    Return True if word is as long or longer than the given length.

    >>> is_long_word("not")
    False
    >>> is_long_word("supercalifrag")
    True
    >>> is_long_word("Python", 6)
    True
    """
    return len(word) >= length


def format_sentence(phrase):
    """
    Format phrase as a sentence:
    - First letter capitalised
    - Ends with a single period

    >>> format_sentence("hello")
    'Hello.'
    >>> format_sentence("It is an ex parrot.")
    'It is an ex parrot.'
    >>> format_sentence("   this is a test")
    'This is a test.'
    """
    phrase = phrase.strip()               # Remove leading/trailing spaces
    phrase = phrase[0].upper() + phrase[1:]   # Capitalise first letter

    if not phrase.endswith("."):
        phrase += "."

    return phrase


def run_tests():
    """Run assert tests."""
    # 1. repeat_string tests
    assert repeat_string("Python", 1) == "Python"
    assert repeat_string("hi", 2) == "hi hi"       # originally failed → now passes

    # 2. Car odometer test (provided)
    car = Car()
    assert car._odometer == 0, "Odometer is not initialised to 0"

    # 3. Car fuel tests (required by TODO #2)
    default_fuel_car = Car()              # should default to fuel=0
    assert default_fuel_car.fuel == 0, "Default fuel should be 0"

    custom_fuel_car = Car(fuel=10)
    assert custom_fuel_car.fuel == 10, "Fuel should be set to 10 when passed in"

    print("All assert tests passed!")


run_tests()

# 4. Run doctests
doctest.testmod()
