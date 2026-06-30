import os
import joblib
import numpy as np

MODELS_DIR = os.path.join(os.path.dirname(__file__), '..', '..', 'ml', 'models')
MODELS_DIR = os.path.abspath(MODELS_DIR)

# Simple wrapper: tries multiple models and ensembles (priority)

def _load_model(name):
    path = os.path.join(MODELS_DIR, name)
    if not os.path.exists(path):
        return None
    return joblib.load(path)

_xgb = _load_model('xgboost_model.joblib')
_lgb = _load_model('lgb_model.joblib')
_rf = _load_model('rf_model.joblib')


def predict_signal(symbol, price):
    # Placeholder feature extractor
    features = np.array([[price]])
    preds = []
    if _xgb is not None:
        preds.append(_xgb.predict(features)[0])
    if _lgb is not None:
        preds.append(_lgb.predict(features)[0])
    if _rf is not None:
        preds.append(_rf.predict(features)[0])
    if not preds:
        return 'neutral'
    # majority vote or average
    try:
        avg = sum(preds)/len(preds)
        if avg > 0.5:
            return 'buy'
        elif avg < -0.5:
            return 'sell'
        else:
            return 'neutral'
    except Exception:
        return 'neutral'


def get_realtime_price(symbol='XAUUSD'):
    # Try MT5 connector endpoint or fallback to dummy
    try:
        import requests
        BACKEND = os.getenv('BACKEND_HOST', 'http://backend:8000')
        # MT5 connector could expose an internal endpoint; placeholder
        return float(0)
    except Exception:
        return 0.0
