"""
Run SQL queries and display results in table format.
"""

import sqlite3
from pathlib import Path

# Database path
DB_PATH = Path(__file__).parent.parent / 'db' / 'ecom.db'

# Connect to database
conn = sqlite3.connect(str(DB_PATH))
cursor = conn.cursor()

print("="*100)
print("QUERY 1: TOTAL REVENUE PER CUSTOMER")
print("="*100)
print("Join: customers + orders + payments\n")

query1 = """
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.email,
    c.city,
    c.state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COALESCE(SUM(p.amount), 0) AS total_revenue,
    COALESCE(AVG(p.amount), 0) AS avg_order_value
FROM 
    customers c
LEFT JOIN 
    orders o ON c.customer_id = o.customer_id
LEFT JOIN 
    payments p ON o.order_id = p.order_id AND p.status = 'Completed'
GROUP BY 
    c.customer_id, c.first_name, c.last_name, c.email, c.city, c.state
ORDER BY 
    total_revenue DESC
LIMIT 20
"""

cursor.execute(query1)
results1 = cursor.fetchall()
columns1 = [description[0] for description in cursor.description]

# Print header
header1 = " | ".join(f"{col:15}" for col in columns1)
print(header1)
print("-" * len(header1))

# Print rows
for row in results1:
    row_str = " | ".join(f"{str(val):15}" for val in row)
    print(row_str)

print(f"\nTotal rows: {len(results1)}\n")

print("\n" + "="*100)
print("QUERY 2: TOP-SELLING PRODUCTS")
print("="*100)
print("Join: products + order_items\n")

query2 = """
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    p.price,
    SUM(oi.quantity) AS total_quantity_sold,
    COUNT(DISTINCT oi.order_id) AS number_of_orders,
    SUM(oi.subtotal) AS total_revenue,
    SUM(oi.subtotal) - (SUM(oi.quantity) * p.cost) AS total_profit
FROM 
    products p
INNER JOIN 
    order_items oi ON p.product_id = oi.product_id
GROUP BY 
    p.product_id, p.product_name, p.category, p.price, p.cost
ORDER BY 
    total_quantity_sold DESC
LIMIT 20
"""

cursor.execute(query2)
results2 = cursor.fetchall()
columns2 = [description[0] for description in cursor.description]

# Print header
header2 = " | ".join(f"{col:20}" for col in columns2)
print(header2)
print("-" * len(header2))

# Print rows
for row in results2:
    row_str = " | ".join(f"{str(val):20}" for val in row)
    print(row_str)

print(f"\nTotal rows: {len(results2)}\n")

print("\n" + "="*100)
print("QUERY 3: DETAILED ORDER SUMMARY REPORT")
print("="*100)
print("Join: Full chain (customers → orders → order_items → products → payments)\n")

query3 = """
SELECT 
    o.order_id,
    o.order_date,
    o.status AS order_status,
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.email AS customer_email,
    c.city AS customer_city,
    c.state AS customer_state,
    COUNT(oi.item_id) AS number_of_items,
    SUM(oi.quantity) AS total_quantity,
    SUM(oi.subtotal) AS order_subtotal,
    p.payment_method,
    p.amount AS payment_amount,
    p.status AS payment_status,
    p.payment_date,
    p.transaction_id
FROM 
    orders o
INNER JOIN 
    customers c ON o.customer_id = c.customer_id
INNER JOIN 
    order_items oi ON o.order_id = oi.order_id
LEFT JOIN 
    payments p ON o.order_id = p.order_id
GROUP BY 
    o.order_id, o.order_date, o.status, c.customer_id, c.first_name, 
    c.last_name, c.email, c.city, c.state, p.payment_method, 
    p.amount, p.status, p.payment_date, p.transaction_id
ORDER BY 
    o.order_date DESC
LIMIT 50
"""

cursor.execute(query3)
results3 = cursor.fetchall()
columns3 = [description[0] for description in cursor.description]

# Print header
header3 = " | ".join(f"{col:15}" for col in columns3)
print(header3)
print("-" * len(header3))

# Print rows
for row in results3:
    row_str = " | ".join(f"{str(val):15}" for val in row)
    print(row_str)

print(f"\nTotal rows: {len(results3)}\n")

conn.close()
print("="*100)
print("✅ All queries executed successfully!")
print("="*100)

