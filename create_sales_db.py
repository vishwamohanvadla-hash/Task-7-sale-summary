import sqlite3

# Connect (creates new DB file if not exist)
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Insert some sample data
rows = [
    ("2025-10-01", "box", 10, 5.0),
    ("2025-10-02", "Book", 4, 50.0),
    ("2025-10-03", "Pencil", 20, 3.0),
    ("2025-10-03", "Book", 2, 50.0),
    ("2025-10-04", "Eraser", 10, 2.0),
    ("2025-10-05", "Pen", 8, 5.0)
]

cursor.executemany("INSERT INTO sales (date, product, quantity, price) VALUES (?, ?, ?, ?)", rows)
conn.commit()
conn.close()

print("✅ sales_data.db created successfully with sample data!")
