
import pandas as pd

# Define column names
columns = [
    "id", "diagnosis",
    "radius_mean", "texture_mean", "perimeter_mean",
    "area_mean", "smoothness_mean", "compactness_mean",
    "concavity_mean", "concave_points_mean", "symmetry_mean",
    "fractal_dimension_mean",
    "radius_se", "texture_se", "perimeter_se",
    "area_se", "smoothness_se", "compactness_se",
    "concavity_se", "concave_points_se", "symmetry_se",
    "fractal_dimension_se",
    "radius_worst", "texture_worst", "perimeter_worst",
    "area_worst", "smoothness_worst", "compactness_worst",
    "concavity_worst", "concave_points_worst", "symmetry_worst",
    "fractal_dimension_worst"
]

# Load dataset
data = pd.read_csv(
    "datasets/breast_cancer/wdbc.data",
    header=None,
    names=columns
)

# Remove ID column
data = data.drop("id", axis=1)

# Convert diagnosis into numerical values
# B = 0 (Benign)
# M = 1 (Malignant)
data["diagnosis"] = data["diagnosis"].map({
    "B": 0,
    "M": 1
})

# Check missing values
print("Missing values:", data.isnull().sum().sum())

# Save cleaned dataset
data.to_csv(
    "datasets/breast_cancer/breast_cancer_cleaned.csv",
    index=False
)

print("\nBreast Cancer dataset cleaned successfully!")
print("Dataset shape:", data.shape)
print("\nDiagnosis distribution:")
print(data["diagnosis"].value_counts())
