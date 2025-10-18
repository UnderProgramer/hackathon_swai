# main.py
from fastapi import FastAPI
import router  # sensor.py 라우터

from database import engine
from models import Base

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        # 테이블 생성
        await conn.run_sync(Base.metadata.create_all)

# 라우터 등록
app.include_router(router.router, prefix="/sensor", tags=["sensor"])
