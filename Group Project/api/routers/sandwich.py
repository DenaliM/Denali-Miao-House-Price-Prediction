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