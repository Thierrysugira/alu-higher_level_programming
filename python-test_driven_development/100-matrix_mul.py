#!/usr/bin/python3
"""Module for matrix multiplication.

Defines the function matrix_mul(m_a, m_b) that multiplies two matrices.
"""


def matrix_mul(m_a, m_b):
    """Return the product of the matrices m_a and m_b.

    Both arguments must be non-empty rectangular lists of lists of
    integers or floats, and the number of columns of m_a must be equal
    to the number of rows of m_b.

    Raises:
        TypeError: if m_a or m_b is not a list, not a list of lists,
            contains something other than integers or floats, or has
            rows of different sizes.
        ValueError: if m_a or m_b is empty or the matrices can't be
            multiplied.
    """
    for matrix, name in ((m_a, "m_a"), (m_b, "m_b")):
        if not isinstance(matrix, list):
            raise TypeError("{} must be a list".format(name))
    for matrix, name in ((m_a, "m_a"), (m_b, "m_b")):
        if not all(isinstance(row, list) for row in matrix):
            raise TypeError("{} must be a list of lists".format(name))
    for matrix, name in ((m_a, "m_a"), (m_b, "m_b")):
        if len(matrix) == 0 or all(len(row) == 0 for row in matrix):
            raise ValueError("{} can't be empty".format(name))
    for matrix, name in ((m_a, "m_a"), (m_b, "m_b")):
        for row in matrix:
            for item in row:
                if not isinstance(item, (int, float)):
                    raise TypeError(
                        "{} should contain only integers or floats"
                        .format(name))
    for matrix, name in ((m_a, "m_a"), (m_b, "m_b")):
        if any(len(row) != len(matrix[0]) for row in matrix):
            raise TypeError(
                "each row of {} must be of the same size".format(name))

    if len(m_a[0]) != len(m_b):
        raise ValueError("m_a and m_b can't be multiplied")

    return [[sum(m_a[i][k] * m_b[k][j] for k in range(len(m_b)))
             for j in range(len(m_b[0]))]
            for i in range(len(m_a))]
