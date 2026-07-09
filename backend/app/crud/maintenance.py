from sqlalchemy.orm import Session
from app.models.maintenance import Maintenance
from app.schemas.maintenance import MaintenanceCreate

def create_maintenance(db: Session, obj: MaintenanceCreate):
    row = Maintenance(**obj.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

def list_maintenance(db: Session):
    return db.query(Maintenance).order_by(Maintenance.ts.desc()).all()