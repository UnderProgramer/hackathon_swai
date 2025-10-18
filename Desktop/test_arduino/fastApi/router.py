from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from database import get_db
import models, schemas

router = APIRouter()

@router.post("/", response_model=schemas.BaseModel)
async def create_value(value: schemas.SensorValueCreate, db: AsyncSession = Depends(get_db)):
    new = models.SensorValues(Humidity=value.Humidity, Temp=value.Temp, Dust=value.Dust)
    db.add(new)
    await db.commit()
    await db.refresh(new)
    return new

@router.get("/", response_model=list[schemas.getSensorValue])
async def list_value(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.SensorValues))
    return result.scalars().all()
