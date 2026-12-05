
import pandas as pd
import joblib
import os

# Load evaluation results
results = pd.read_csv("models/evaluation_results.csv")

# Select the model with the highest F1-score
best_model_name = results.loc[
    results["F1-Score"].idxmax(), "Model"
]

print("Best Model Selected:", best_model_name)

# Load the selected trained model
model_path = f"models/{best_model_name.lower().replace(' ', '_')}.joblib"

best_model = joblib.load(model_path)

# Save the best model separately
os.makedirs("models", exist_ok=True)
joblib.dump(best_model, "models/best_model.joblib")

print("Best model saved successfully!")
print("Model File: models/best_model.joblib")
