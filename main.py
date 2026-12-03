from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Payments(BaseModel):

# Tijdelijke database
items = {
    1: Item(name="Laptop", price=999.99),
    2: Item(name="Mouse", price=29.99),
    3: Item(name="Keyboard", price=79.99),
}


# Alle items ophalen
