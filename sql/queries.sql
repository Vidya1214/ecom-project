-- ============================================================================
-- E-COMMERCE SQL QUERIES
-- Database: ecom.db
-- ============================================================================

-- ============================================================================
-- QUERY 1: Total Revenue Per Customer
-- Join: customers + orders + payments
-- ============================================================================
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
LIMIT 20;

-- ============================================================================
-- QUERY 2: Top-Selling Products
-- Join: products + order_items
-- ============================================================================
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
LIMIT 20;

-- ============================================================================
-- QUERY 3: Detailed Order Summary Report
-- Join: Full chain (customers → orders → order_items → products → payments)
-- ============================================================================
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
LIMIT 50;

-- ============================================================================
-- BONUS QUERIES
-- ============================================================================

-- Query 4: Revenue by Product Category
SELECT 
    p.category,
    COUNT(DISTINCT oi.order_id) AS orders_count,
    SUM(oi.quantity) AS total_units_sold,
    SUM(oi.subtotal) AS total_revenue,
    AVG(oi.subtotal) AS avg_order_value
FROM 
    products p
INNER JOIN 
    order_items oi ON p.product_id = oi.product_id
GROUP BY 
    p.category
ORDER BY 
    total_revenue DESC;

-- Query 5: Monthly Sales Trend
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    SUM(oi.subtotal) AS total_revenue
FROM 
    orders o
INNER JOIN 
    order_items oi ON o.order_id = oi.order_id
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month DESC;

-- Query 6: Customer Lifetime Value (Top Customers)
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    MIN(o.order_date) AS first_order_date,
    MAX(o.order_date) AS last_order_date,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(p.amount) AS lifetime_value,
    AVG(p.amount) AS avg_order_value
FROM 
    customers c
INNER JOIN 
    orders o ON c.customer_id = o.customer_id
INNER JOIN 
    payments p ON o.order_id = p.order_id AND p.status = 'Completed'
GROUP BY 
    c.customer_id, c.first_name, c.last_name
HAVING 
    COUNT(DISTINCT o.order_id) >= 2
ORDER BY 
    lifetime_value DESC
LIMIT 30;

-- Query 7: Order Status Distribution
SELECT 
    o.status AS order_status,
    COUNT(*) AS order_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 2) AS percentage
FROM 
    orders o
GROUP BY 
    o.status
ORDER BY 
    order_count DESC;

-- Query 8: Products with Low Stock
SELECT 
    product_id,
    product_name,
    category,
    stock_quantity,
    price,
    CASE 
        WHEN stock_quantity = 0 THEN 'Out of Stock'
        WHEN stock_quantity < 10 THEN 'Low Stock'
        ELSE 'In Stock'
    END AS stock_status
FROM 
    products
WHERE 
    stock_quantity < 20
ORDER BY 
    stock_quantity ASC;

