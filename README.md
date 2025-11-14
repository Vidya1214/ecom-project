# 🛒 E-Commerce Synthetic Data ↔ SQLite Ingestion ↔ SQL Joins

A complete mini-project demonstrating synthetic data generation, database ingestion, and SQL querying for e-commerce analytics.

## 📁 Project Structure

```
ecom_project/
├── data/              # CSV files with synthetic e-commerce data
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
├── db/                # SQLite database
│   └── ecom.db        # Generated after running ingestion script
├── scripts/           # Python scripts
│   ├── generate_data.py      # Generate synthetic CSV files
│   └── ingest_to_sqlite.py   # Load CSV files into SQLite
├── sql/               # SQL query files
│   └── queries.sql    # Analysis queries with joins
└── README.md          # This file
```

## 🚀 Quick Start

### Step 1: Generate Synthetic Data

Run the data generation script to create 5 CSV files:

```bash
cd scripts
python generate_data.py
```

This will create:
- **customers.csv** (500 rows) - Customer information
- **products.csv** (400 rows) - Product catalog
- **orders.csv** (800 rows) - Order records
- **order_items.csv** (~2,400 rows) - Order line items
- **payments.csv** (~720 rows) - Payment transactions

### Step 2: Ingest Data into SQLite

Load the CSV files into a SQLite database:

```bash
python ingest_to_sqlite.py
```

This will:
- Create `db/ecom.db` database
- Create 5 tables with proper relationships
- Load all CSV data into tables
- Create indexes for performance

### Step 3: Run SQL Queries

Query the database using SQLite:

```bash
sqlite3 ../db/ecom.db < ../sql/queries.sql
```

Or open the database interactively:

```bash
sqlite3 ../db/ecom.db
```

Then run queries from `sql/queries.sql` or write your own.

## 📊 Database Schema

### Tables

1. **customers**
   - `customer_id` (PK)
   - `first_name`, `last_name`, `email`, `phone`
   - `city`, `state`, `zip_code`
   - `registration_date`

2. **products**
   - `product_id` (PK)
   - `product_name`, `category`
   - `price`, `cost`
   - `stock_quantity`, `supplier`
   - `created_date`

3. **orders**
   - `order_id` (PK)
   - `customer_id` (FK → customers)
   - `order_date`, `status`
   - `shipping_address`, `shipping_city`, `shipping_state`, `shipping_zip`

4. **order_items**
   - `item_id` (PK)
   - `order_id` (FK → orders)
   - `product_id` (FK → products)
   - `quantity`, `unit_price`, `subtotal`

5. **payments**
   - `payment_id` (PK)
   - `order_id` (FK → orders)
   - `payment_method`, `amount`
   - `payment_date`, `status`, `transaction_id`

## 🔍 SQL Queries Included

The `sql/queries.sql` file contains:

1. **Total Revenue Per Customer** - Joins customers, orders, and payments
2. **Top-Selling Products** - Joins products and order_items
3. **Detailed Order Summary** - Full chain join across all tables
4. **Revenue by Category** - Category-wise sales analysis
5. **Monthly Sales Trend** - Time-series analysis
6. **Customer Lifetime Value** - Top customers by revenue
7. **Order Status Distribution** - Status breakdown
8. **Low Stock Products** - Inventory alerts

## 📤 Push to GitHub

### Initial Setup

1. **Initialize Git repository:**
   ```bash
   cd ecom_project
   git init
   ```

2. **Create .gitignore file:**
   ```bash
   echo "db/*.db" > .gitignore
   echo "db/*.db-journal" >> .gitignore
   echo "__pycache__/" >> .gitignore
   echo "*.pyc" >> .gitignore
   ```

3. **Add all files:**
   ```bash
   git add .
   ```

4. **Create initial commit:**
   ```bash
   git commit -m "Initial commit: E-commerce synthetic data project"
   ```

### Connect to GitHub

1. **Create a new repository on GitHub:**
   - Go to [GitHub](https://github.com)
   - Click "New repository"
   - Name it (e.g., `ecom-synthetic-data-project`)
   - **Do NOT** initialize with README, .gitignore, or license
   - Click "Create repository"

2. **Add remote and push:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

   Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name.

### Alternative: Using SSH

If you have SSH keys set up:

```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

## 🛠️ Requirements

- Python 3.6+
- SQLite3 (usually pre-installed)

No external Python packages required! Uses only standard library.

## 📝 Notes

- The database file (`db/ecom.db`) is excluded from Git (via .gitignore)
- Regenerate data anytime by running `generate_data.py`
- The ingestion script will recreate the database each time it runs
- All data is synthetic and randomly generated

## 🎯 Project Goals Achieved

✅ Generated 5 realistic CSV files with 300-800 rows each  
✅ Created SQLite database with proper schema  
✅ Implemented data ingestion script  
✅ Wrote SQL queries with multiple table joins  
✅ Provided GitHub push instructions  

## 📧 Support

For questions or issues, please open an issue on GitHub or contact the project maintainer.

---

**Developed using Cursor IDE** 🚀

