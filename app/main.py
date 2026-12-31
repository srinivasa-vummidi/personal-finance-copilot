from fastapi import FastAPI
from uuid import uuid4
from app.schemas import TransactionCreate, Transaction

app = FastAPI(title="Personal Finance Copilot")

transactions:list[Transaction] = []


def generate_transaction_id() -> str:
    return len(transactions) + 1

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/transactions",
          response_model=Transaction,
          status_code=201
)
def create_transaction(transaction: TransactionCreate):
    id = generate_transaction_id()
    new_transaction = Transaction(
        id=len(transactions)+1,
        **transaction.model_dump() 
    )

    transactions.append(new_transaction)

    return new_transaction

@app.get("/transactions", response_model=list[Transaction])
def get_transaction():
    return transactions
