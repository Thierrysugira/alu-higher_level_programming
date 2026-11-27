#!/usr/bin/python3
"""Module for dividing a matrix.

Defines the function matrix_divided(matrix, div)
that divides every element of a matrix by a number.
"""


def matrix_divided(matrix, div):
    """Return a new matrix with every element divided by div.

    The matrix must be a list of lists of integers or floats, and every
    row must have the same size. Results are rounded to 2 decimal places.
    """
    error = "matrix must be a matrix (list of lists) of integers/floats"
    if not isinstance(matrix, list) or len(matrix) == 0:
        raise TypeError(error)
    for row in matrix:
        if not isinstance(row, list) or len(row) == 0:
            raise TypeError(error)
        for element in row:
            if not isinstance(element, (int, float)):
                raise TypeError(error)
    if any(len(row) != len(matrix[0]) for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")
    if not isinstance(div, (int, float)):
        raise TypeError("div must be a number")
    if div == 0:
        raise ZeroDivisionError("division by zero")
    return [[round(element / div, 2) for element in row] for row in matrix]
