# Insurance Claim Fraud Detection System

## Project Overview
This project is a **Full Stack Insurance Claim Fraud Detection System** that predicts whether an insurance claim is **fraudulent or not** using three Machine Learning algorithms:
* **Naive Bayes**
* **Logistic Regression**
* **Random Forest**
Users can input claim details through a **React**, and the system will return:
* **Fraud prediction result** — “Insurance Claim IS Fraud” or “Insurance Claim is NOT Fraud”
* **Confidence Level** — how sure the model is about its prediction

## Project Architecture

**Frontend:**
* React.js (Vite)
* Fetch API for backend requests

**Backend:**
* Flask (Python)
* scikit-learn for ML algorithms
* joblib for model serialization
* pandas, numpy for data preprocessing

**Models Implemented:**
* Naive Bayes
* Logistic Regression
* Random Forest

Each model is trained separately and saved as `.pkl` files inside the `model_data/` directory.


## Project Structure

```
ml-project/
│
├── backend/
│   ├── flask_app.py             # Flask API for predictions
│   ├── train_naive_bayes.py     # Model training script for Naive Bayes
│   ├── train_logistic_reg.py    # Model training script for Logistic Regression
│   ├── train_random_forest.py   # Model training script for Random Forest
│   ├── model_data/              # Contains saved model files (.pkl)
│   └── requirements.txt         # Python dependencies
|
├── data/
│   ├── insurance.xlsx
|
├── frontend/
│   ├── src/
│   |   ├── components/
|   |   |   |── FraudChecker.jsx    # Main React component (FraudChecker)
│   │   ├── App.jsx              
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## ⚙️ Setup Instructions

### Clone the Repository

```bash
git clone https://github.com/<your-username>/insurance-fraud-detection.git
cd insurance-fraud-detection
```

### Create & Activate Virtual Environment

```bash
cd backend
python -m venv back
source back/bin/activate   # For Mac/Linux
back\Scripts\activate      # For Windows
```

### Install Dependencies
```bash
pip install -r requirements.txt
```
### Train and Save Models

```bash
python train_naive_bayes.py
python train_logistic_reg.py
python train_random_forest.py
```
Each script will save a model under `model_data/` as:
* `nb_model.pkl`
* `lr_model.pkl`
* `rf_model.pkl`

#### Backend Running

```bash
python flask_app.py
```
### Frontend Setup

#### 1. Install Dependencies

```bash
cd ../frontend
npm install
```
#### 2. Start Frontend
```bash
cd frontend
npm run dev
```

## How It Works

1. User fills in important insurance claim details (like age, policy deductible, damage type, etc.)
2. Clicks one of the three buttons:
   * Naive Bayes
   * Logistic Regression
   * Random Forest
3. The system sends the input data to Flask API.
4. Flask processes it, predicts fraud probability, and returns:
   * “Insurance Claim IS Fraud” or “Insurance Claim is NOT Fraud”
   * Confidence on the statement

## Liscense
  This project belongs to Krushi Kavuri & Manisha Kancharla; the copyrights belong to us.
  Can be used as reference model


---
