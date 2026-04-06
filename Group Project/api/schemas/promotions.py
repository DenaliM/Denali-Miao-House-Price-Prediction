from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class PromotionBase(BaseModel):
    code: str
    expiration_date: datetime
    discount_percent: float

class PromotionCreate(PromotionBase):
    pass

class Promotion(PromotionBase):
    id: int
    class Config:
        from_attributes = True