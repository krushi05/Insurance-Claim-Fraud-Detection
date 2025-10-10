# train_rf.py
from train_utils import preprocess
import pandas as pd, os, joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

DATA_PATH = "/Users/krushi2005/Documents/ml-project/data/insurance.xlsx"
MODEL_DIR = os.path.join("backend", "model_data")
os.makedirs(MODEL_DIR, exist_ok=True)

print("🌲 Training Random Forest...")

data = pd.read_excel(DATA_PATH)
X, y, label_encoders = preprocess(data)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=300, max_depth=15, random_state=42)
model.fit(X_train, y_train)
acc = accuracy_score(y_test, model.predict(X_test))

joblib.dump(model, os.path.join(MODEL_DIR, "rf_model.pkl"))
joblib.dump(label_encoders, os.path.join(MODEL_DIR, "label_encoders.pkl"))

print(f"✅ Random Forest trained. Accuracy: {acc:.3f}")
