from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from app.db.base import Base

class Anomaly(Base):
    __tablename__ = "anomalies"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    severity = Column(String, nullable=False)
    message = Column(String, nullable=False)
    score = Column(Float, default=0.0)
    ts = Column(DateTime, default=datetime.utcnow)