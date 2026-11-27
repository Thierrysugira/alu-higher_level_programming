#!/usr/bin/python3
"""Module for adding integers.

Defines the function add_integer(a, b=98)
that adds two integers or floats.
"""


def add_integer(a, b=98):
    """Return the addition of a and b as an integer.

    a and b must be integers or floats; floats are cast to integers first."""
    if not isinstance(a, (int, float)):
        raise TypeError("a must be an integer")
    if not isinstance(b, (int, float)):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
