from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from ..models import ingredients as model
from sqlalchemy.exc import SQLAlchemyError


def create(db: Session, request):
    new_item = model.Ingredient(
        name=request.name,
        amount=request.amount,
        unit=request.unit,
        sandwich_id=request.sandwich_id
    )

    try:
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)

    return new_item


def read_all(db: Session):
    try:
        result = db.query(model.Ingredient).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, ingredient_id: int):
    try:
        item = db.query(model.Ingredient).filter(model.Ingredient.id == ingredient_id).first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ingredient not found!")
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item


def update(db: Session, ingredient_id: int, request):
    try:
        item_query = db.query(model.Ingredient).filter(model.Ingredient.id == ingredient_id)
        item = item_query.first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ingredient not found!")

        update_data = request.dict(exclude_unset=True)
        item_query.update(update_data, synchronize_session=False)
        db.commit()
        db.refresh(item)
    except SQLAlchemyError as e:
        error = str(e)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)

    return item


def delete(db: Session, ingredient_id: int):
    try:
        item_query = db.query(model.Ingredient).filter(model.Ingredient.id == ingredient_id)
        item = item_query.first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ingredient not found!")

        item_query.delete(synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)

    return Response(status_code=status.HTTP_204_NO_CONTENT)