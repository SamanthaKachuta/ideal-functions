"""Custom exceptions for the ideal function project."""


class DatasetError(Exception):
    """Base error for any problem with an input CSV file."""


class MissingColumnError(DatasetError):
    """Raised when a CSV file lacks a column the program needs."""


class MappingError(Exception):
    """Raised when a test point cannot be checked against an ideal function."""