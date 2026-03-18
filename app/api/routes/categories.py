from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.crud.category import create_category, get_categories, get_category_by_name
from app.db import get_db
from app.schemas.category import CategoryCreate, CategoryResponse

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.post("/", response_model=CategoryResponse, status_code=201)
def create_new_category(category: CategoryCreate, db: Session = Depends(get_db)):
    existing_category = get_category_by_name(db, category.name)
    if existing_category:
        raise HTTPException(status_code=400, detail="Category already exists")

    return create_category(db, category)


@router.get("/", response_model=list[CategoryResponse])
def read_categories(db: Session = Depends(get_db)):
    return get_categories(db)