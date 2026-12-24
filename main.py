"""Runs the program."""

from ideal_fit.datasets import TrainingData

train = TrainingData("data/train.csv")
print(train.data.shape)  # (rows, columns)