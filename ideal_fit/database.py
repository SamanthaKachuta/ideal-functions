"""Stores the assignment's tables in a SQLite database using SQLAlchemy."""

import pandas as pd
from sqlalchemy import create_engine


class DatabaseManager:
    """Opens one SQLite file and saves or reads DataFrames as tables."""

    def __init__(self, db_path="ideal_functions.db"):
        """Make the connection; SQLite creates the file the first time."""
        self.engine = create_engine(f"sqlite:///{db_path}")

    def save_table(self, df, table_name):
        """Write a DataFrame to a table, replacing it if it already exists."""
        df.to_sql(table_name, self.engine, if_exists="replace", index=False)

    def read_table(self, table_name):
        """Read a table back into a DataFrame."""
        return pd.read_sql_table(table_name, self.engine)