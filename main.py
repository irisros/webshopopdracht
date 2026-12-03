from fastapi import FastAPI
from Customers.endpoints import router as customer_router
from Orders.endpoints import router as order_router
from Invoices.endpoints import router as invoice_router

app = FastAPI()
app.include_router(customer_router)
app.include_router(order_router)
app.include_router(invoice_router)