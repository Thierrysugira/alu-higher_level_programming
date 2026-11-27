#!/usr/bin/python3
"""Module for printing a square.

Defines the function print_square(size)
that prints a square with the character #.
"""


def print_square(size):
    """Print a square of size by size with the character #.

    size must be an integer greater than or equal to 0.
    """
    if not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")
    for _ in range(size):
        print("#" * size)
