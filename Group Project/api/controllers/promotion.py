from sqlalchemy.orm import Session
from ..models import promotions as models
from ..schemas import promotions as schema

def create(db: Session, request: schema.PromotionCreate):
    new_promo = models.Promotion(
        code=request.code,
        expiration_date=request.expiration_date,
        discount_percent=request.discount_percent
    )
    db.add(new_promo)
    db.commit()
    db.refresh(new_promo)
    return new_promo

def read_all(db: Session):
    return db.query(models.Promotion).all()

def read_one(db: Session, promo_id: int):
    return db.query(models.Promotion).filter(models.Promotion.id == promo_id).first()

def update(db: Session, promo_id: int, request: schema.PromotionCreate):
    promo = db.query(models.Promotion).filter(models.Promotion.id == promo_id).first()
    if not promo:
        return None
    promo.code = request.code
    promo.expiration_date = request.expiration_date
    promo.discount_percent = request.discount_percent
    db.commit()
    db.refresh(promo)
    return promo

def delete(db: Session, promo_id: int):
    promo = db.query(models.Promotion).filter(models.Promotion.id == promo_id).first()
    if not promo:
        return None
    db.delete(promo)
    db.commit()
    return {"ok": True}