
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

# Load cleaned dataset
data = pd.read_csv("datasets/diabetes/diabetes_cleaned.csv")

# Separate features and target
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Recreate the same data split used during training
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50,
    random_state=42, stratify=y_temp
)

# Load trained models
models = {
    "Logistic Regression": "models/diabetes/Logistic_Regression.pkl",
    "SVM": "models/diabetes/SVM.pkl",
    "Random Forest": "models/diabetes/Random_Forest.pkl",
    "XGBoost": "models/diabetes/XGBoost.pkl"
}

results = []

# Evaluate models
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

# Display final comparison
results_df = pd.DataFrame(results)

print("\nFINAL DIABETES TEST RESULTS")
print(results_df.to_string(index=False))

# Save test results
results_df.to_csv(
    "results/diabetes_test_comparison.csv", index=False
)

print("\nDiabetes final testing completed successfully!")
