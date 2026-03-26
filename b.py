import sqlite3
import pandas as pd
# Connect database
conn = sqlite3.connect("orders.sqlite")
print("Database Connected")

# Create table
conn.execute("""
             CREATE TABLE IF NOT EXISTS ORDERS(
             ID INTEGER PRIMARY KEY,
             CUSTOMER TEXT,
             PRODUCT TEXT,
             PRICE REAL,
             QUANTITY INTEGER
             )
             """)
print("Table Created")

# Insert static data
conn.execute("INSERT INTO ORDERS (CUSTOMER, PRODUCT, PRICE, QUANTITY) VALUES ('Rahim', 'Laptop', 50000, 1)")
conn.execute("INSERT INTO ORDERS (CUSTOMER, PRODUCT, PRICE, QUANTITY) VALUES ('Karim', 'Mouse', 500, 2)")
conn.execute("INSERT INTO ORDERS (CUSTOMER, PRODUCT, PRICE, QUANTITY) VALUES ('Aisha', 'Keyboard', 1500, 1)")
# Save
conn.commit()
print("Data Inserted")

# Filter expensive products (>1000)
expensive = pd.read_sql("SELECT * FROM ORDERS WHERE PRICE > 1000", conn)
print("\nExpensive Orders:")
print(expensive)

# 4Sort by price (high to low)
sorted_data = pd.read_sql("SELECT * FROM ORDERS ORDER BY PRICE DESC", conn)
print("\nSorted by Price:")
print(sorted_data)
