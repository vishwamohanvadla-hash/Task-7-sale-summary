import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Connect to the database
conn = sqlite3.connect("sales_data.db")

# 2️⃣ Run SQL query to get total quantity & revenue per product
query = """
SELECT 
    product,
    SUM(quantity) AS total_qty,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""

# 3️⃣ Load results into pandas DataFrame
df = pd.read_sql_query(query, conn)
print("📦 Sales Summary:")
print(df)
# 4️⃣ Create a bar chart
plt.figure(figsize=(8,5))
plt.bar(df["product"], df["revenue"], color="skyblue")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()

conn.close()
