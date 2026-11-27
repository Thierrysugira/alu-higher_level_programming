#!/usr/bin/python3
"""Module for the Base class.

Defines the Base class, which manages the id attribute of all the
other classes of the project and handles their JSON serialization.
"""
import csv
import json


class Base:
    """Base class of the project.

    Attributes:
        __nb_objects (int): number of Base instances created without id.
    """

    __nb_objects = 0

    def __init__(self, id=None):
        """Initialize a new Base.

        Args:
            id (int): the id of the instance. If None, a new id is
                generated from the number of instances created so far.
        """
        if id is not None:
            self.id = id
        else:
            Base.__nb_objects += 1
            self.id = Base.__nb_objects

    @staticmethod
    def to_json_string(list_dictionaries):
        """Return the JSON string representation of list_dictionaries.

        Args:
            list_dictionaries (list): a list of dictionaries.
        """
        if list_dictionaries is None or len(list_dictionaries) == 0:
            return "[]"
        return json.dumps(list_dictionaries)

    @classmethod
    def save_to_file(cls, list_objs):
        """Write the JSON string representation of list_objs to a file.

        The file is named <Class name>.json and is overwritten if it
        already exists.

        Args:
            list_objs (list): a list of instances inheriting from Base.
        """
        if list_objs is None:
            list_objs = []
        filename = cls.__name__ + ".json"
        list_dicts = [obj.to_dictionary() for obj in list_objs]
        with open(filename, "w") as jsonfile:
            jsonfile.write(cls.to_json_string(list_dicts))

    @staticmethod
    def from_json_string(json_string):
        """Return the list represented by the JSON string json_string.

        Args:
            json_string (str): a JSON string representing a list of
                dictionaries.
        """
        if json_string is None or len(json_string) == 0:
            return []
        return json.loads(json_string)

    @classmethod
    def create(cls, **dictionary):
        """Return an instance with all its attributes already set.

        Args:
            **dictionary: the attributes of the new instance.
        """
        if cls.__name__ == "Rectangle":
            dummy = cls(1, 1)
        else:
            dummy = cls(1)
        dummy.update(**dictionary)
        return dummy

    @classmethod
    def load_from_file(cls):
        """Return a list of instances loaded from <Class name>.json.

        If the file doesn't exist, an empty list is returned.
        """
        filename = cls.__name__ + ".json"
        try:
            with open(filename, "r") as jsonfile:
                list_dicts = cls.from_json_string(jsonfile.read())
        except IOError:
            return []
        return [cls.create(**d) for d in list_dicts]

    @classmethod
    def _csv_fields(cls):
        """Return the ordered attribute names saved in a CSV row."""
        if cls.__name__ == "Rectangle":
            return ["id", "width", "height", "x", "y"]
        return ["id", "size", "x", "y"]

    @classmethod
    def save_to_file_csv(cls, list_objs):
        """Write the CSV representation of list_objs to a file.

        The file is named <Class name>.csv and is overwritten if it
        already exists. A Rectangle row is id,width,height,x,y and a
        Square row is id,size,x,y.

        Args:
            list_objs (list): a list of instances inheriting from Base.
        """
        if list_objs is None:
            list_objs = []
        fields = cls._csv_fields()
        filename = cls.__name__ + ".csv"
        with open(filename, "w", newline="") as csvfile:
            writer = csv.writer(csvfile)
            for obj in list_objs:
                dictionary = obj.to_dictionary()
                writer.writerow([dictionary[f] for f in fields])

    @classmethod
    def load_from_file_csv(cls):
        """Return a list of instances loaded from <Class name>.csv.

        If the file doesn't exist, an empty list is returned.
        """
        fields = cls._csv_fields()
        filename = cls.__name__ + ".csv"
        try:
            with open(filename, "r", newline="") as csvfile:
                rows = [row for row in csv.reader(csvfile) if row]
        except IOError:
            return []
        return [cls.create(**{f: int(v) for f, v in zip(fields, row)})
                for row in rows]
