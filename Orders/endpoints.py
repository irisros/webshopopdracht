from fastapi import FastAPI, APIRouter
from Orders.models import Order
from Orders.datastore import orders

router = APIRouter(prefix= "/orders")

@router.get("")
def get_orders():
    return orders

@router.get("/{order_id}")
def get_order(order_id: int):
    return orders.get(order_id, {"error": "Order not found"})

@router.post("/{order_id}")
def create_customer(order_id: int, order: Order):
    orders[order_id] = order
    return {"message": "Order added", "order": order}

@router.put("/{order_id}")
def update_customer(order_id: int, order: Order):
    if order_id not in orders:
        return {"error": "Order not found"}

    orders[order_id] = order
    return {"message": "Order updated", "order": order}

@router.delete("/{order_id}")
def delete_order(order_id: int):
    if order_id not in orders:
        return {"error": "Order not found"}

    del orders[order_id]
    return {"message": "Order deleted"}