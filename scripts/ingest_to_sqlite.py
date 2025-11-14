"""
Ingest CSV files into SQLite database.
Creates tables and loads data from all 5 CSV files.
"""

import sqlite3
import csv
import os
from pathlib import Path

# Database path
DB_PATH = '../db/ecom.db'
DATA_DIR = '../data'

# Ensure db directory exists
os.makedirs('../db', exist_ok=True)

# Remove existing database if it exists
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
    print(f"Removed existing database: {DB_PATH}")

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("="*60)
print("📦 SQLite Database Ingestion")
print("="*60)

# ============================================================================
# 1. CREATE TABLES
# ============================================================================
print("\n📋 Creating tables...")

# Customers table
cursor.execute('''
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT,
        city TEXT,
        state TEXT,
        zip_code TEXT,
        registration_date DATE
    )
''')
print("✓ Created table: customers")

# Products table
cursor.execute('''
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL NOT NULL,
        cost REAL,
        stock_quantity INTEGER,
        supplier TEXT,
        created_date DATE
    )
''')
print("✓ Created table: products")

# Orders table
cursor.execute('''
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL,
        order_date DATETIME NOT NULL,
        status TEXT,
        shipping_address TEXT,
        shipping_city TEXT,
        shipping_state TEXT,
        shipping_zip TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    )
''')
print("✓ Created table: orders")

# Order items table
cursor.execute('''
    CREATE TABLE order_items (
        item_id INTEGER PRIMARY KEY,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        unit_price REAL NOT NULL,
        subtotal REAL NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    )
''')
print("✓ Created table: order_items")

# Payments table
cursor.execute('''
    CREATE TABLE payments (
        payment_id INTEGER PRIMARY KEY,
        order_id INTEGER NOT NULL,
        payment_method TEXT,
        amount REAL NOT NULL,
        payment_date DATETIME,
        status TEXT,
        transaction_id TEXT,
        FOREIGN KEY (order_id) REFERENCES orders(order_id)
    )
''')
print("✓ Created table: payments")

# ============================================================================
# 2. LOAD CSV FILES
# ============================================================================
print("\n📥 Loading CSV files into database...")

def load_csv_to_table(csv_file, table_name):
    """Load a CSV file into a SQLite table."""
    csv_path = os.path.join(DATA_DIR, csv_file)
    
    if not os.path.exists(csv_path):
        print(f"⚠️  Warning: {csv_path} not found. Skipping...")
        return 0
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
        if not rows:
            print(f"⚠️  Warning: {csv_file} is empty. Skipping...")
            return 0
        
        # Get column names
        columns = list(rows[0].keys())
        placeholders = ','.join(['?' for _ in columns])
        column_names = ','.join(columns)
        
        # Insert rows
        for row in rows:
            values = [row[col] for col in columns]
            cursor.execute(f'INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})', values)
        
        count = len(rows)
        print(f"✓ Loaded {csv_file}: {count} rows → {table_name}")
        return count

# Load all CSV files
total_rows = 0
total_rows += load_csv_to_table('customers.csv', 'customers')
total_rows += load_csv_to_table('products.csv', 'products')
total_rows += load_csv_to_table('orders.csv', 'orders')
total_rows += load_csv_to_table('order_items.csv', 'order_items')
total_rows += load_csv_to_table('payments.csv', 'payments')

# Commit changes
conn.commit()

# ============================================================================
# 3. VERIFY DATA
# ============================================================================
print("\n🔍 Verifying data...")

tables = ['customers', 'products', 'orders', 'order_items', 'payments']
for table in tables:
    cursor.execute(f'SELECT COUNT(*) FROM {table}')
    count = cursor.fetchone()[0]
    print(f"✓ {table}: {count} rows")

# ============================================================================
# 4. CREATE INDEXES FOR PERFORMANCE
# ============================================================================
print("\n⚡ Creating indexes for better query performance...")

cursor.execute('CREATE INDEX idx_orders_customer_id ON orders(customer_id)')
cursor.execute('CREATE INDEX idx_order_items_order_id ON order_items(order_id)')
cursor.execute('CREATE INDEX idx_order_items_product_id ON order_items(product_id)')
cursor.execute('CREATE INDEX idx_payments_order_id ON payments(order_id)')

print("✓ Created indexes on foreign keys")

conn.commit()

# Close connection
conn.close()

print("\n" + "="*60)
print("✅ Database ingestion completed successfully!")
print("="*60)
print(f"📁 Database location: {DB_PATH}")
print(f"📊 Total rows loaded: {total_rows}")
print("\n💡 You can now run SQL queries on the database!")

