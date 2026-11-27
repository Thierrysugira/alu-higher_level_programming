#!/usr/bin/python3
"""Unit tests for the Square class."""
import io
import unittest
from unittest import mock
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestSquare(unittest.TestCase):
    """Tests of the Square class."""

    def setUp(self):
        """Reset the id counter."""
        Base._Base__nb_objects = 0

    def test_inheritance(self):
        """Square inherits from Rectangle and Base."""
        self.assertTrue(issubclass(Square, Rectangle))
        self.assertIsInstance(Square(1), Base)

    def test_ids(self):
        """ids follow the Base logic."""
        self.assertEqual(Square(5).id, 1)
        self.assertEqual(Square(2, 2).id, 2)
        self.assertEqual(Square(3, 1, 3, 12).id, 12)

    def test_attributes(self):
        """Arguments are assigned to the right attributes."""
        s = Square(5, 1, 2, 3)
        self.assertEqual((s.size, s.x, s.y, s.id), (5, 1, 2, 3))
        self.assertEqual((s.width, s.height), (5, 5))

    def test_default_position(self):
        """x and y default to 0."""
        s = Square(5)
        self.assertEqual((s.x, s.y), (0, 0))

    def test_missing_size(self):
        """size is mandatory."""
        with self.assertRaises(TypeError):
            Square()

    def test_validation(self):
        """Validation is inherited from Rectangle."""
        with self.assertRaises(TypeError) as ctx:
            Square("1")
        self.assertEqual(str(ctx.exception), "width must be an integer")
        with self.assertRaises(ValueError) as ctx:
            Square(0)
        self.assertEqual(str(ctx.exception), "width must be > 0")
        with self.assertRaises(TypeError) as ctx:
            Square(1, "2")
        self.assertEqual(str(ctx.exception), "x must be an integer")
        with self.assertRaises(ValueError) as ctx:
            Square(1, 0, -1)
        self.assertEqual(str(ctx.exception), "y must be >= 0")

    def test_str(self):
        """__str__ gives the expected format."""
        self.assertEqual(str(Square(5)), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(Square(2, 2)), "[Square] (2) 2/0 - 2")
        self.assertEqual(str(Square(3, 1, 3)), "[Square] (3) 1/3 - 3")

    def test_area(self):
        """area is inherited from Rectangle."""
        self.assertEqual(Square(5).area(), 25)
        self.assertEqual(Square(2, 2).area(), 4)

    def test_display(self):
        """display is inherited from Rectangle."""
        with mock.patch("sys.stdout", new=io.StringIO()) as out:
            Square(2, 2).display()
        self.assertEqual(out.getvalue(), "  ##\n  ##\n")
        with mock.patch("sys.stdout", new=io.StringIO()) as out:
            Square(3, 1, 3).display()
        self.assertEqual(out.getvalue(), "\n\n\n ###\n ###\n ###\n")

    def test_size_getter_setter(self):
        """The size setter updates width and height."""
        s = Square(5)
        self.assertEqual(s.size, 5)
        s.size = 10
        self.assertEqual((s.size, s.width, s.height), (10, 10, 10))
        self.assertEqual(str(s), "[Square] (1) 0/0 - 10")

    def test_size_validation(self):
        """The size setter validates the value."""
        s = Square(5)
        with self.assertRaises(TypeError) as ctx:
            s.size = "9"
        self.assertEqual(str(ctx.exception), "width must be an integer")
        with self.assertRaises(ValueError) as ctx:
            s.size = -1
        self.assertEqual(str(ctx.exception), "width must be > 0")

    def test_update_args(self):
        """update assigns args in order."""
        s = Square(5)
        s.update(10)
        self.assertEqual(str(s), "[Square] (10) 0/0 - 5")
        s.update(1, 2)
        self.assertEqual(str(s), "[Square] (1) 0/0 - 2")
        s.update(1, 2, 3)
        self.assertEqual(str(s), "[Square] (1) 3/0 - 2")
        s.update(1, 2, 3, 4)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_extra_args(self):
        """Extra args are ignored."""
        s = Square(5)
        s.update(1, 2, 3, 4, 5, 6)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_kwargs(self):
        """update assigns kwargs by name."""
        s = Square(5)
        s.update(x=12)
        self.assertEqual(str(s), "[Square] (1) 12/0 - 5")
        s.update(size=7, y=1)
        self.assertEqual(str(s), "[Square] (1) 12/1 - 7")
        s.update(size=7, id=89, y=1)
        self.assertEqual(str(s), "[Square] (89) 12/1 - 7")

    def test_update_args_skip_kwargs(self):
        """kwargs are skipped if args is not empty."""
        s = Square(5)
        s.update(3, size=100)
        self.assertEqual(str(s), "[Square] (3) 0/0 - 5")

    def test_update_validation(self):
        """update uses the validation of the setters."""
        s = Square(5)
        with self.assertRaises(TypeError):
            s.update(1, "2")
        with self.assertRaises(ValueError):
            s.update(size=-1)

    def test_to_dictionary(self):
        """to_dictionary contains id, size, x and y."""
        s = Square(10, 2, 1, 7)
        d = s.to_dictionary()
        self.assertEqual(d, {"id": 7, "size": 10, "x": 2, "y": 1})
        self.assertIsInstance(d, dict)

    def test_to_dictionary_update(self):
        """A dictionary can be used with update."""
        s1 = Square(10, 2, 1)
        s2 = Square(1, 1)
        s2.update(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertNotEqual(s1, s2)


if __name__ == "__main__":
    unittest.main()
