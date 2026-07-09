from pydantic import BaseModel, ConfigDict
from typing import Optional

class AssetBase(BaseModel):
    name: str
    asset_type: str
    location: Optional[str] = None
    health_score: float = 100.0

class AssetCreate(AssetBase):
    pass

class AssetRead(AssetBase):
    id: int
    model_config = ConfigDict(from_attributes=True)