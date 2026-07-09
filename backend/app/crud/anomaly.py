from sqlalchemy.orm import Session
from app.models.anomaly import Anomaly
from app.schemas.anomaly import AnomalyCreate

def create_anomaly(db: Session, obj: AnomalyCreate):
    row = Anomaly(**obj.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

def list_anomalies(db: Session, limit: int = 100):
    return db.query(Anomaly).order_by(Anomaly.ts.desc()).limit(limit).all()