from pydantic import BaseModel

class Customers(BaseModel):
    name: str
    email: str
    leeftijd: str
    address: str