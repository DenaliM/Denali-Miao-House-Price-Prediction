from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..controllers import sandwich as controller
from ..schemas import sandwiches as schema
from ..dependencies.database import get_db

router = APIRouter(
    prefix="/sandwiches",
    tags=["Sandwiches"]
)

@router.post("/", response_model=schema.Sandwich)
def create(request: schema.SandwichCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)

@router.get("/", response_model=list[schema.Sandwich])
def read_all(db: Session = Depends(get_db)):
    return controller.read_all(db)

@router.get("/{review_id}", response_model=schema.Sandwich)
def read_one(sandwich_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db, sandwich_id=sandwich_id)

@router.put("/{review_id}", response_model=schema.Sandwich)
def update(sandwich_id: int, request: schema.SandwichCreate, db: Session = Depends(get_db)):
    return controller.update(db=db, sandwich_id=sandwich_id, request=request)

@router.delete("/{review_id}")
def delete(sandwich_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, sandwich_id=sandwich_id)