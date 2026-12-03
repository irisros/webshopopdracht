from fastapi import FastAPI, APIRouter
from Customers.models import Customer
from Customers.datastore import customers

router = APIRouter(prefix= "/customers")

@router.get("")
def get_customers():
    return customers

@router.get("/{customer_id}")
def get_customer(customer_id: int):
    return customers.get(customer_id, {"error": "Customer not found"})

@router.post("/{customer_id}")
def create_customer(customer_id: int, customer: Customer):
    customers[customer_id] = customer
    return {"message": "Customer added", "customer": customer}

@router.put("/{customer_id}")
def update_customer(customer_id: int, customer: Customer):
    if customer_id not in customers:
        return {"error": "Item not found"}

    customers[customer_id] = customer
    return {"message": "Customer updated", "customer": customer}

@router.delete("/{customer_id}")
def delete_customer(customer_id: int):
    if customer_id not in customers:
        return {"error": "Customer not found"}

    del customers[customer_id]
    return {"message": "customer deleted"}