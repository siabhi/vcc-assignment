from fastapi import FastAPI
import requests

app = FastAPI()

CUSTOMER_SERVICE_URL = "http://localhost:8001"
ORDER_SERVICE_URL = "http://localhost:8002"

@app.get("/getCustomerHistory/{customer_id}")
def get_customer_history(customer_id: int):

    # Call Customer Service
    customer_response = requests.get(
        f"{CUSTOMER_SERVICE_URL}/customers/{customer_id}"
    )
    customer_data = customer_response.json()

    # Call Order Service
    order_response = requests.get(
        f"{ORDER_SERVICE_URL}/orders/{customer_id}"
    )
    order_data = order_response.json()

    return {
        "customer": customer_data,
        "orders": order_data
    }
