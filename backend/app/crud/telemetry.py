from sqlalchemy.orm import Session
from app.models.telemetry import Telemetry
from app.schemas.telemetry import TelemetryCreate

def create_telemetry(db: Session, obj: TelemetryCreate):
    row = Telemetry(**obj.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

def list_telemetry(db: Session, limit: int = 100):
    return db.query(Telemetry).order_by(Telemetry.ts.desc()).limit(limit).all()