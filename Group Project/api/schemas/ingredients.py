from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class IngredientBase(BaseModel):
    name: str
    amount: float
    unit: str
    sandwich_id: Optional[int] = None

class IngredientCreate(IngredientBase):
    pass

class IngredientUpdate(BaseModel):
    name: str
    amount: Optional[int] = None
    unit: Optional[str] = None
    sandwich_id: Optional[int] = None

class Ingredient(IngredientBase):
    id: int
    class Config:
        from_attributes = True