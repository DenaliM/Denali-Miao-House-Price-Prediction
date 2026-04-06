from sqlalchemy.orm import Session
from ..models import customers as models
from ..schemas import customers as schema

def create(db: Session, request: schema.Customer):
    new_customer = models.Customer(
        name=request.name,
        email=request.email,
        phone=request.phone,
        address=request.address
    )
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return new_customer

def read_all(db: Session):
    return db.query(models.Customer).all()

def read_one(db: Session, customer_id: int):
    return db.query(models.Customer).filter(models.Customer.id == customer_id).first()

def update(db: Session, customer_id: int, request: schema.CustomerCreate):
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if not customer:
        return None
    customer.name = request.name
    customer.email = request.email
    customer.phone = request.phone
    customer.address = request.address
    db.commit()
    db.refresh(customer)
    return customer

def delete(db: Session, customer_id: int):
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if not customer:
        return None
    db.delete(customer)
    db.commit()
    return {"ok": True}