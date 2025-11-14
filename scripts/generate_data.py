"""
Generate synthetic e-commerce data for 5 CSV files:
- customers.csv
- products.csv
- orders.csv
- order_items.csv
- payments.csv
"""

import csv
import random
from datetime import datetime, timedelta
import os

# Set random seed for reproducibility
random.seed(42)

# Ensure data directory exists
os.makedirs('../data', exist_ok=True)

# ============================================================================
# 1. CUSTOMERS.CSV
# ============================================================================
print("Generating customers.csv...")
customer_names = [
    "John Smith", "Emily Johnson", "Michael Brown", "Sarah Davis", "David Wilson",
    "Jessica Martinez", "Christopher Anderson", "Ashley Taylor", "Matthew Thomas",
    "Amanda Jackson", "Daniel White", "Melissa Harris", "James Martin", "Nicole Thompson",
    "Robert Garcia", "Michelle Martinez", "William Rodriguez", "Kimberly Lewis",
    "Joseph Lee", "Lisa Walker", "Andrew Hall", "Nancy Allen", "Ryan Young",
    "Karen King", "Kevin Wright", "Betty Lopez", "Brian Hill", "Helen Scott",
    "Jason Green", "Sandra Adams", "Eric Baker", "Donna Nelson", "Steven Carter",
    "Carol Mitchell", "Mark Perez", "Ruth Roberts", "Paul Turner", "Sharon Phillips",
    "Kenneth Campbell", "Catherine Parker", "Joshua Evans", "Deborah Edwards",
    "Timothy Collins", "Rachel Stewart", "Sean Sanchez", "Laura Morris",
    "Nathan Rogers", "Maria Reed", "Brandon Cook", "Jennifer Morgan"
]

cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia",
          "San Antonio", "San Diego", "Dallas", "San Jose", "Austin", "Jacksonville",
          "San Francisco", "Columbus", "Fort Worth", "Charlotte", "Seattle", "Denver"]

states = ["NY", "CA", "IL", "TX", "AZ", "PA", "TX", "CA", "TX", "CA", "TX", "FL",
          "CA", "OH", "TX", "NC", "WA", "CO"]

customers = []
for i in range(1, 501):  # 500 customers
    customers.append({
        'customer_id': i,
        'first_name': customer_names[i % len(customer_names)].split()[0],
        'last_name': customer_names[i % len(customer_names)].split()[1],
        'email': f"customer{i}@email.com",
        'phone': f"{random.randint(200, 999)}-{random.randint(200, 999)}-{random.randint(1000, 9999)}",
        'city': random.choice(cities),
        'state': random.choice(states),
        'zip_code': f"{random.randint(10000, 99999)}",
        'registration_date': (datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1000))).strftime('%Y-%m-%d')
    })

with open('../data/customers.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=customers[0].keys())
    writer.writeheader()
    writer.writerows(customers)

print(f"✓ Generated customers.csv with {len(customers)} rows")

# ============================================================================
# 2. PRODUCTS.CSV
# ============================================================================
print("Generating products.csv...")
product_categories = ["Electronics", "Clothing", "Home & Garden", "Sports", "Books",
                     "Toys", "Beauty", "Automotive", "Food & Beverage", "Health"]

product_names = {
    "Electronics": ["Smartphone", "Laptop", "Tablet", "Headphones", "Smartwatch", "Camera", "Speaker"],
    "Clothing": ["T-Shirt", "Jeans", "Dress", "Jacket", "Shoes", "Hat", "Socks"],
    "Home & Garden": ["Lamp", "Chair", "Table", "Plant Pot", "Garden Tool", "Cushion", "Vase"],
    "Sports": ["Basketball", "Tennis Racket", "Yoga Mat", "Dumbbells", "Running Shoes", "Bike", "Helmet"],
    "Books": ["Novel", "Textbook", "Cookbook", "Biography", "Mystery", "Science Fiction", "History"],
    "Toys": ["Action Figure", "Board Game", "Puzzle", "Doll", "RC Car", "Building Blocks", "Stuffed Animal"],
    "Beauty": ["Shampoo", "Lipstick", "Perfume", "Face Cream", "Nail Polish", "Sunscreen", "Serum"],
    "Automotive": ["Car Battery", "Tire", "Oil Filter", "Brake Pad", "Headlight", "Wiper Blade", "Air Freshener"],
    "Food & Beverage": ["Coffee", "Tea", "Chocolate", "Snacks", "Juice", "Cereal", "Pasta"],
    "Health": ["Vitamins", "Protein Powder", "First Aid Kit", "Thermometer", "Bandage", "Pain Relief", "Supplements"]
}

products = []
for i in range(1, 401):  # 400 products
    category = random.choice(product_categories)
    product_name = random.choice(product_names[category])
    products.append({
        'product_id': i,
        'product_name': f"{product_name} {i}",
        'category': category,
        'price': round(random.uniform(9.99, 999.99), 2),
        'cost': round(random.uniform(5.00, 600.00), 2),
        'stock_quantity': random.randint(0, 500),
        'supplier': f"Supplier {random.randint(1, 50)}",
        'created_date': (datetime(2019, 1, 1) + timedelta(days=random.randint(0, 1200))).strftime('%Y-%m-%d')
    })

with open('../data/products.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=products[0].keys())
    writer.writeheader()
    writer.writerows(products)

print(f"✓ Generated products.csv with {len(products)} rows")

# ============================================================================
# 3. ORDERS.CSV
# ============================================================================
print("Generating orders.csv...")
order_statuses = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled"]

orders = []
order_id = 1
start_date = datetime(2022, 1, 1)
end_date = datetime(2024, 12, 31)
date_range = (end_date - start_date).days

for i in range(800):  # 800 orders
    order_date = start_date + timedelta(days=random.randint(0, date_range))
    orders.append({
        'order_id': order_id,
        'customer_id': random.randint(1, 500),
        'order_date': order_date.strftime('%Y-%m-%d %H:%M:%S'),
        'status': random.choice(order_statuses),
        'shipping_address': f"{random.randint(100, 9999)} Main St",
        'shipping_city': random.choice(cities),
        'shipping_state': random.choice(states),
        'shipping_zip': f"{random.randint(10000, 99999)}"
    })
    order_id += 1

with open('../data/orders.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=orders[0].keys())
    writer.writeheader()
    writer.writerows(orders)

print(f"✓ Generated orders.csv with {len(orders)} rows")

# ============================================================================
# 4. ORDER_ITEMS.CSV
# ============================================================================
print("Generating order_items.csv...")
order_items = []
item_id = 1

# Create order_items for each order
for order in orders:
    num_items = random.randint(1, 5)  # 1-5 items per order
    for _ in range(num_items):
        product = random.choice(products)
        quantity = random.randint(1, 10)
        unit_price = product['price']
        order_items.append({
            'item_id': item_id,
            'order_id': order['order_id'],
            'product_id': product['product_id'],
            'quantity': quantity,
            'unit_price': unit_price,
            'subtotal': round(quantity * unit_price, 2)
        })
        item_id += 1

with open('../data/order_items.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=order_items[0].keys())
    writer.writeheader()
    writer.writerows(order_items)

print(f"✓ Generated order_items.csv with {len(order_items)} rows")

# ============================================================================
# 5. PAYMENTS.CSV
# ============================================================================
print("Generating payments.csv...")
payment_methods = ["Credit Card", "Debit Card", "PayPal", "Bank Transfer", "Cash on Delivery"]
payment_statuses = ["Completed", "Pending", "Failed", "Refunded"]

payments = []
payment_id = 1

# Create payments for most orders (some orders might not have payments yet)
for order in orders:
    if random.random() > 0.1:  # 90% of orders have payments
        payment_date = datetime.strptime(order['order_date'], '%Y-%m-%d %H:%M:%S') + timedelta(
            hours=random.randint(0, 48))
        # Calculate total from order_items
        order_total = sum(item['subtotal'] for item in order_items if item['order_id'] == order['order_id'])
        
        payments.append({
            'payment_id': payment_id,
            'order_id': order['order_id'],
            'payment_method': random.choice(payment_methods),
            'amount': round(order_total, 2),
            'payment_date': payment_date.strftime('%Y-%m-%d %H:%M:%S'),
            'status': random.choice(payment_statuses),
            'transaction_id': f"TXN{random.randint(100000, 999999)}"
        })
        payment_id += 1

with open('../data/payments.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=payments[0].keys())
    writer.writeheader()
    writer.writerows(payments)

print(f"✓ Generated payments.csv with {len(payments)} rows")

print("\n" + "="*60)
print("✅ All CSV files generated successfully!")
print("="*60)
print(f"📁 Location: ../data/")
print(f"   - customers.csv: {len(customers)} rows")
print(f"   - products.csv: {len(products)} rows")
print(f"   - orders.csv: {len(orders)} rows")
print(f"   - order_items.csv: {len(order_items)} rows")
print(f"   - payments.csv: {len(payments)} rows")

