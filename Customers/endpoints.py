from fastapi import FastAPI
from Customers.models import Customers
from main import app

@app.get("/customers")
def get_items():
    return Customers

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})


# Nieuw item toevoegen
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"message": "Item added", "item": item}


# Bestaand item aanpassen
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        return {"error": "Item not found"}

    items[item_id] = item
    return {"message": "Item updated", "item": item}


# Item verwijderen
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        return {"error": "Item not found"}

    del items[item_id]
    return {"message": "Item deleted"}