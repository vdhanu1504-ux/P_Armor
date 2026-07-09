import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.db.seed_data import seed_demo_data
from app.websocket.manager import manager
from app.services.telemetry_service import run_simulator

from app.models.asset import Asset
from app.models.sensor import Sensor
from app.models.telemetry import Telemetry
from app.models.anomaly import Anomaly
from app.models.maintenance import Maintenance
from app.models.user import User

simulator_task = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global simulator_task
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_demo_data(db)
    finally:
        db.close()
    simulator_task = asyncio.create_task(run_simulator(SessionLocal, asset_id=1))
    yield
    if simulator_task:
        simulator_task.cancel()

app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.websocket("/ws/telemetry")
async def ws_telemetry(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        manager.disconnect(websocket)