from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class PaymentBase(BaseModel):
    order_id: int
    card_number: str
    payment_type: str
    amount: float
    status: Optional[str] = "pending"

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    id: int
    class Config:
        from_attributes = True
