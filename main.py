"""Entry point: loads the three CSV files and shows their sizes."""

from ideal_fit.datasets import IdealFunctions, TestData, TrainingData

# each class reads its own file and checks the columns
train = TrainingData("data/train.csv")
ideal = IdealFunctions("data/ideal.csv")
test = TestData("data/test.csv")

# shape = (rows, columns)
print("train:", train.data.shape)
print("ideal:", ideal.data.shape)
print("test:", test.data.shape)