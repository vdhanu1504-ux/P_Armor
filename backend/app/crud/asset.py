from sqlalchemy.orm import Session
from app.models.asset import Asset
from app.schemas.asset import AssetCreate

def create_asset(db: Session, obj: AssetCreate):
    asset = Asset(**obj.model_dump())
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return asset

def list_assets(db: Session):
    return db.query(Asset).all()