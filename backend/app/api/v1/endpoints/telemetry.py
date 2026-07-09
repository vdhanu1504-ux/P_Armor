from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.crud.telemetry import list_telemetry

router = APIRouter(prefix="/telemetry", tags=["telemetry"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("")
def read_telemetry(limit: int = 100, db: Session = Depends(get_db)):
    return list_telemetry(db, limit=limit)