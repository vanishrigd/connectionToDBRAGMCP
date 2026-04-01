
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def execute_query(query: str):
    """
    Executes a natural language query by breaking it down into tool calls.
    """
    print(f"Executing query: {query}")

    # 1. Query Planning (simplified for now)
    # In a real system, an LLM would generate this plan.
    # For the query: "What's the billing status for the latest invoice on my order of 'SuperWidget'?"
    
    # Step 1: Search for the product
    product_name = "SuperWidget"
    response = requests.get(f"{BASE_URL}/search_products", params={"name": product_name})
    products = response.json()
    if not products:
        return "Product not found."
    product_id = products[0]['id']
    print(f"Found product '{product_name}' with ID: {product_id}")

    # Step 2: Find orders for the product
    response = requests.get(f"{BASE_URL}/find_orders_by_product", params={"product_id": product_id})
    orders = response.json()
    if not orders:
        return "No orders found for this product."
    # Assuming the latest order is the first one
    order_id = orders[0]['id']
    print(f"Found order with ID: {order_id}")

    # Step 3: Get the invoice for the order
    response = requests.get(f"{BASE_URL}/get_invoice_for_order", params={"order_id": order_id})
    invoice = response.json()
    if not invoice:
        return "No invoice found for this order."
    invoice_id = invoice['id']
    print(f"Found invoice with ID: {invoice_id}")

    # Step 4: Get the billing status
    response = requests.get(f"{BASE_URL}/get_billing_status", params={"invoice_id": invoice_id})
    billing_info = response.json()
    if not billing_info:
        return "No billing information found for this invoice."
    print(f"Found billing info: {billing_info}")

    # 5. Synthesize the final response
    # In a real system, an LLM would generate this summary.
    summary = (
        f"The billing status for the order of '{product_name}' "
        f"(Order ID: {order_id}) is '{billing_info['status']}'. "
        f"The total amount is ${invoice['amount']}."
    )
    
    return summary

if __name__ == "__main__":
    # To run this, you need to have mcp_server.py running in a separate terminal.
    # You can run it with: uvicorn mcp_server:app --reload
    test_query = "What's the billing status for the latest invoice on my order of 'SuperWidget'?"
    result = execute_query(test_query)
    print("\nFinal Answer:")
    print(result)
