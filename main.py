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

from ideal_fit.database import DatabaseManager

# Store the training data and the 50 ideal functions in SQLite
db = DatabaseManager()
db.save_table(train.data, "training_data")
db.save_table(ideal.data, "ideal_functions")

# Confirm the training table was saved by reading it back
print("from db:", db.read_table("training_data").shape)