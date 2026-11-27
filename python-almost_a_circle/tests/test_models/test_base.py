#!/usr/bin/python3
"""Unit tests for the Base class."""
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestBase(unittest.TestCase):
    """Tests of the Base class."""

    def setUp(self):
        """Reset the id counter and remove the JSON files."""
        Base._Base__nb_objects = 0
        self.tearDown()

    def tearDown(self):
        """Remove the JSON files created by the tests."""
        for name in ("Base.json", "Rectangle.json", "Square.json",
                     "Rectangle.csv", "Square.csv"):
            if os.path.exists(name):
                os.remove(name)

    def test_auto_ids(self):
        """ids are incremented for each instance without id."""
        self.assertEqual(Base().id, 1)
        self.assertEqual(Base().id, 2)
        self.assertEqual(Base().id, 3)

    def test_given_id(self):
        """A given id is used and doesn't change the counter."""
        self.assertEqual(Base(12).id, 12)
        self.assertEqual(Base().id, 1)

    def test_other_id_values(self):
        """Any given id value is kept as is."""
        self.assertEqual(Base(0).id, 0)
        self.assertEqual(Base(-4).id, -4)
        self.assertEqual(Base("id").id, "id")

    def test_none_id(self):
        """An id of None generates a new id."""
        self.assertEqual(Base(None).id, 1)

    def test_to_json_string_none(self):
        """None gives an empty list string."""
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        """An empty list gives an empty list string."""
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string(self):
        """A list of dictionaries gives its JSON string."""
        d = [{"id": 1, "width": 10}]
        self.assertEqual(Base.to_json_string(d), '[{"id": 1, "width": 10}]')
        self.assertIsInstance(Base.to_json_string(d), str)

    def test_from_json_string_none(self):
        """None gives an empty list."""
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        """An empty string gives an empty list."""
        self.assertEqual(Base.from_json_string(""), [])
        self.assertEqual(Base.from_json_string("[]"), [])

    def test_from_json_string(self):
        """A JSON string gives the list it represents."""
        s = '[{"id": 89, "width": 10}, {"id": 7, "width": 1}]'
        self.assertEqual(Base.from_json_string(s),
                         [{"id": 89, "width": 10}, {"id": 7, "width": 1}])

    def test_json_round_trip(self):
        """to_json_string and from_json_string are inverse."""
        d = [{"id": 1, "x": 2}, {"id": 2, "x": 3}]
        self.assertEqual(Base.from_json_string(Base.to_json_string(d)), d)

    def test_save_to_file_rectangles(self):
        """Rectangles are saved in Rectangle.json."""
        r1 = Rectangle(10, 7, 2, 8, 1)
        r2 = Rectangle(2, 4, 0, 0, 2)
        Rectangle.save_to_file([r1, r2])
        with open("Rectangle.json") as f:
            content = Base.from_json_string(f.read())
        self.assertEqual(content, [r1.to_dictionary(), r2.to_dictionary()])

    def test_save_to_file_squares(self):
        """Squares are saved in Square.json."""
        s1 = Square(5, 1, 2, 3)
        Square.save_to_file([s1])
        with open("Square.json") as f:
            content = Base.from_json_string(f.read())
        self.assertEqual(content, [s1.to_dictionary()])

    def test_save_to_file_none(self):
        """None is saved as an empty list."""
        Rectangle.save_to_file(None)
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        """An empty list is saved as an empty list."""
        Square.save_to_file([])
        with open("Square.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_overwrites(self):
        """An existing file is overwritten."""
        Rectangle.save_to_file([Rectangle(1, 2, 0, 0, 1)])
        Rectangle.save_to_file([Rectangle(3, 4, 0, 0, 2)])
        with open("Rectangle.json") as f:
            content = Base.from_json_string(f.read())
        self.assertEqual(len(content), 1)
        self.assertEqual(content[0]["id"], 2)

    def test_load_from_file_missing(self):
        """A missing file gives an empty list."""
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_rectangles(self):
        """Rectangles are loaded as new Rectangle instances."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        loaded = Rectangle.load_from_file()
        self.assertEqual(len(loaded), 2)
        for old, new in zip([r1, r2], loaded):
            self.assertIsInstance(new, Rectangle)
            self.assertIsNot(old, new)
            self.assertEqual(str(old), str(new))

    def test_load_from_file_squares(self):
        """Squares are loaded as new Square instances."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file([s1, s2])
        loaded = Square.load_from_file()
        self.assertEqual(len(loaded), 2)
        for old, new in zip([s1, s2], loaded):
            self.assertIsInstance(new, Square)
            self.assertEqual(str(old), str(new))

    def test_create_rectangle(self):
        """create returns a Rectangle with the given attributes."""
        r1 = Rectangle(3, 5, 1)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertIsInstance(r2, Rectangle)
        self.assertIsNot(r1, r2)
        self.assertEqual(str(r1), str(r2))
        self.assertNotEqual(r1, r2)

    def test_create_square(self):
        """create returns a Square with the given attributes."""
        s1 = Square(3, 1, 2)
        s2 = Square.create(**s1.to_dictionary())
        self.assertIsInstance(s2, Square)
        self.assertEqual(str(s1), str(s2))

    def test_create_partial(self):
        """create only sets the given attributes."""
        r = Rectangle.create(width=4, height=5)
        self.assertEqual((r.width, r.height, r.x, r.y), (4, 5, 0, 0))

    def test_ids_after_load(self):
        """The dummy instances of create consume ids."""
        Rectangle.save_to_file([Rectangle(1, 1), Rectangle(2, 2)])
        Rectangle.load_from_file()
        self.assertEqual(Square(1).id, 5)

    def test_save_to_file_csv_rectangles(self):
        """Rectangles are saved in Rectangle.csv."""
        Rectangle.save_to_file_csv([Rectangle(10, 7, 2, 8, 1),
                                    Rectangle(2, 4, 0, 0, 2)])
        with open("Rectangle.csv") as f:
            self.assertEqual(f.read().split(), ["1,10,7,2,8", "2,2,4,0,0"])

    def test_save_to_file_csv_squares(self):
        """Squares are saved in Square.csv."""
        Square.save_to_file_csv([Square(5, 1, 2, 3)])
        with open("Square.csv") as f:
            self.assertEqual(f.read().split(), ["3,5,1,2"])

    def test_save_to_file_csv_none(self):
        """None and an empty list give an empty file."""
        Rectangle.save_to_file_csv(None)
        with open("Rectangle.csv") as f:
            self.assertEqual(f.read(), "")
        Square.save_to_file_csv([])
        with open("Square.csv") as f:
            self.assertEqual(f.read(), "")

    def test_save_to_file_csv_overwrites(self):
        """An existing CSV file is overwritten."""
        Rectangle.save_to_file_csv([Rectangle(1, 2, 0, 0, 1)])
        Rectangle.save_to_file_csv([Rectangle(3, 4, 0, 0, 2)])
        with open("Rectangle.csv") as f:
            self.assertEqual(f.read().split(), ["2,3,4,0,0"])

    def test_load_from_file_csv_missing(self):
        """A missing CSV file gives an empty list."""
        self.assertEqual(Rectangle.load_from_file_csv(), [])
        self.assertEqual(Square.load_from_file_csv(), [])

    def test_load_from_file_csv_empty(self):
        """An empty CSV file gives an empty list."""
        Rectangle.save_to_file_csv([])
        self.assertEqual(Rectangle.load_from_file_csv(), [])

    def test_csv_round_trip_rectangles(self):
        """Rectangles survive a CSV save and load."""
        rects = [Rectangle(10, 7, 2, 8), Rectangle(2, 4)]
        Rectangle.save_to_file_csv(rects)
        loaded = Rectangle.load_from_file_csv()
        self.assertEqual(len(loaded), 2)
        for old, new in zip(rects, loaded):
            self.assertIsInstance(new, Rectangle)
            self.assertIsNot(old, new)
            self.assertEqual(str(old), str(new))

    def test_csv_round_trip_squares(self):
        """Squares survive a CSV save and load."""
        squares = [Square(5), Square(7, 9, 1)]
        Square.save_to_file_csv(squares)
        loaded = Square.load_from_file_csv()
        self.assertEqual(len(loaded), 2)
        for old, new in zip(squares, loaded):
            self.assertIsInstance(new, Square)
            self.assertEqual(str(old), str(new))


if __name__ == "__main__":
    unittest.main()
