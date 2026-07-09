import asyncio
from sqlalchemy.orm import Session
from app.crud.telemetry import create_telemetry
from app.schemas.telemetry import TelemetryCreate
from app.services.simulator_service import build_sample
from app.websocket.manager import manager

async def run_simulator(db_session_factory, asset_id: int = 1):
    step = 0
    while True:
        step += 1
        payload = build_sample(asset_id, step)
        db: Session = db_session_factory()
        try:
            row = create_telemetry(db, TelemetryCreate(**payload))
        finally:
            db.close()

        await manager.broadcast({
            "id": row.id,
            "asset_id": row.asset_id,
            "sensor_name": row.sensor_name,
            "value": row.value,
            "status": row.status,
            "ts": row.ts.isoformat(),
        })

        await asyncio.sleep(1)