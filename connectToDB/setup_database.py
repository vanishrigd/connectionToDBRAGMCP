
import sqlite3

def setup_database():
    conn = sqlite3.connect('rag_database.db')
    cursor = conn.cursor()

    # Create Product table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Product (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price REAL NOT NULL
    )
    ''')

    # Create Order table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS "Order" (
        id INTEGER PRIMARY KEY,
        product_id INTEGER,
        customer_id INTEGER,
        quantity INTEGER,
        FOREIGN KEY (product_id) REFERENCES Product(id)
    )
    ''')

    # Create Invoice table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Invoice (
        id INTEGER PRIMARY KEY,
        order_id INTEGER,
        amount REAL,
        FOREIGN KEY (order_id) REFERENCES "Order"(id)
    )
    ''')

    # Create Billing table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Billing (
        id INTEGER PRIMARY KEY,
        invoice_id INTEGER,
        status TEXT,
        FOREIGN KEY (invoice_id) REFERENCES Invoice(id)
    )
    ''')

    # Insert mock data
    products = [
        (1, 'SuperWidget', 29.99),
        (2, 'MegaWidget', 59.99),
        (3, 'GigaWidget', 99.99), (4, 'CPU', 299.99),
        (5, 'GPU', 499.99),
        (6, 'RAM 16GB', 79.99),
        (7, 'Motherboard', 149.99),
        (8, 'SSD 1TB', 89.99)
    ]
    cursor.executemany('INSERT OR IGNORE INTO Product VALUES (?,?,?)', products)

    orders = [
        (1, 1, 101, 2),
        (2, 2, 102, 1),
        (3, 3, 101, 5)
    ]
    cursor.executemany('INSERT OR IGNORE INTO "Order" VALUES (?,?,?,?)', orders)

    invoices = [
        (1, 1, 59.98),
        (2, 2, 59.99),
        (3, 3, 499.95)
    ]
    cursor.executemany('INSERT OR IGNORE INTO Invoice VALUES (?,?,?)', invoices)

    billing = [
        (1, 1, 'Paid'),
        (2, 2, 'Pending'),
        (3, 3, 'Paid')
    ]
    cursor.executemany('INSERT OR IGNORE INTO Billing VALUES (?,?,?)', billing)

    conn.commit()
    conn.close()
    print("Database setup complete.")

if __name__ == '__main__':
    setup_database()
