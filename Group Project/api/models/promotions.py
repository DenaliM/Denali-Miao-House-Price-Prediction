from sqlalchemy import Column, Integer, String
from ..dependencies.database import Base

class Promotion(Base):
    __tablename__ = "promotions"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(100))
    expiration_date = Column(String(100))