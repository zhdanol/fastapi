from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class AdvertBase(BaseModel):
    title: str
    description: str
    price: float
    author: str
    
class AdvertCreate(AdvertBase):
    pass 

class AdvertUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    author: Optional[str] = None
    
class Advertisement(AdvertBase):
    model_config = ConfigDict(from_attributes=True)
    
    
    id: int
    created_dt: datetime