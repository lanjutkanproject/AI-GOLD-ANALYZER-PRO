# Simple ML training script demonstrating saving models
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

MODELS_DIR = os.path.join(os.path.dirname(__file__), 'models')
if not os.path.exists(MODELS_DIR):
    os.makedirs(MODELS_DIR)

# Dummy dataset: price movement label
np.random.seed(0)
X = np.random.rand(1000,1) * 2000  # fake price
y = (X.flatten() > 1000).astype(int)  # fake signal

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

rf = RandomForestClassifier(n_estimators=20)
rf.fit(X_train, y_train)
joblib.dump(rf, os.path.join(MODELS_DIR, 'rf_model.joblib'))

# You can add XGBoost and LightGBM training here similarly
print('Saved RF model to', MODELS_DIR)
