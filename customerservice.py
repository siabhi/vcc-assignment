from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Dummy database
customers = {
    1: {"id": 1, "name": "Abhishek Singh", "email": "abhishek@example.com"},
    2: {"id": 2, "name": "Rahul Sharma", "email": "rahul@example.com"},
}

@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    return customers.get(customer_id, {"error": "Customer not found"})
