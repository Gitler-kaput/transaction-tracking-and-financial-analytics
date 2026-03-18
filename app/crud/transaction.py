from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate


def get_transactions(db: Session):
    return db.query(Transaction).all()


def create_transaction(db: Session, transaction_data: TransactionCreate):
    transaction = Transaction(
        amount=transaction_data.amount,
        description=transaction_data.description,
        user_id=transaction_data.user_id,
        category_id=transaction_data.category_id,
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_user_summary(db: Session, user_id: int):
    total_transactions = (
        db.query(func.count(Transaction.id))
        .filter(Transaction.user_id == user_id)
        .scalar()
    )

    total_amount = (
        db.query(func.coalesce(func.sum(Transaction.amount), 0))
        .filter(Transaction.user_id == user_id)
        .scalar()
    )

    by_category = (
        db.query(
            Category.name.label("category"),
            func.sum(Transaction.amount).label("total_amount")
        )
        .join(Transaction, Transaction.category_id == Category.id)
        .filter(Transaction.user_id == user_id)
        .group_by(Category.name)
        .all()
    )

    return {
        "user_id": user_id,
        "total_transactions": total_transactions,
        "total_amount": total_amount,
        "by_category": [
            {
                "category": row.category,
                "total_amount": row.total_amount
            }
            for row in by_category
        ]
    }