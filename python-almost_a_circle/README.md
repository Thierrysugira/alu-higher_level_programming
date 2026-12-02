# python-almost_a_circle

A small project about classes, inheritance, JSON serialization and unit tests.

| File | Description |
|---|---|
| `models/base.py` | `Base` class: manages `id` and the JSON/file helpers (`to_json_string`, `from_json_string`, `save_to_file`, `load_from_file`, `create`, `save_to_file_csv`, `load_from_file_csv`) |
| `models/rectangle.py` | `Rectangle` class (inherits from `Base`): validated attributes, `area`, `display`, `update`, `to_dictionary` |
| `models/square.py` | `Square` class (inherits from `Rectangle`): `size`, `update`, `to_dictionary` |
| `tests/test_models/` | Unit tests for the three classes |

Run the tests from this directory:

```
python3 -m unittest discover tests
```

## CSV serialization (advanced)

`Base.save_to_file_csv(list_objs)` and `Base.load_from_file_csv()` save and
load instances in `<Class name>.csv`:

- Rectangle: `<id>,<width>,<height>,<x>,<y>`
- Square: `<id>,<size>,<x>,<y>`
