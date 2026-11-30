import pandas as pd

# Column names
columns = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

# Load the dataset
data = pd.read_csv(
    "datasets/heart/processed.cleveland.data",
    names=columns,
    na_values="?"
)

# Remove rows containing missing values
data = data.dropna()

# Convert target into binary classification
# 0 = No heart disease
# 1 = Heart disease present
data["target"] = (data["target"] > 0).astype(int)

# Save the cleaned dataset
data.to_csv("datasets/heart/heart_cleaned.csv", index=False)

print("Dataset cleaned successfully!")
print("Final dataset shape:", data.shape)
print("\nMissing values after cleaning:")
print(data.isnull().sum())
print("\nTarget distribution:")
print(data["target"].value_counts())