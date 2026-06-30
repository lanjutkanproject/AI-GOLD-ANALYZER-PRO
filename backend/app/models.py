from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str

class LoginIn(BaseModel):
    username: str
    password: str

class DashboardData(BaseModel):
    symbol: str
    price: float
    signal: Optional[str]

class HistoryItem(BaseModel):
    id: int
    symbol: str
    price: float
    action: str
    timestamp: str
