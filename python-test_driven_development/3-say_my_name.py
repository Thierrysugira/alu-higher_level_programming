#!/usr/bin/python3
"""Module for printing a name.

Defines the function say_my_name(first_name, last_name="")
that prints a sentence with a first and a last name.
"""


def say_my_name(first_name, last_name=""):
    """Print My name is <first_name> <last_name>.

    first_name and last_name must be strings.
    """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
