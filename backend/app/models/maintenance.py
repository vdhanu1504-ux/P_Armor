from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.db.base import Base

class Maintenance(Base):
    __tablename__ = "maintenance"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    title = Column(String, nullable=False)
    priority = Column(String, default="medium")
    status = Column(String, default="open")
    ts = Column(DateTime, default=datetime.utcnow)