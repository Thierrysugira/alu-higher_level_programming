#!/usr/bin/python3
"""Unit tests for the Rectangle class."""
import io
import unittest
from unittest import mock
from models.base import Base
from models.rectangle import Rectangle


def display_of(rect):
    """Return what rect.display() prints."""
    with mock.patch("sys.stdout", new=io.StringIO()) as out:
        rect.display()
    return out.getvalue()


class TestRectangle(unittest.TestCase):
    """Tests of the Rectangle class."""

    def setUp(self):
        """Reset the id counter."""
        Base._Base__nb_objects = 0

    def test_inheritance(self):
        """Rectangle inherits from Base."""
        self.assertTrue(issubclass(Rectangle, Base))
        self.assertIsInstance(Rectangle(1, 1), Base)

    def test_ids(self):
        """ids follow the Base logic."""
        self.assertEqual(Rectangle(10, 2).id, 1)
        self.assertEqual(Rectangle(2, 10).id, 2)
        self.assertEqual(Rectangle(10, 2, 0, 0, 12).id, 12)

    def test_attributes(self):
        """Arguments are assigned to the right attributes."""
        r = Rectangle(1, 2, 3, 4, 5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id),
                         (1, 2, 3, 4, 5))

    def test_default_position(self):
        """x and y default to 0."""
        r = Rectangle(1, 2)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_setters(self):
        """Setters assign valid values."""
        r = Rectangle(1, 1)
        r.width = 5
        r.height = 6
        r.x = 7
        r.y = 8
        self.assertEqual((r.width, r.height, r.x, r.y), (5, 6, 7, 8))

    def test_private_attributes(self):
        """Attributes are private."""
        r = Rectangle(1, 2, 3, 4)
        self.assertEqual(r._Rectangle__width, 1)
        self.assertEqual(r._Rectangle__height, 2)
        self.assertEqual(r._Rectangle__x, 3)
        self.assertEqual(r._Rectangle__y, 4)

    def test_missing_arguments(self):
        """width and height are mandatory."""
        with self.assertRaises(TypeError):
            Rectangle()
        with self.assertRaises(TypeError):
            Rectangle(1)

    def test_width_type(self):
        """A non integer width raises TypeError."""
        for bad in ("2", 2.5, None, True, [1], {}, (1,), {1}):
            with self.assertRaises(TypeError) as ctx:
                Rectangle(bad, 2)
            self.assertEqual(str(ctx.exception),
                             "width must be an integer")

    def test_height_type(self):
        """A non integer height raises TypeError."""
        with self.assertRaises(TypeError) as ctx:
            Rectangle(10, "2")
        self.assertEqual(str(ctx.exception), "height must be an integer")

    def test_x_type(self):
        """A non integer x raises TypeError."""
        r = Rectangle(10, 2)
        with self.assertRaises(TypeError) as ctx:
            r.x = {}
        self.assertEqual(str(ctx.exception), "x must be an integer")

    def test_y_type(self):
        """A non integer y raises TypeError."""
        with self.assertRaises(TypeError) as ctx:
            Rectangle(10, 2, 3, "1")
        self.assertEqual(str(ctx.exception), "y must be an integer")

    def test_width_value(self):
        """A width <= 0 raises ValueError."""
        for bad in (0, -10):
            with self.assertRaises(ValueError) as ctx:
                Rectangle(bad, 2)
            self.assertEqual(str(ctx.exception), "width must be > 0")
        r = Rectangle(10, 2)
        with self.assertRaises(ValueError) as ctx:
            r.width = -10
        self.assertEqual(str(ctx.exception), "width must be > 0")

    def test_height_value(self):
        """A height <= 0 raises ValueError."""
        for bad in (0, -1):
            with self.assertRaises(ValueError) as ctx:
                Rectangle(1, bad)
            self.assertEqual(str(ctx.exception), "height must be > 0")

    def test_x_value(self):
        """A negative x raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            Rectangle(1, 1, -1)
        self.assertEqual(str(ctx.exception), "x must be >= 0")

    def test_y_value(self):
        """A negative y raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            Rectangle(10, 2, 3, -1)
        self.assertEqual(str(ctx.exception), "y must be >= 0")

    def test_zero_position(self):
        """x and y can be 0."""
        r = Rectangle(1, 1, 0, 0)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_validation_order(self):
        """width is validated before height."""
        with self.assertRaises(TypeError) as ctx:
            Rectangle("a", "b")
        self.assertEqual(str(ctx.exception), "width must be an integer")
        with self.assertRaises(ValueError) as ctx:
            Rectangle(-1, "b")
        self.assertEqual(str(ctx.exception), "width must be > 0")
        with self.assertRaises(TypeError) as ctx:
            Rectangle(1, "b")
        self.assertEqual(str(ctx.exception), "height must be an integer")

    def test_area(self):
        """area returns width * height."""
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def test_area_after_change(self):
        """area follows the attributes."""
        r = Rectangle(3, 2)
        r.width = 10
        self.assertEqual(r.area(), 20)

    def test_str(self):
        """__str__ gives the expected format."""
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)),
                         "[Rectangle] (1) 1/0 - 5/5")

    def test_display(self):
        """display prints the rectangle."""
        self.assertEqual(display_of(Rectangle(4, 2)), "####\n####\n")
        self.assertEqual(display_of(Rectangle(1, 1)), "#\n")

    def test_display_position(self):
        """display takes x and y into account."""
        self.assertEqual(display_of(Rectangle(2, 3, 2, 2)),
                         "\n\n  ##\n  ##\n  ##\n")
        self.assertEqual(display_of(Rectangle(3, 2, 1, 0)),
                         " ###\n ###\n")

    def test_update_args(self):
        """update assigns args in order."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 10/10")
        r.update(89, 2)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")
        r.update(89, 2, 3)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/3")
        r.update(89, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 4/10 - 2/3")
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_extra_args(self):
        """Extra args are ignored."""
        r = Rectangle(1, 1)
        r.update(1, 2, 3, 4, 5, 6, 7)
        self.assertEqual(str(r), "[Rectangle] (1) 4/5 - 2/3")

    def test_update_no_args(self):
        """update without arguments changes nothing."""
        r = Rectangle(1, 2, 3, 4, 5)
        r.update()
        self.assertEqual(str(r), "[Rectangle] (5) 3/4 - 1/2")

    def test_update_kwargs(self):
        """update assigns kwargs by name."""
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/1")
        r.update(width=1, x=2)
        self.assertEqual(str(r), "[Rectangle] (1) 2/10 - 1/1")
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")
        r.update(x=1, height=2, y=3, width=4)
        self.assertEqual(str(r), "[Rectangle] (89) 1/3 - 4/2")

    def test_update_args_skip_kwargs(self):
        """kwargs are skipped if args is not empty."""
        r = Rectangle(1, 1, 0, 0, 1)
        r.update(5, width=100)
        self.assertEqual(str(r), "[Rectangle] (5) 0/0 - 1/1")

    def test_update_unknown_kwarg(self):
        """Unknown kwargs are ignored."""
        r = Rectangle(1, 1, 0, 0, 1)
        r.update(foo=3)
        self.assertEqual(str(r), "[Rectangle] (1) 0/0 - 1/1")

    def test_update_validation(self):
        """update uses the validation of the setters."""
        r = Rectangle(1, 1)
        with self.assertRaises(TypeError):
            r.update(1, "2")
        with self.assertRaises(ValueError):
            r.update(height=-1)

    def test_to_dictionary(self):
        """to_dictionary contains all the attributes."""
        r = Rectangle(10, 2, 1, 9, 7)
        d = r.to_dictionary()
        self.assertEqual(d, {"id": 7, "width": 10, "height": 2,
                             "x": 1, "y": 9})
        self.assertIsInstance(d, dict)

    def test_to_dictionary_update(self):
        """A dictionary can be used with update."""
        r1 = Rectangle(10, 2, 1, 9)
        r2 = Rectangle(1, 1)
        r2.update(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)
        self.assertNotEqual(r1, r2)


if __name__ == "__main__":
    unittest.main()
