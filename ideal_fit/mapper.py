"""Maps each test point to one of the four chosen ideal functions."""

import math

import pandas as pd


def map_test_points(test, ideal, selection):
    """Return a DataFrame of the test points that fit a chosen ideal function.

    A point fits when its deviation from the ideal function is at most the
    largest training deviation for that pair times the square root of 2.
    If several ideal functions fit, the one with the smallest deviation wins.
    """
    # Index by x so each ideal value can be looked up directly
    ideal_by_x = ideal.set_index("x")
    rows = []
    for x, y in zip(test["x"], test["y"]):
        best_col = None
        best_dev = math.inf
        for ideal_col, max_dev in selection.values():
            dev = abs(y - ideal_by_x.loc[x, ideal_col])
            if dev <= max_dev * math.sqrt(2) and dev < best_dev:
                best_col = ideal_col
                best_dev = dev
        if best_col is not None:
            rows.append({
                "X": x,
                "Y": y,
                "Delta Y": best_dev,
                "No. of ideal func": best_col,
            })
    return pd.DataFrame(rows)