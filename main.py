"""Entry point: loads the data, stores it in SQLite and selects ideal functions."""

from ideal_fit.database import DatabaseManager
from ideal_fit.datasets import IdealFunctions, TestData, TrainingData
from ideal_fit.selector import select_ideal_functions
from ideal_fit.mapper import map_test_points
from ideal_fit.plots import plot_results

# Each class reads its own file and checks the columns
train = TrainingData("data/train.csv")
ideal = IdealFunctions("data/ideal.csv")
test = TestData("data/test.csv")

# Shape = (rows, columns)
print("train:", train.data.shape)
print("ideal:", ideal.data.shape)
print("test:", test.data.shape)

# Store the training data and the 50 ideal functions in SQLite
db = DatabaseManager()
db.save_table(train.data, "training_data")
db.save_table(ideal.data, "ideal_functions")

# Confirm the training table was saved by reading it back
print("from db:", db.read_table("training_data").shape)

# Report the chosen ideal function for each training function
selection = select_ideal_functions(train.data, ideal.data)
for train_col, (ideal_col, max_dev) in selection.items():
    print(f"{train_col} -> {ideal_col} (max deviation {max_dev:.4f})")

# Map the test points and store the result as the third table
mapping = map_test_points(test.data, ideal.data, selection)
db.save_table(mapping, "test_mapping")
print("mapped test points:", len(mapping)) 

# Draw all results to results.html
plot_results(train.data, ideal.data, selection, mapping)