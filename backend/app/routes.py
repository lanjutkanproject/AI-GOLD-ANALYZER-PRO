from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app import auth, models, ml_engine
from app.models import LoginIn, DashboardData, HistoryItem
import os

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/auth/register')
def register(user: LoginIn, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.username==user.username).first()
    if existing:
        raise HTTPException(status_code=400, detail='Username exists')
    hashed = auth.get_password_hash(user.password)
    u = models.User(username=user.username, hashed_password=hashed)
    db.add(u)
    db.commit()
    db.refresh(u)
    return {'id': u.id, 'username': u.username}

@router.post('/auth/login')
def login(payload: LoginIn, db: Session = Depends(get_db)):
    user = auth.authenticate_user(db, payload.username, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail='Invalid credentials')
    token = auth.create_access_token({'sub': user.username})
    return {'access_token': token, 'token_type': 'bearer'}

@router.get('/dashboard')
def dashboard(symbol: str = 'XAUUSD'):
    # fetch realtime price from MT5 connector or external API
    price = ml_engine.get_realtime_price(symbol)
    signal = ml_engine.predict_signal(symbol, price)
    return {'symbol': symbol, 'price': price, 'signal': signal}

@router.get('/history')
def history(db: Session = Depends(get_db)):
    items = db.query(models.History).order_by(models.History.timestamp.desc()).limit(100).all()
    return [ { 'id': i.id, 'symbol': i.symbol, 'price': i.price, 'action': i.action, 'timestamp': i.timestamp.isoformat() } for i in items ]

@router.post('/ml/predict')
def ml_predict(symbol: str, price: float):
    signal = ml_engine.predict_signal(symbol, price)
    return {'signal': signal}
