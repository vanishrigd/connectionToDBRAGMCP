
import sqlite3

def insert_products():
    conn = sqlite3.connect('rag_database.db')
    cursor = conn.cursor()

    computer_parts = [
        (4, 'CPU', 299.99),
        (5, 'GPU', 499.99),
        (6, 'RAM 16GB', 79.99),
        (7, 'Motherboard', 149.99),
        (8, 'SSD 1TB', 89.99)
    ]

    cursor.executemany('INSERT OR IGNORE INTO Product VALUES (?,?,?)', computer_parts)

    conn.commit()
    conn.close()
    print("Computer parts data inserted successfully.")

if __name__ == '__main__':
    insert_products()
