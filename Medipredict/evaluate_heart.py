
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Load the cleaned dataset
data = pd.read_csv("datasets/heart/heart_cleaned.csv")

# Separate input features and target
X = data.drop("target", axis=1)
y = data["target"]

# Recreate the same training, validation and testing split
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50,
    random_state=42, stratify=y_temp
)

# Load the four trained models
models = {
    "Logistic Regression": "models/heart/Logistic_Regression.pkl",
    "SVM": "models/heart/SVM.pkl",
    "Random Forest": "models/heart/Random_Forest.pkl",
    "XGBoost": "models/heart/XGBoost.pkl"
}

results = []

# Evaluate each model on unseen test data
for name, path in models.items():

    model = joblib.load(path)
    predictions = model.predict(X_test)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, zero_division=0),
        "Recall": recall_score(y_test, predictions, zero_division=0),
        "F1 Score": f1_score(y_test, predictions, zero_division=0)
    })

    print("\n", name)
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

# Display comparison
results_df = pd.DataFrame(results)

print("\nFINAL HEART DISEASE TEST RESULTS")
print(results_df.to_string(index=False))

# Save test results
results_df.to_csv(
    "results/heart_test_comparison.csv", index=False
)

print("\nFinal testing completed successfully!")
