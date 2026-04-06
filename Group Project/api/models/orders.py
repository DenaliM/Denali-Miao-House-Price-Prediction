from sqlalchemy import Column, ForeignKey, Integer, String, DECIMAL, DATETIME
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..dependencies.database import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    customer_name = Column(String(100))
    order_date = Column(DATETIME, nullable=False, server_default=func.now())
    status = Column(String(50))
    total_price = Column(DECIMAL(10, 2))
    description = Column(String(300))
    tracking_number = Column(String(100), nullable=True)

    order_details = relationship("OrderDetail", back_populates="order")
    customer = relationship("Customer", back_populates="orders")
    payment = relationship("Payment", back_populates="order", uselist=False)