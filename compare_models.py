# compare_models.py
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from train_utils import preprocess

DATA_PATH = "/Users/krushi2005/Documents/ml-project/data/insurance.xlsx"
MODEL_DIR = "backend/model_data"

# Load dataset
df = pd.read_excel(DATA_PATH)

# Preprocess
X, y, _ = preprocess(df)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Load models
models = {
    "Naive Bayes": joblib.load(os.path.join(MODEL_DIR, "nb_model.pkl")),
    "Logistic Regression": joblib.load(os.path.join(MODEL_DIR, "lr_model.pkl")),
    "Random Forest": joblib.load(os.path.join(MODEL_DIR, "rf_model.pkl"))
}

# Evaluate and rank
results = []
for name, model in models.items():
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, zero_division=0)
    rec = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)
    results.append({
        "model": name, "accuracy": acc, "precision": prec, "recall": rec, "f1_score": f1
    })

results_sorted = sorted(results, key=lambda x: x["accuracy"], reverse=True)
print("\n📊 Model Comparison:")
for r in results_sorted:
    print(f"\nModel: {r['model']}")
    print(f"  Accuracy:  {r['accuracy']:.3f}")
    print(f"  Precision: {r['precision']:.3f}")
    print(f"  Recall:    {r['recall']:.3f}")
    print(f"  F1-score:  {r['f1_score']:.3f}")

print("\n🏆 Best model:", results_sorted[0]["model"])
