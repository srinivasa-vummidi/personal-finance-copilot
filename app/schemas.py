from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field

class TransactionCreate(BaseModel):
    amount: Decimal = Field(gt=0, decimal_places=2)
    currency: Literal["INR", "USD","EUR"]
    category: str = Field(min_length=1)
    description: str | None = None

class Transaction(TransactionCreate):
    id:int
    pass