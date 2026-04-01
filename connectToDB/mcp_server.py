
from fastapi import FastAPI
import tools

app = FastAPI()

@app.get("/search_products")
def search_products(name: str):
    return tools.search_products(name)

@app.get("/get_product_details")
def get_product_details(id: int):
    return tools.get_product_details(id)

@app.get("/find_orders_by_product")
def find_orders_by_product(product_id: int):
    return tools.find_orders_by_product(product_id)

@app.get("/get_order")
def get_order(id: int):
    return tools.get_order(id)

@app.get("/get_invoice_for_order")
def get_invoice_for_order(order_id: int):
    return tools.get_invoice_for_order(order_id)

@app.get("/get_billing_status")
def get_billing_status(invoice_id: int):
    return tools.get_billing_status(invoice_id)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
