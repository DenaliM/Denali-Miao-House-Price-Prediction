from sqlalchemy.orm import Session
from ..models import reviews as models
from ..schemas import reviews as schema

def create(db: Session, request: schema.ReviewCreate):
    new_review = models.Review(
        customer_id=request.customer_id,
        sandwich_id=request.sandwich_id,
        review_text=request.review_text,
        rating=request.rating
    )
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

def read_all(db: Session):
    return db.query(models.Review).all()

def read_one(db: Session, review_id: int):
    return db.query(models.Review).filter(models.Review.id == review_id).first()

def update(db: Session, review_id: int, request: schema.ReviewCreate):
    review = db.query(models.Review).filter(models.Review.id == review_id).first()
    if not review:
        return None
    review.customer_id = request.customer_id
    review.sandwich_id = request.sandwich_id
    review.review_text = request.review_text
    review.rating = request.rating
    db.commit()
    db.refresh(review)
    return review

def delete(db: Session, review_id: int):
    review = db.query(models.Review).filter(models.Review.id == review_id).first()
    if not review:
        return None
    db.delete(review)
    db.commit()
    return {"ok": True}