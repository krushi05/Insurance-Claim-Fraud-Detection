# train_utils.py
import os
import pandas as pd
from sklearn.preprocessing import LabelEncoder
import joblib

# Important features to use for training and prediction
IMPORTANT_FEATURES = [
    'months_as_customer','age','policy_deductable','policy_annual_premium',
    'umbrella_limit','insured_sex','insured_education_level','insured_occupation',
    'insured_hobbies','incident_type','collision_type','incident_severity',
    'authorities_contacted','number_of_vehicles_involved','property_damage',
    'bodily_injuries','witnesses','police_report_available','total_claim_amount',
    'injury_claim','property_claim','vehicle_claim','auto_make','auto_model','auto_year'
]

TARGET_COLUMN = "fraud_reported"

def preprocess(df: pd.DataFrame):
    """
    Preprocess insurance fraud dataset:
    - Select important features
    - Encode categorical columns
    - Return X, y, label_encoders
    """
    print("🔄 Preprocessing data...")

    # Ensure target exists
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Target column '{TARGET_COLUMN}' not found!")

    # Select features
    df = df[IMPORTANT_FEATURES + [TARGET_COLUMN]]

    # Encode target
    y = df[TARGET_COLUMN].apply(lambda x: 1 if str(x).lower() in ['y', 'yes', 'true', '1'] else 0)
    X = df.drop(columns=[TARGET_COLUMN])

    # Encode categorical columns
    label_encoders = {}
    for col in X.select_dtypes(include='object'):
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        label_encoders[col] = le

    # Save encoders
    os.makedirs("backend/model_data", exist_ok=True)
    joblib.dump(label_encoders, os.path.join("backend/model_data", "label_encoders.pkl"))
    print("✅ Preprocessing complete. Encoders saved to backend/model_data/label_encoders.pkl")

    return X, y, label_encoders
