from sqlalchemy.orm import Session
from ..models import payments as models
from ..schemas import payments as schema

def create(db: Session, request: schema.PaymentCreate):
    new_payment = models.Payment(
        order_id=request.order_id,
        card_number=request.card_number,
        payment_type=request.payment_type,
        amount=request.amount,
        status=request.status
    )
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    return new_payment

def read_all(db: Session):
    return db.query(models.Payment).all()

def read_one(db: Session, payment_id: int):
    return db.query(models.Payment).filter(models.Payment.id == payment_id).first()

def update(db: Session, payment_id: int, request: schema.PaymentCreate):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if not payment:
        return None
    payment.order_id = request.order_id
    payment.card_number = request.card_number
    payment.payment_type = request.payment_type
    payment.status = request.status
    db.commit()
    db.refresh(payment)
    return payment

def delete(db: Session, payment_id: int):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if not payment:
        return None
    db.delete(payment)
    db.commit()
    return {"ok": True}