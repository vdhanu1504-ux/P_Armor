from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from app.db.base import Base

class Telemetry(Base):
    __tablename__ = "telemetry"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    sensor_name = Column(String, nullable=False)
    value = Column(Float, nullable=False)
    status = Column(String, default="normal")
    ts = Column(DateTime, default=datetime.utcnow, index=True)