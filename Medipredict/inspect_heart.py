
import pandas as pd

# Define the column names
columns = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

# Read the dataset
data = pd.read_csv(
    "datasets/heart/processed.cleveland.data",
    names=columns,
    na_values="?"
)

# Display the first five rows
print("First five rows:")
print(data.head())

# Display dataset information
print("\nDataset information:")
print(data.info())

# Count missing values
print("\nMissing values:")
print(data.isnull().sum())

# Display dataset dimensions
print("\nDataset shape:")
print(data.shape)
