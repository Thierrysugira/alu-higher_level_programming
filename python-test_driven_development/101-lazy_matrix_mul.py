#!/usr/bin/python3
"""Module for matrix multiplication using NumPy.

Defines the function lazy_matrix_mul(m_a, m_b) that multiplies two
matrices with the help of the NumPy module.
"""
import numpy as np


def lazy_matrix_mul(m_a, m_b):
    """Return the product of the matrices m_a and m_b using NumPy."""
    return np.matmul(m_a, m_b)
