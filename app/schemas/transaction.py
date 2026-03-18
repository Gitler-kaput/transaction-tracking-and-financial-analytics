from decimal import Decimal
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TransactionCreate(BaseModel):
    amount: Decimal = Field(gt=0)
    description: str
    user_id: int
    category_id: int


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    amount: Decimal
    description: str
    created_at: datetime
    user_id: int
    category_id: int


class CategorySummary(BaseModel):
    category: str
    total_amount: Decimal


class UserSummaryResponse(BaseModel):
    user_id: int
    total_transactions: int
    total_amount: Decimal
    by_category: list[CategorySummary]