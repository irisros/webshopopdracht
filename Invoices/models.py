from pydantic import BaseModel

class Invoice(BaseModel):
    order_id: int
    amount: float
    paid: bool
