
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
data = pd.read_csv(
    "datasets/breast_cancer/breast_cancer_cleaned.csv"
)

# Separate features and target
X = data.drop("diagnosis", axis=1)
y = data["diagnosis"]

# Recreate the same split used during training
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50,
    random_state=42, stratify=y_temp
)

# Load trained models
models = {
    "Logistic Regression": "models/breast_cancer/Logistic_Regression.pkl",
    "SVM": "models/breast_cancer/SVM.pkl",
    "Random Forest": "models/breast_cancer/Random_Forest.pkl",
    "XGBoost": "models/breast_cancer/XGBoost.pkl"
}

results = []

# Evaluate models on unseen test data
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

print("\nFINAL BREAST CANCER TEST RESULTS")
print(results_df.to_string(index=False))

# Save results
results_df.to_csv(
    "results/breast_cancer_test_comparison.csv",
    index=False
)

print("\nBreast Cancer final testing completed successfully!")
