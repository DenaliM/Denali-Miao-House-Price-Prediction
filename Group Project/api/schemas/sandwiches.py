from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SandwichBase(BaseModel):
    sandwich_name: str
    price: float
    category: Optional[str]
    calories: Optional[int]


class SandwichCreate(SandwichBase):
    sandwich_name: str
    price: float


class SandwichUpdate(BaseModel):
    sandwich_name: str
    price: float


class Sandwich(SandwichBase):
    id: int

    class ConfigDict:
        from_attributes = True