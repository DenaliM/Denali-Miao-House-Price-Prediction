from sqlalchemy import Column, DECIMAL, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from ..dependencies.database import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    payment_type = Column(String(100))
    status = Column(String(50))
    amount = Column(DECIMAL(50, 2), nullable=False, server_default='0.0')
    card_number = Column(String(50), nullable=True)

    order = relationship("Order", back_populates="payment")