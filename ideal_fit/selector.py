"""Chooses the best ideal function for each training function by least squares."""

import numpy as np


def select_ideal_functions(train, ideal):
    """Return a dict: training column -> (ideal column, max deviation).

    The best ideal function is the one with the smallest sum of squared
    deviations from the training function over all x values.
    """
    selection = {}
    for train_col in ["y1", "y2", "y3", "y4"]:
        best_col = None
        best_sse = np.inf
        # Skip the x column and compare against y1 to y50
        for ideal_col in ideal.columns[1:]:
            sse = ((train[train_col] - ideal[ideal_col]) ** 2).sum()
            if sse < best_sse:
                best_sse = sse
                best_col = ideal_col
        # Largest single gap, used later to accept or reject test points
        max_dev = (train[train_col] - ideal[best_col]).abs().max()
        selection[train_col] = (best_col, max_dev)
    return selection