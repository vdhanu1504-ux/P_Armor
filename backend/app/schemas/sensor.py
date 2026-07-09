from pydantic import BaseModel, ConfigDict

class SensorBase(BaseModel):
    asset_id: int
    name: str
    unit: str
    baseline: float = 0.0
    min_value: float = 0.0
    max_value: float = 100.0

class SensorCreate(SensorBase):
    pass

class SensorRead(SensorBase):
    id: int
    model_config = ConfigDict(from_attributes=True)