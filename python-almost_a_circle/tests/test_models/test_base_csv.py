#!/usr/bin/python3
"""Unit tests for the CSV methods of the Base class."""
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestBaseCsv(unittest.TestCase):
    """Tests of save_to_file_csv and load_from_file_csv."""

    def setUp(self):
        """Reset the id counter and remove the CSV files."""
        Base._Base__nb_objects = 0
        self.tearDown()

    def tearDown(self):
        """Remove the CSV files created by the tests."""
        for name in ("Base.csv", "Rectangle.csv", "Square.csv"):
            if os.path.exists(name):
                os.remove(name)

    @staticmethod
    def read(name):
        """Return the content of a file."""
        with open(name, encoding="utf-8") as f:
            return f.read()

    def test_save_rectangles(self):
        """Rectangle rows are id,width,height,x,y."""
        Rectangle.save_to_file_csv([Rectangle(10, 7, 2, 8),
                                    Rectangle(2, 4)])
        self.assertEqual(self.read("Rectangle.csv"),
                         "1,10,7,2,8\n2,2,4,0,0\n")

    def test_save_squares(self):
        """Square rows are id,size,x,y."""
        Square.save_to_file_csv([Square(5), Square(7, 9, 1)])
        self.assertEqual(self.read("Square.csv"), "1,5,0,0\n2,7,9,1\n")

    def test_file_names(self):
        """The file is named after the class."""
        Rectangle.save_to_file_csv([Rectangle(1, 1)])
        Square.save_to_file_csv([Square(1)])
        self.assertTrue(os.path.exists("Rectangle.csv"))
        self.assertTrue(os.path.exists("Square.csv"))

    def test_save_none(self):
        """None creates an empty file."""
        Rectangle.save_to_file_csv(None)
        self.assertEqual(self.read("Rectangle.csv"), "")

    def test_save_empty_list(self):
        """An empty list creates an empty file."""
        Square.save_to_file_csv([])
        self.assertEqual(self.read("Square.csv"), "")

    def test_save_overwrites(self):
        """An existing file is overwritten."""
        Rectangle.save_to_file_csv([Rectangle(1, 2, 3, 4, 5)])
        Rectangle.save_to_file_csv([Rectangle(6, 7, 8, 9, 10)])
        self.assertEqual(self.read("Rectangle.csv"), "10,6,7,8,9\n")

    def test_save_one_object(self):
        """A list with one object makes one row."""
        Square.save_to_file_csv([Square(3, 1, 2, 9)])
        self.assertEqual(self.read("Square.csv"), "9,3,1,2\n")

    def test_save_base_none(self):
        """Base can save None."""
        Base.save_to_file_csv(None)
        self.assertEqual(self.read("Base.csv"), "")

    def test_save_no_argument(self):
        """The list_objs argument is required."""
        with self.assertRaises(TypeError):
            Rectangle.save_to_file_csv()

    def test_save_too_many_arguments(self):
        """Only one argument is accepted."""
        with self.assertRaises(TypeError):
            Rectangle.save_to_file_csv([], [])

    def test_save_wrong_objects(self):
        """Objects without to_dictionary cannot be saved."""
        with self.assertRaises(AttributeError):
            Rectangle.save_to_file_csv([1, 2])

    def test_load_missing_file(self):
        """A missing file gives an empty list."""
        self.assertEqual(Rectangle.load_from_file_csv(), [])
        self.assertEqual(Square.load_from_file_csv(), [])

    def test_load_empty_file(self):
        """An empty file gives an empty list."""
        Rectangle.save_to_file_csv(None)
        self.assertEqual(Rectangle.load_from_file_csv(), [])

    def test_load_rectangles(self):
        """Rectangles are rebuilt with the same attributes."""
        Rectangle.save_to_file_csv([Rectangle(10, 7, 2, 8),
                                    Rectangle(2, 4)])
        loaded = Rectangle.load_from_file_csv()
        self.assertEqual(len(loaded), 2)
        self.assertEqual(str(loaded[0]), "[Rectangle] (1) 2/8 - 10/7")
        self.assertEqual(str(loaded[1]), "[Rectangle] (2) 0/0 - 2/4")

    def test_load_squares(self):
        """Squares are rebuilt with the same attributes."""
        Square.save_to_file_csv([Square(5), Square(7, 9, 1)])
        loaded = Square.load_from_file_csv()
        self.assertEqual(len(loaded), 2)
        self.assertEqual(str(loaded[0]), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(loaded[1]), "[Square] (2) 9/1 - 7")

    def test_load_types(self):
        """The loaded instances are of the class that loads them."""
        Rectangle.save_to_file_csv([Rectangle(1, 2)])
        Square.save_to_file_csv([Square(3)])
        self.assertIs(type(Rectangle.load_from_file_csv()[0]), Rectangle)
        self.assertIs(type(Square.load_from_file_csv()[0]), Square)

    def test_load_returns_new_objects(self):
        """The loaded instances are new objects, not the saved ones."""
        r1 = Rectangle(3, 5, 1)
        Rectangle.save_to_file_csv([r1])
        r2 = Rectangle.load_from_file_csv()[0]
        self.assertIsNot(r1, r2)
        self.assertEqual(r1.to_dictionary(), r2.to_dictionary())

    def test_round_trip_dictionaries(self):
        """Saving then loading keeps every attribute."""
        originals = [Rectangle(1, 2, 3, 4, 50), Rectangle(9, 8, 0, 0, 60)]
        Rectangle.save_to_file_csv(originals)
        loaded = Rectangle.load_from_file_csv()
        self.assertEqual([o.to_dictionary() for o in originals],
                         [o.to_dictionary() for o in loaded])

    def test_load_square_round_trip(self):
        """Squares keep their size, position and id."""
        originals = [Square(4, 3, 2, 77)]
        Square.save_to_file_csv(originals)
        loaded = Square.load_from_file_csv()
        self.assertEqual(originals[0].to_dictionary(),
                         loaded[0].to_dictionary())

    def test_load_ignores_blank_lines(self):
        """Blank lines are skipped."""
        with open("Square.csv", "w", encoding="utf-8") as f:
            f.write("1,5,0,0\n\n2,7,9,1\n")
        self.assertEqual(len(Square.load_from_file_csv()), 2)

    def test_load_without_final_newline(self):
        """A last row without a new line is read."""
        with open("Rectangle.csv", "w", encoding="utf-8") as f:
            f.write("3,4,5,1,2")
        loaded = Rectangle.load_from_file_csv()
        self.assertEqual(str(loaded[0]), "[Rectangle] (3) 1/2 - 4/5")

    def test_load_windows_line_endings(self):
        """Rows ending with a carriage return are read."""
        with open("Square.csv", "w", newline="", encoding="utf-8") as f:
            f.write("1,5,0,0\r\n2,7,9,1\r\n")
        self.assertEqual(len(Square.load_from_file_csv()), 2)

    def test_load_invalid_row(self):
        """A row that is not made of integers cannot be loaded."""
        with open("Square.csv", "w", encoding="utf-8") as f:
            f.write("1,a,0,0\n")
        with self.assertRaises(ValueError):
            Square.load_from_file_csv()

    def test_load_invalid_value(self):
        """A value that fails the validation of the class is rejected."""
        with open("Square.csv", "w", encoding="utf-8") as f:
            f.write("1,-5,0,0\n")
        with self.assertRaises(ValueError):
            Square.load_from_file_csv()

    def test_load_with_argument(self):
        """The method takes no argument."""
        with self.assertRaises(TypeError):
            Rectangle.load_from_file_csv(1)


if __name__ == "__main__":
    unittest.main()
