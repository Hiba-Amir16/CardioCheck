
import pandas as pd
import numpy as np
import os

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split


# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

DATA_PATH = "data/processed.cleveland.data"

columns = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

df = pd.read_csv(
    DATA_PATH,
    header=None,
    names=columns,
    na_values="?"
)

print("\nFIRST FIVE ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())


# ==========================================
# STEP 2: BINARY TARGET CONVERSION
# ==========================================

df["target"] = df["target"].apply(
    lambda value: 0 if value == 0 else 1
)

print("\nBINARY TARGET DISTRIBUTION:")
print(df["target"].value_counts())

print("\nTARGET MEANING:")
print("0 = No Heart Disease")
print("1 = Heart Disease")


# ==========================================
# STEP 3: SEPARATE FEATURES AND TARGET
# ==========================================

X = df.drop("target", axis=1)
y = df["target"]


# ==========================================
# STEP 4: TRAIN-TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# STEP 5: HANDLE MISSING VALUES
# ==========================================

imputer = SimpleImputer(strategy="median")

X_train = pd.DataFrame(
    imputer.fit_transform(X_train),
    columns=X.columns,
    index=X_train.index
)

X_test = pd.DataFrame(
    imputer.transform(X_test),
    columns=X.columns,
    index=X_test.index
)

print("\nMISSING VALUES AFTER IMPUTATION:")
print(X_train.isnull().sum())


# ==========================================
# STEP 6: FEATURE SCALING
# ==========================================

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\nTRAINING SET SHAPE:", X_train_scaled.shape)
print("TESTING SET SHAPE:", X_test_scaled.shape)

print("\nTRAINING SAMPLES:", len(X_train_scaled))
print("TESTING SAMPLES:", len(X_test_scaled))

print("\nMISSING VALUES IN TRAINING DATA:")
print(pd.DataFrame(X_train_scaled).isnull().sum().sum())

print("\nMISSING VALUES IN TESTING DATA:")
print(pd.DataFrame(X_test_scaled).isnull().sum().sum())

print("\nFEATURE SCALING AND DATA SPLITTING COMPLETED!")


# ==========================================
# STEP 7: CREATE PLOTS FOLDER
# ==========================================

os.makedirs("plots", exist_ok=True)


# ==========================================
# STEP 8: CLASS BALANCE BAR CHART
# ==========================================

plt.figure(figsize=(7, 5))

sns.countplot(
    x=y,
    hue=y,
    palette="Set2",
    legend=False
)

plt.title("Heart Disease Class Distribution")
plt.xlabel("Target Class (0 = No Disease, 1 = Disease)")
plt.ylabel("Number of Patients")
plt.xticks([0, 1], ["No Disease", "Heart Disease"])

plt.tight_layout()
plt.savefig("plots/class_balance.png", dpi=300)
plt.close()


# ==========================================
# STEP 9: CORRELATION HEATMAP
# ==========================================

plt.figure(figsize=(12, 9))

correlation = df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Heart Disease Dataset Correlation Heatmap")

plt.tight_layout()
plt.savefig("plots/correlation_heatmap.png", dpi=300)
plt.close()


# ==========================================
# FINAL MESSAGE
# ==========================================

print("\nBOTH VISUALIZATION GRAPHS SAVED SUCCESSFULLY!")

print("\nSaved Files:")
print("1. plots/class_balance.png")
print("2. plots/correlation_heatmap.png")

