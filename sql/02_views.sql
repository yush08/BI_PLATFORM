USE bi_platform;

-- fact_sales has one row per order item; revenue = price + freight.
-- dim_payment has one row per payment. Do not join the two directly:
-- an order's payment would repeat for every item in the order.

-- ----------------------------------------------------
-- 1. Sales Summary
-- ----------------------------------------------------
CREATE OR REPLACE VIEW sales_summary AS
SELECT
    DATE(order_purchase_timestamp) AS order_date,
    SUM(revenue) AS revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM fact_sales
GROUP BY DATE(order_purchase_timestamp);

-- ----------------------------------------------------
-- 2. Top Products
-- ----------------------------------------------------
CREATE OR REPLACE VIEW top_products AS
SELECT
    fs.product_id,
    dp.product_category_name_english,
    SUM(fs.revenue) AS revenue,
    COUNT(*) AS quantity
FROM fact_sales fs
JOIN dim_product dp
ON fs.product_id = dp.product_id
GROUP BY
    fs.product_id,
    dp.product_category_name_english;

-- ----------------------------------------------------
-- 3. Payment Analysis
-- ----------------------------------------------------
CREATE OR REPLACE VIEW payment_analysis AS
SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    SUM(payment_value) AS total_revenue,
    AVG(payment_value) AS average_payment
FROM dim_payment
GROUP BY payment_type;

-- ----------------------------------------------------
-- 4. Seller Performance
-- ----------------------------------------------------
CREATE OR REPLACE VIEW seller_performance AS
SELECT
    fs.seller_id,
    ds.seller_state,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    SUM(fs.revenue) AS revenue
FROM fact_sales fs
JOIN dim_seller ds
ON fs.seller_id = ds.seller_id
GROUP BY
    fs.seller_id,
    ds.seller_state;

-- ----------------------------------------------------
-- 5. Customer Revenue
-- customer_id is new for every order; customer_unique_id is the person.
-- ----------------------------------------------------
CREATE OR REPLACE VIEW customer_revenue AS
SELECT
    dc.customer_unique_id,
    dc.customer_state,
    SUM(fs.revenue) AS revenue
FROM fact_sales fs
JOIN dim_customer dc
ON fs.customer_id = dc.customer_id
GROUP BY
    dc.customer_unique_id,
    dc.customer_state;

-- ----------------------------------------------------
-- 6. Monthly Sales
-- ----------------------------------------------------
CREATE OR REPLACE VIEW monthly_sales AS
SELECT
    YEAR(order_purchase_timestamp) AS year,
    MONTH(order_purchase_timestamp) AS month,
    SUM(revenue) AS revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM fact_sales
GROUP BY
    YEAR(order_purchase_timestamp),
    MONTH(order_purchase_timestamp);

-- ----------------------------------------------------
-- 7. Freight Analysis
-- ----------------------------------------------------
CREATE OR REPLACE VIEW freight_analysis AS
SELECT
    AVG(freight_value) AS average_freight,
    MAX(freight_value) AS maximum_freight,
    MIN(freight_value) AS minimum_freight
FROM fact_sales;