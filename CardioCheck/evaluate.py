
import pandas as pd
import numpy as np
import joblib
import os

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

columns = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

df = pd.read_csv(
    "data/processed.cleveland.data",
    header=None,
    names=columns,
    na_values="?"
)

df["target"] = df["target"].apply(
    lambda value: 0 if value == 0 else 1
)

X = df.drop("target", axis=1)
y = df["target"]


# ==========================================
# STEP 2: TRAIN-TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# STEP 3: LOAD TRAINED MODELS
# ==========================================

models = {
    "Logistic Regression": joblib.load(
        "models/logistic_regression.joblib"
    ),

    "Decision Tree": joblib.load(
        "models/decision_tree.joblib"
    ),

    "Random Forest": joblib.load(
        "models/random_forest.joblib"
    )
}


# ==========================================
# STEP 4: MODEL EVALUATION
# ==========================================

results = []

os.makedirs("plots", exist_ok=True)

for name, model in models.items():

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions, zero_division=0
    )

    recall = recall_score(
        y_test, predictions, zero_division=0
    )

    f1 = f1_score(
        y_test, predictions, zero_division=0
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-Score": f1
    })

    print("\n================================")
    print("MODEL:", name)
    print("================================")

    print("Accuracy:", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1-Score:", round(f1, 4))

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    # Confusion Matrix
    cm = confusion_matrix(y_test, predictions)

    plt.figure(figsize=(6, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["No Disease", "Disease"],
        yticklabels=["No Disease", "Disease"]
    )

    plt.title(name + " - Confusion Matrix")
    plt.xlabel("Predicted Label")
    plt.ylabel("Actual Label")

    plt.tight_layout()

    file_name = name.lower().replace(" ", "_")

    plt.savefig(
        f"plots/{file_name}_confusion_matrix.png",
        dpi=300
    )

    plt.close()


# ==========================================
# STEP 5: COMPARISON TABLE
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Recall",
    ascending=False
)

print("\nFINAL MODEL EVALUATION COMPARISON")
print(results_df.to_string(index=False))

results_df.to_csv(
    "models/evaluation_results.csv",
    index=False
)

print("\nAll evaluation results saved successfully!")
