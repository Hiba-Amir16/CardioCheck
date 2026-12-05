
import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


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

# Convert target into binary classes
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

print("Dataset Loaded Successfully!")
print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# ==========================================
# STEP 3: DEFINE MACHINE LEARNING MODELS
# ==========================================

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        random_state=42
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}


# ==========================================
# STEP 4: CREATE MODEL PIPELINES
# ==========================================

pipelines = {}

for name, model in models.items():

    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("classifier", model)
    ])

    pipelines[name] = pipeline


# ==========================================
# STEP 5: 5-FOLD CROSS VALIDATION
# ==========================================

results = []

print("\n5-FOLD CROSS VALIDATION RESULTS")
print("--------------------------------")

for name, pipeline in pipelines.items():

    scores = cross_val_score(
        pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="accuracy"
    )

    mean_score = scores.mean()
    std_score = scores.std()

    results.append({
        "Model": name,
        "Mean Accuracy": mean_score,
        "Standard Deviation": std_score
    })

    print("\nModel:", name)
    print("Fold Scores:", np.round(scores, 4))
    print("Mean Accuracy:", round(mean_score, 4))
    print("Standard Deviation:", round(std_score, 4))


# ==========================================
# STEP 6: DISPLAY COMPARISON TABLE
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Mean Accuracy",
    ascending=False
)

print("\nMODEL COMPARISON TABLE")
print(results_df.to_string(index=False))

os.makedirs("models", exist_ok=True)

results_df.to_csv(
    "models/model_comparison.csv",
    index=False
)


# ==========================================
# STEP 7: TRAIN ALL THREE MODELS
# ==========================================

print("\nTRAINING FINAL MODELS")
print("--------------------------------")

for name, pipeline in pipelines.items():

    pipeline.fit(X_train, y_train)

    file_name = (
        name.lower().replace(" ", "_") + ".joblib"
    )

    joblib.dump(
        pipeline,
        os.path.join("models", file_name)
    )

    print(name, "trained and saved successfully!")


print("\nALL MODELS TRAINED SUCCESSFULLY!")
print("Model files saved in the models folder.")
