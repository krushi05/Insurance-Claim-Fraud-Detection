# flask_app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import os
from train_utils import preprocess

app = Flask(__name__)
CORS(app)

MODEL_DIR = "backend/model_data"
DATA_PATH = "/Users/krushi2005/Documents/ml-project/data/insurance.xlsx"

# === Safe model loader ===
def safe_load_model(path, name):
    if not os.path.exists(path):
        print(f"⚠️ Warning: {name} model not found at {path}")
        return None
    try:
        model = joblib.load(path)
        print(f"✅ Loaded {name}.")
        return model
    except Exception as e:
        print(f"❌ Error loading {name}: {e}")
        return None

# === Load models and encoders ===
models = {
    "naive_bayes": safe_load_model(os.path.join(MODEL_DIR, "nb_model.pkl"), "Naive Bayes"),
    "logistic_regression": safe_load_model(os.path.join(MODEL_DIR, "lr_model.pkl"), "Logistic Regression"),
    "random_forest": safe_load_model(os.path.join(MODEL_DIR, "rf_model.pkl"), "Random Forest"),
}

label_encoders = safe_load_model(os.path.join(MODEL_DIR, "label_encoders.pkl"), "Label Encoders")
models = {k: v for k, v in models.items() if v is not None}

# Features used in model
IMPORTANT_FEATURES = [
    'months_as_customer','age','policy_deductable','policy_annual_premium',
    'umbrella_limit','insured_sex','insured_education_level','insured_occupation',
    'insured_hobbies','incident_type','collision_type','incident_severity',
    'authorities_contacted','number_of_vehicles_involved','property_damage',
    'bodily_injuries','witnesses','police_report_available','total_claim_amount',
    'injury_claim','property_claim','vehicle_claim','auto_make','auto_model','auto_year'
]

# Map numeric prediction to readable string
PREDICTION_MAP = {
    0: "The insurance claim is NOT a fraud",
    1: "The insurance claim IS a fraud"
}

# === Preprocess input for prediction ===
def preprocess_input(input_dict):
    df = pd.DataFrame([input_dict], columns=IMPORTANT_FEATURES)
    for col in df.select_dtypes(include='object'):
        if col in label_encoders:
            le = label_encoders[col]
            # If value exists in training classes, encode it; else assign 0
            df[col] = le.transform([input_dict[col]]) if input_dict[col] in le.classes_ else 0
    # Convert numeric fields to float/int if they are strings
    numeric_cols = df.select_dtypes(include='object').columns
    for col in numeric_cols:
        if col not in label_encoders:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    return df

# === Single prediction endpoint ===
@app.route("/predict/<algorithm>", methods=['POST'])
def predict(algorithm):
    data = request.json
    if algorithm not in models and algorithm != "compare":
        return jsonify({"error": "Invalid or unavailable algorithm"}), 400

    df_input = preprocess_input(data)

    if algorithm == "compare":
        results = {}
        for name, model in models.items():
            try:
                pred = model.predict(df_input)[0]
                prob = model.predict_proba(df_input)[0][1] if hasattr(model, "predict_proba") else None
                results[name] = {
                    "prediction": PREDICTION_MAP[int(pred)],
                    "probability": round(prob, 3) if prob else None
                }
            except Exception as e:
                results[name] = {"error": str(e)}
        return jsonify(results)

    # Single model prediction
    model = models[algorithm]
    pred = model.predict(df_input)[0]
    prob = model.predict_proba(df_input)[0][1] if hasattr(model, "predict_proba") else None
    return jsonify({
        "prediction": PREDICTION_MAP[int(pred)],
        "probability": round(prob, 3) if prob else None
    })

# === Compare models metrics endpoint (optional) ===
@app.route("/compare_models", methods=['GET'])
def compare_models():
    if not os.path.exists(DATA_PATH):
        return jsonify({"error": f"Dataset not found at {DATA_PATH}"}), 400

    # Load and preprocess dataset
    df = pd.read_excel(DATA_PATH)
    X, y, _ = preprocess(df)

    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    results = {}
    for name, model in models.items():
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        results[name] = {
            "accuracy": round(acc, 3),
            "precision": round(prec, 3),
            "recall": round(rec, 3),
            "f1_score": round(f1, 3)
        }

    # Determine best model by accuracy
    best_model = max(results.items(), key=lambda x: x[1]["accuracy"])[0]
    return jsonify({"results": results, "best_model": best_model})

if __name__ == "__main__":
    app.run(debug=True)
