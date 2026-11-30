
import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Load cleaned dataset
data = pd.read_csv(
    "datasets/breast_cancer/breast_cancer_cleaned.csv"
)

# Separate features and target
X = data.drop("diagnosis", axis=1)
y = data["diagnosis"]

# Split into training, validation and testing sets
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50,
    random_state=42, stratify=y_temp
)

# Create folders automatically
os.makedirs("models/breast_cancer", exist_ok=True)
os.makedirs("results", exist_ok=True)

# Define four algorithms
models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ]),

    "SVM": Pipeline([
        ("scaler", StandardScaler()),
        ("model", SVC())
    ]),

    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42
    ),

    "XGBoost": XGBClassifier(
        n_estimators=100,
        max_depth=3,
        learning_rate=0.05,
        eval_metric="logloss",
        random_state=42
    )
}

# Train and evaluate models
results = []

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_val)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_val, predictions),
        "Precision": precision_score(y_val, predictions, zero_division=0),
        "Recall": recall_score(y_val, predictions, zero_division=0),
        "F1 Score": f1_score(y_val, predictions, zero_division=0)
    })

    # Save trained model
    filename = name.replace(" ", "_")
    joblib.dump(
        model,
        f"models/breast_cancer/{filename}.pkl"
    )

# Display model comparison
results_df = pd.DataFrame(results)

print("\nBREAST CANCER MODEL COMPARISON")
print(results_df.to_string(index=False))

# Save comparison results
results_df.to_csv(
    "results/breast_cancer_model_comparison.csv",
    index=False
)

print("\nAll four Breast Cancer models trained successfully!")
