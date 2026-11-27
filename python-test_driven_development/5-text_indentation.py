#!/usr/bin/python3
"""Module for indenting text.

Defines the function text_indentation(text)
that prints a text with 2 new lines after ., ? and :
"""


def text_indentation(text):
    """Print text with 2 new lines after each '.', '?' and ':'.

    There is no space at the beginning or at the end of a printed line.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    line = ""
    for char in text:
        line += char
        if char in ".?:":
            print(line.strip(" "), end="\n\n")
            line = ""
    print(line.strip(" "), end="")
