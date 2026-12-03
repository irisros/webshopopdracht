from fastapi import FastAPI
from pydantic import BaseModel
from Customers.endpoints import router
app = FastAPI()
app.include_router(router)