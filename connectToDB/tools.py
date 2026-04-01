
import sqlite3

def get_db_connection():
    conn = sqlite3.connect('rag_database.db')
    conn.row_factory = sqlite3.Row
    return conn

def search_products(name: str):
    """Searches for products by name."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Product WHERE name LIKE ?", ('%' + name + '%',))
    products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return products

def get_product_details(id: int):
    """Gets details for a specific product by its ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Product WHERE id = ?", (id,))
    product = dict(cursor.fetchone())
    conn.close()
    return product

def find_orders_by_product(product_id: int):
    """Finds orders containing a specific product."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM \"Order\" WHERE product_id = ?", (product_id,))
    orders = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return orders

def get_order(id: int):
    """Gets details for a specific order by its ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM \"Order\" WHERE id = ?", (id,))
    order = dict(cursor.fetchone())
    conn.close()
    return order

def get_invoice_for_order(order_id: int):
    """Gets the invoice for a specific order."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Invoice WHERE order_id = ?", (order_id,))
    invoice = dict(cursor.fetchone())
    conn.close()
    return invoice

def get_billing_status(invoice_id: int):
    """Gets the billing status for a specific invoice."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Billing WHERE invoice_id = ?", (invoice_id,))
    billing_info = dict(cursor.fetchone())
    conn.close()
    return billing_info
