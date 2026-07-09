from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.db.base import Base

class Sensor(Base):
    __tablename__ = "sensors"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    name = Column(String, nullable=False)
    unit = Column(String, nullable=False)
    baseline = Column(Float, default=0.0)
    min_value = Column(Float, default=0.0)
    max_value = Column(Float, default=100.0)