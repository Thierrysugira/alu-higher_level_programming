#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Defines the unit tests for the function max_integer."""

    def test_ordered_list(self):
        """The max of an ordered list is the last element."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        """The max of an unordered list."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """The max is the first element."""
        self.assertEqual(max_integer([4, 3, 2, 1]), 4)

    def test_max_in_middle(self):
        """The max is in the middle of the list."""
        self.assertEqual(max_integer([1, 2, 9, 3, 4]), 9)

    def test_max_at_end(self):
        """The max is the last element."""
        self.assertEqual(max_integer([3, 1, 2, 10]), 10)

    def test_one_element(self):
        """A list with one element."""
        self.assertEqual(max_integer([7]), 7)

    def test_empty_list(self):
        """An empty list returns None."""
        self.assertIsNone(max_integer([]))

    def test_no_argument(self):
        """The default argument is an empty list."""
        self.assertIsNone(max_integer())

    def test_negative_numbers(self):
        """A list of negative numbers."""
        self.assertEqual(max_integer([-5, -2, -9, -1]), -1)

    def test_positive_and_negative(self):
        """A list of positive and negative numbers."""
        self.assertEqual(max_integer([-10, 5, -3, 0, 2]), 5)

    def test_zero(self):
        """A list with only zeros."""
        self.assertEqual(max_integer([0, 0, 0]), 0)

    def test_all_equal(self):
        """A list where every element is the same."""
        self.assertEqual(max_integer([3, 3, 3, 3]), 3)

    def test_duplicated_max(self):
        """The max appears more than once."""
        self.assertEqual(max_integer([1, 8, 2, 8, 3]), 8)

    def test_big_numbers(self):
        """A list with very big numbers."""
        self.assertEqual(max_integer([10 ** 20, 5, 10 ** 21]), 10 ** 21)

    def test_floats(self):
        """A list of floats."""
        self.assertEqual(max_integer([1.5, 2.5, 0.5]), 2.5)

    def test_int_and_float(self):
        """A list with integers and floats."""
        self.assertEqual(max_integer([1, 2.5, 2]), 2.5)

    def test_infinity(self):
        """A list with infinity."""
        self.assertEqual(max_integer([1, float('inf'), 5]), float('inf'))

    def test_strings(self):
        """A list of strings returns the greatest string."""
        self.assertEqual(max_integer(["a", "c", "b"]), "c")

    def test_tuple(self):
        """A tuple works like a list."""
        self.assertEqual(max_integer((1, 5, 3)), 5)

    def test_string_argument(self):
        """A string is a sequence of characters."""
        self.assertEqual(max_integer("abc"), "c")

    def test_list_does_not_change(self):
        """The list is not modified."""
        data = [3, 1, 2]
        max_integer(data)
        self.assertEqual(data, [3, 1, 2])

    def test_none(self):
        """None has no length."""
        with self.assertRaises(TypeError):
            max_integer(None)

    def test_integer_argument(self):
        """An integer has no length."""
        with self.assertRaises(TypeError):
            max_integer(5)

    def test_mixed_types(self):
        """Integers and strings cannot be compared."""
        with self.assertRaises(TypeError):
            max_integer([1, "a", 3])

    def test_none_in_list(self):
        """None cannot be compared with an integer."""
        with self.assertRaises(TypeError):
            max_integer([1, None, 3])

    def test_too_many_arguments(self):
        """The function takes at most one argument."""
        with self.assertRaises(TypeError):
            max_integer([1], [2])

    def test_documentation(self):
        """The module and the function are documented."""
        module = __import__('6-max_integer')
        self.assertTrue(len(module.__doc__) > 1)
        self.assertTrue(len(module.max_integer.__doc__) > 1)


if __name__ == '__main__':
    unittest.main()
