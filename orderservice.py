from fastapi import FastAPI

app = FastAPI()

# Dummy order database
orders = [
    {"order_id": 101, "customer_id": 1, "item": "Laptop", "amount": 75000},
    {"order_id": 102, "customer_id": 1, "item": "Mouse", "amount": 500},
    {"order_id": 103, "customer_id": 2, "item": "Keyboard", "amount": 1500},
]

@app.get("/orders/{customer_id}")
def get_orders(customer_id: int):
    customer_orders = [order for order in orders if order["customer_id"] == customer_id]
    return customer_orders
