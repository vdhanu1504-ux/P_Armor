from pydantic import BaseModel, ConfigDict
from datetime import datetime

class MaintenanceBase(BaseModel):
    asset_id: int
    title: str
    priority: str = "medium"
    status: str = "open"

class MaintenanceCreate(MaintenanceBase):
    pass

class MaintenanceRead(MaintenanceBase):
    id: int
    ts: datetime
    model_config = ConfigDict(from_attributes=True)