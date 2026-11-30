
import pandas as pd
from sklearn.model_selection import train_test_split

# Load cleaned diabetes dataset
data = pd.read_csv("datasets/diabetes/diabetes_cleaned.csv")

# Separate input features and target
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Display dataset sizes
print("Training data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

print("\nDiabetes data preparation completed successfully!")
