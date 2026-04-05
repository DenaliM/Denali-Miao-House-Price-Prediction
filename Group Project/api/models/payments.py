from sqlalchemy import Column, Integer, ForeignKey, String
from ..dependencies.database import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    payment_type = Column(String(100))
    status = Column(String(50))