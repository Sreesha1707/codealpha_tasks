
import pandas as pd

# Load breast cancer dataset
data = pd.read_csv(
    "datasets/breast_cancer/wdbc.data",
    header=None
)

# Display first five rows
print("First five rows:")
print(data.head())

# Display dataset information
print("\nDataset information:")
data.info()

# Check missing values
print("\nMissing values:")
print(data.isnull().sum().sum())

# Display dataset dimensions
print("\nDataset shape:")
print(data.shape)

# Display diagnosis counts
print("\nDiagnosis counts:")
print(data[1].value_counts())
