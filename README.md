# Ideal Functions

Written assignment for the IU module Programming with Python (DLMDSPWP01).

The program reads four training functions and fifty ideal functions from CSV
files, chooses the ideal function that best fits each training function by
least squares, and maps test points to those four ideal functions using the
largest training deviation multiplied by the square root of two. The data and
results are stored in a SQLite database and plotted with Bokeh.

## Project structure

- `ideal_fit/datasets.py`: CSV loading and column checks (base class and subclasses)
- `ideal_fit/exceptions.py`: custom exceptions
- `ideal_fit/database.py`: SQLite storage with SQLAlchemy
- `ideal_fit/selector.py`: least squares selection of ideal functions
- `ideal_fit/mapper.py`: mapping of test points
- `ideal_fit/plots.py`: Bokeh charts
- `tests/`: unit tests
- `data/`: input CSV files

## How to run

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

This creates `ideal_functions.db` and `results.html`.

## Tests

```
python -m unittest discover tests -v
```