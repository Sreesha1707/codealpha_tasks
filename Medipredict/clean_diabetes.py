
import pandas as pd

# Load diabetes dataset
data = pd.read_csv("datasets/diabetes/diabetes.csv")

# Columns where zero represents a missing measurement
columns_to_clean = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

# Replace zero values with missing values
for column in columns_to_clean:
    data[column] = data[column].replace(0, pd.NA)

# Replace missing values with the median of each column
for column in columns_to_clean:
    data[column] = data[column].fillna(data[column].median())

# Save cleaned dataset
data.to_csv("datasets/diabetes/diabetes_cleaned.csv", index=False)

print("Diabetes dataset cleaned successfully!")
print("Dataset shape:", data.shape)

print("\nMissing values after cleaning:")
print(data.isnull().sum())
