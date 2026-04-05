from sqlalchemy.orm import Session
from ..models import sandwiches as models
from ..schemas import sandwiches as schemas

def create(db: Session, request: schemas.SandwichCreate):
    new_sandwich = models.Sandwich(sandwich_name=request.sandwich_name, price=request.price)
    db.add(new_sandwich)
    db.commit()
    db.refresh(new_sandwich)
    return new_sandwich

def read_all(db: Session):
    return db.query(models.Sandwich).all()