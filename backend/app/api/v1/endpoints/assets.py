from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.crud.asset import list_assets

router = APIRouter(prefix="/assets", tags=["assets"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("")
def read_assets(db: Session = Depends(get_db)):
    return list_assets(db)