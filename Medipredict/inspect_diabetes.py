
import pandas as pd

# Load diabetes dataset
data = pd.read_csv("datasets/diabetes/diabetes.csv")

# Display first five rows
print("First five rows:")
print(data.head())

# Display dataset information
print("\nDataset information:")
data.info()

# Count missing values
print("\nMissing values:")
print(data.isnull().sum())

# Display dataset dimensions
print("\nDataset shape:")
print(data.shape)
# Check zero values in medical measurements
columns_to_check = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

print("\nZero values in medical columns:")

for column in columns_to_check:
    print(column, ":", (data[column] == 0).sum())