from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.db.base import Base

class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    asset_type = Column(String, nullable=False)
    location = Column(String, nullable=True)
    health_score = Column(Float, default=100.0)
    created_at = Column(DateTime, default=datetime.utcnow)