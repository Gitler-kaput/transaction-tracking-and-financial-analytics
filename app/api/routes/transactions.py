from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.crud.category import get_category_by_id
from app.crud.transaction import create_transaction, get_transactions, get_user_summary
from app.db import get_db
from app.models.user import User
from app.schemas.transaction import TransactionCreate, TransactionResponse, UserSummaryResponse

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/", response_model=TransactionResponse, status_code=201)
def create_new_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == transaction.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    category = get_category_by_id(db, transaction.category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    return create_transaction(db, transaction)


@router.get("/", response_model=list[TransactionResponse])
def read_transactions(db: Session = Depends(get_db)):
    return get_transactions(db)


@router.get("/summary/{user_id}", response_model=UserSummaryResponse)
def read_user_summary(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return get_user_summary(db, user_id)