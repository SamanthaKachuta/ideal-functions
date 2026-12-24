"""Classes that load and check the assignment's CSV files."""

import pandas as pd

from ideal_fit.exceptions import DatasetError, MissingColumnError


class CsvDataset:
    """Base class: reads one CSV into a DataFrame and checks its columns."""

    REQUIRED_COLUMNS = ["x"]  # every file has an x column

    def __init__(self, path):
        """Store the file path and load the data straight away."""
        self.path = path
        self.data = self._load()

    def _load(self):
        """Read the CSV, turning a missing file into a DatasetError."""
        try:
            df = pd.read_csv(self.path)
        except FileNotFoundError as err:
            raise DatasetError(f"File not found: {self.path}") from err
        self._check_columns(df)
        return df

    def _check_columns(self, df):
        """Raise MissingColumnError if a required column is missing."""
        for col in self.REQUIRED_COLUMNS:
            if col not in df.columns:
                raise MissingColumnError(f"Missing required column: '{col}' in {self.path}")
        


class TrainingData(CsvDataset):
    """The four training functions: columns x and y1 to y4."""

    REQUIRED_COLUMNS = ["x", "y1", "y2", "y3", "y4"]


class IdealFunctions(CsvDataset):
    """The 50 ideal functions: columns x and y1 to y50."""

    REQUIRED_COLUMNS = ["x"] + [f"y{i}" for i in range(1, 51)]    


class TestData(CsvDataset):
    """The 100 test points: columns x and y."""

    REQUIRED_COLUMNS = ["x", "y"]


