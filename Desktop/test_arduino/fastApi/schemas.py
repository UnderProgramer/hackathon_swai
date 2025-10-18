from pydantic import BaseModel
from datetime import datetime

class SensorValueCreate(BaseModel):
    Humidity : float
    Temp : float
    Dust : float

class getSensorValue(BaseModel):
    id: int
    Humidity: float
    Temp: float
    Dust: float
    created_at: datetime  # 자동 기록된 날짜

    class Config:
        from_attributes = True