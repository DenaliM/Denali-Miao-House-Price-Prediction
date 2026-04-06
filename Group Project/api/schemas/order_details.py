from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from .sandwiches import Sandwich

class OrderDetailBase(BaseModel):
    order_id: int
    sandwich_id: Optional[int]
    amount: int = 1


class OrderDetailCreate(OrderDetailBase):
    pass

class OrderDetailUpdate(BaseModel):
    order_id: Optional[int] = None
    sandwich_id: Optional[int] = None
    amount: Optional[int] = None


class OrderDetail(OrderDetailBase):
    id: Optional[int]
    order_id: Optional[int]
    sandwich: Optional[Sandwich] = None

    class ConfigDict:
        orm_mode = True