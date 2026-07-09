from pydantic import BaseModel, ConfigDict
from datetime import datetime

class TelemetryBase(BaseModel):
    asset_id: int
    sensor_name: str
    value: float
    status: str = "normal"

class TelemetryCreate(TelemetryBase):
    pass

class TelemetryRead(TelemetryBase):
    id: int
    ts: datetime
    model_config = ConfigDict(from_attributes=True)