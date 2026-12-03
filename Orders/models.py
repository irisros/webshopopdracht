from pydantic import BaseModel

class Order(BaseModel):
    customer_id: int
    total_amount: float
    status: str
    created_at: str