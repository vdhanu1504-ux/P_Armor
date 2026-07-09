from pydantic import BaseModel, ConfigDict
from datetime import datetime

class AnomalyBase(BaseModel):
    asset_id: int
    severity: str
    message: str
    score: float = 0.0

class AnomalyCreate(AnomalyBase):
    pass

class AnomalyRead(AnomalyBase):
    id: int
    ts: datetime
    model_config = ConfigDict(from_attributes=True)