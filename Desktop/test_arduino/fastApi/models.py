from sqlalchemy import Column, Integer, Float, DateTime, func
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class SensorValues(Base):
    __tablename__ = "sensorValue"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    Humidity = Column(Float)
    Temp = Column(Float)
    Dust = Column(Float)
