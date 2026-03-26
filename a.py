import sqlite3
import pandas as pd

# Connect database
conn = sqlite3.connect('library.sqlite')
print("Database Connected")
conn.execute("DROP TABLE IF EXISTS BOOKS")

# Create table
conn.execute('''
             CREATE TABLE IF NOT EXISTS BOOKS(
             ID INTEGER PRIMARY KEY,
             TITLE TEXT NOT NULL,
             AUTHOR TEXT NOT NULL,
             PRICE REAL,
             YEAR INTEGER
             )
             ''')
print("Table Created")

# Insert static data
conn.execute("INSERT INTO BOOKS (TITLE, AUTHOR, PRICE, YEAR) VALUES ('Python Basics', 'John Doe', 500, 2020)")
conn.execute("INSERT INTO BOOKS (TITLE, AUTHOR, PRICE, YEAR) VALUES ('Data Science Intro', 'Jane Smith', 750, 2021)")
conn.execute("INSERT INTO BOOKS (TITLE, AUTHOR, PRICE, YEAR) VALUES ('Web Development', 'Alex Roy', 600, 2019)")

# Save changes
conn.commit()
print("Data Inserted")

# Show all books
df = pd.read_sql("SELECT * FROM BOOKS", conn)
print("\nALL Books:")
print(df)

# Filter example (books price > 550)
df2 = pd.read_sql("SELECT * FROM BOOKS WHERE PRICE > 550", conn)
print("\nBooks with price > 550:")
print(df2)
