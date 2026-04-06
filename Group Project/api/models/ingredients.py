from sqlalchemy import Column, Float, ForeignKey, Integer, String, DECIMAL, DATETIME
from sqlalchemy.orm import relationship
from ..dependencies.database import Base

class Ingredient(Base):
    __tablename__ = "ingredients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    amount = Column(Float, nullable=False)
    unit = Column(String(100), nullable=False)
    sandwich_id = Column(Integer, ForeignKey("sandwiches.id"))

    sandwich = relationship("Sandwich", back_populates="ingredients")