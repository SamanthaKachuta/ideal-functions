"""Unit tests for loading, selecting and mapping."""

import os
import tempfile
import unittest

import pandas as pd

from ideal_fit.datasets import TrainingData
from ideal_fit.exceptions import MissingColumnError
from ideal_fit.mapper import map_test_points
from ideal_fit.selector import select_ideal_functions


def make_frames():
    """Small training and ideal tables where the correct answer is known.

    Ideal y1 to y4 sit on or very near training y1 to y4, and y5 is far
    from all of them, so each training column should pick its namesake.
    """
    x = [0.0, 1.0, 2.0]
    train = pd.DataFrame({
        "x": x,
        "y1": [0.0, 1.0, 2.0],
        "y2": [10.0, 11.0, 12.0],
        "y3": [20.0, 21.0, 22.0],
        "y4": [30.0, 31.0, 32.0],
    })
    ideal = pd.DataFrame({
        "x": x,
        "y1": [0.0, 1.0, 2.1],
        "y2": [10.0, 11.0, 12.0],
        "y3": [20.0, 21.0, 22.0],
        "y4": [30.0, 31.0, 32.0],
        "y5": [100.0, 100.0, 100.0],
    })
    return train, ideal


class TestSelection(unittest.TestCase):
    """Tests for the least squares selection."""

    def test_picks_closest_ideal_function(self):
        train, ideal = make_frames()
        selection = select_ideal_functions(train, ideal)
        self.assertEqual(selection["y1"][0], "y1")
        self.assertEqual(selection["y4"][0], "y4")
        # Largest gap for y1 is at x = 2 (2.1 against 2.0)
        self.assertAlmostEqual(selection["y1"][1], 0.1)


class TestMapping(unittest.TestCase):
    """Tests for the sqrt(2) mapping rule."""

    def setUp(self):
        self.train, self.ideal = make_frames()
        self.selection = select_ideal_functions(self.train, self.ideal)

    def test_point_inside_limit_is_mapped(self):
        # Gap 0.1 is below 0.1 * sqrt(2), so the point fits ideal y1
        test = pd.DataFrame({"x": [1.0], "y": [1.1]})
        result = map_test_points(test, self.ideal, self.selection)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["No. of ideal func"], "y1")

    def test_point_outside_limit_is_rejected(self):
        # Gap 0.5 is above every limit, so no ideal function fits
        test = pd.DataFrame({"x": [1.0], "y": [1.5]})
        result = map_test_points(test, self.ideal, self.selection)
        self.assertEqual(len(result), 0)


class TestDatasets(unittest.TestCase):
    """Tests for loading and checking CSV files."""

    def test_missing_column_raises_error(self):
        # A training file without y4 must be rejected
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "bad_train.csv")
            pd.DataFrame({"x": [0], "y1": [0], "y2": [0], "y3": [0]}).to_csv(
                path, index=False
            )
            with self.assertRaises(MissingColumnError):
                TrainingData(path)


if __name__ == "__main__":
    unittest.main()