# train_nb.py
from train_utils import preprocess
import pandas as pd, os, joblib
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

DATA_PATH = "/Users/krushi2005/Documents/ml-project/data/insurance.xlsx"
MODEL_DIR = os.path.join("backend", "model_data")
os.makedirs(MODEL_DIR, exist_ok=True)

print("🧠 Training Naive Bayes Model...")

data = pd.read_excel(DATA_PATH)
X, y, label_encoders = preprocess(data)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = GaussianNB()
model.fit(X_train, y_train)
acc = accuracy_score(y_test, model.predict(X_test))

joblib.dump(model, os.path.join(MODEL_DIR, "nb_model.pkl"))
joblib.dump(label_encoders, os.path.join(MODEL_DIR, "label_encoders.pkl"))

print(f"✅ Model trained and saved. Accuracy: {acc:.3f}")
