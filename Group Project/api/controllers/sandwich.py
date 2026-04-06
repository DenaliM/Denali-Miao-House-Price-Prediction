from sqlalchemy.orm import Session
from ..models import sandwiches as models
from ..schemas import sandwiches as schema

def create(db: Session, request: schema.SandwichCreate):
    new_sandwich = models.Sandwich(
        sandwich_name=request.sandwich_name,
        price=request.price,
        category=request.category,
        calories=request.calories
    )
    db.add(new_sandwich)
    db.commit()
    db.refresh(new_sandwich)
    return new_sandwich

def read_all(db: Session):
    return db.query(models.Sandwich).all()

def read_one(db: Session, sandwich_id: int):
    return db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()

def update(db: Session, sandwich_id: int, request: schema.SandwichCreate):
    sandwich = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()
    if not sandwich:
        return None
    sandwich.sandwich_name = request.sandwich_name
    sandwich.price = request.price
    sandwich.category = request.category
    sandwich.calories = request.calories
    db.commit()
    db.refresh(sandwich)
    return sandwich

def delete(db: Session, sandwich_id: int):
    sandwich = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()
    if not sandwich:
        return None
    db.delete(sandwich)
    db.commit()
    return {"ok": True}