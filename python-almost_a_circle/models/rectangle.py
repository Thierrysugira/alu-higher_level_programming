#!/usr/bin/python3
"""Module for the Rectangle class."""
from models.base import Base


class Rectangle(Base):
    """A rectangle, defined by its size and its position."""

    def __init__(self, width, height, x=0, y=0, id=None):
        """Initialize a new Rectangle.

        Args:
            width (int): the width of the rectangle.
            height (int): the height of the rectangle.
            x (int): the x position of the rectangle.
            y (int): the y position of the rectangle.
            id (int): the id of the rectangle.
        """
        super().__init__(id)
        self.width = width
        self.height = height
        self.x = x
        self.y = y

    @staticmethod
    def _validate(name, value, strict):
        """Validate an attribute value.

        Args:
            name (str): the name of the attribute.
            value: the value to validate.
            strict (bool): True if the value must be > 0, False if it
                must be >= 0.
        """
        if type(value) is not int:
            raise TypeError("{} must be an integer".format(name))
        if strict and value <= 0:
            raise ValueError("{} must be > 0".format(name))
        if not strict and value < 0:
            raise ValueError("{} must be >= 0".format(name))

    @property
    def width(self):
        """Get or set the width of the rectangle."""
        return self.__width

    @width.setter
    def width(self, value):
        self._validate("width", value, True)
        self.__width = value

    @property
    def height(self):
        """Get or set the height of the rectangle."""
        return self.__height

    @height.setter
    def height(self, value):
        self._validate("height", value, True)
        self.__height = value

    @property
    def x(self):
        """Get or set the x position of the rectangle."""
        return self.__x

    @x.setter
    def x(self, value):
        self._validate("x", value, False)
        self.__x = value

    @property
    def y(self):
        """Get or set the y position of the rectangle."""
        return self.__y

    @y.setter
    def y(self, value):
        self._validate("y", value, False)
        self.__y = value

    def area(self):
        """Return the area of the rectangle."""
        return self.width * self.height

    def display(self):
        """Print the rectangle with the character #, using x and y."""
        print("\n" * self.y, end="")
        for _ in range(self.height):
            print(" " * self.x + "#" * self.width)

    def __str__(self):
        """Return [Rectangle] (<id>) <x>/<y> - <width>/<height>."""
        return "[Rectangle] ({}) {}/{} - {}/{}".format(
            self.id, self.x, self.y, self.width, self.height)

    def update(self, *args, **kwargs):
        """Assign attributes to the rectangle.

        Args:
            *args: the values of id, width, height, x and y, in this
                order.
            **kwargs: the attributes as key/value pairs. Skipped if
                args is not empty.
        """
        attrs = ["id", "width", "height", "x", "y"]
        if args:
            for attr, value in zip(attrs, args):
                setattr(self, attr, value)
        else:
            for key, value in kwargs.items():
                if key in attrs:
                    setattr(self, key, value)

    def to_dictionary(self):
        """Return the dictionary representation of the rectangle."""
        return {"id": self.id, "width": self.width, "height": self.height,
                "x": self.x, "y": self.y}
