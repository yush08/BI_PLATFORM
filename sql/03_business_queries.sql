USE bi_platform;

-- =====================================================
-- 1. Total Revenue
-- =====================================================
SELECT
    SUM(payment_value) AS Total_Revenue
FROM fact_sales;

-- =====================================================
-- 2. Total Orders
-- =====================================================
SELECT
    COUNT(DISTINCT order_id) AS Total_Orders
FROM fact_sales;

-- =====================================================
-- 3. Average Order Value
-- =====================================================
SELECT
    AVG(payment_value) AS Average_Order_Value
FROM fact_sales;

-- =====================================================
-- 4. Monthly Revenue
-- =====================================================
SELECT
    YEAR(order_purchase_timestamp) AS Year,
    MONTH(order_purchase_timestamp) AS Month,
    SUM(payment_value) AS Revenue
FROM fact_sales
GROUP BY Year, Month
ORDER BY Year, Month;

-- =====================================================
-- 5. Top 10 Sellers by Revenue
-- =====================================================
SELECT
    seller_id,
    SUM(payment_value) AS Revenue
FROM fact_sales
GROUP BY seller_id
ORDER BY Revenue DESC
LIMIT 10;

-- =====================================================
-- 6. Top 10 Product Categories by Revenue
-- =====================================================
SELECT
    dp.product_category_name_english,
    SUM(fs.payment_value) AS Revenue
FROM fact_sales fs
JOIN dim_product dp
ON fs.product_id = dp.product_id
GROUP BY dp.product_category_name_english
ORDER BY Revenue DESC
LIMIT 10;

-- =====================================================
-- 7. Revenue by Customer State
-- =====================================================
SELECT
    dc.customer_state,
    SUM(fs.payment_value) AS Revenue
FROM fact_sales fs
JOIN dim_customer dc
ON fs.customer_id = dc.customer_id
GROUP BY dc.customer_state
ORDER BY Revenue DESC;

-- =====================================================
-- 8. Payment Type Distribution
-- =====================================================
SELECT
    payment_type,
    COUNT(*) AS Total_Payments
FROM fact_sales
GROUP BY payment_type
ORDER BY Total_Payments DESC;

-- =====================================================
-- 9. Average Freight Cost
-- =====================================================
SELECT
    AVG(freight_value) AS Average_Freight
FROM fact_sales;

-- =====================================================
-- 10. Top 10 Customers by Revenue
-- =====================================================
SELECT
    customer_id,
    SUM(payment_value) AS Total_Spent
FROM fact_sales
GROUP BY customer_id
ORDER BY Total_Spent DESC
LIMIT 10;

-- =====================================================
-- 11. Revenue by Seller State
-- =====================================================
SELECT
    ds.seller_state,
    SUM(fs.payment_value) AS Revenue
FROM fact_sales fs
JOIN dim_seller ds
ON fs.seller_id = ds.seller_id
GROUP BY ds.seller_state
ORDER BY Revenue DESC;

-- =====================================================
-- 12. Orders by Seller State
-- =====================================================
SELECT
    ds.seller_state,
    COUNT(DISTINCT fs.order_id) AS Total_Orders
FROM fact_sales fs
JOIN dim_seller ds
ON fs.seller_id = ds.seller_id
GROUP BY ds.seller_state
ORDER BY Total_Orders DESC;

-- =====================================================
-- 13. Products Sold by Category
-- =====================================================
SELECT
    dp.product_category_name_english,
    COUNT(fs.product_id) AS Products_Sold
FROM fact_sales fs
JOIN dim_product dp
ON fs.product_id = dp.product_id
GROUP BY dp.product_category_name_english
ORDER BY Products_Sold DESC;

-- =====================================================
-- 14. Average Product Price by Category
-- =====================================================
SELECT
    dp.product_category_name_english,
    AVG(fs.price) AS Average_Price
FROM fact_sales fs
JOIN dim_product dp
ON fs.product_id = dp.product_id
GROUP BY dp.product_category_name_english
ORDER BY Average_Price DESC;

-- =====================================================
-- 15. Highest Freight by Seller
-- =====================================================
SELECT
    seller_id,
    MAX(freight_value) AS Highest_Freight
FROM fact_sales
GROUP BY seller_id
ORDER BY Highest_Freight DESC;

-- =====================================================
-- 16. Average Payment by Payment Type
-- =====================================================
SELECT
    payment_type,
    AVG(payment_value) AS Average_Payment
FROM fact_sales
GROUP BY payment_type
ORDER BY Average_Payment DESC;

-- =====================================================
-- 17. Orders by Payment Type
-- =====================================================
SELECT
    payment_type,
    COUNT(DISTINCT order_id) AS Total_Orders
FROM fact_sales
GROUP BY payment_type
ORDER BY Total_Orders DESC;

-- =====================================================
-- 18. Average Installments by Payment Type
-- =====================================================
SELECT
    payment_type,
    AVG(payment_installments) AS Average_Installments
FROM fact_sales
GROUP BY payment_type
ORDER BY Average_Installments DESC;

-- =====================================================
-- 19. Monthly Orders
-- =====================================================
SELECT
    YEAR(order_purchase_timestamp) AS Year,
    MONTH(order_purchase_timestamp) AS Month,
    COUNT(DISTINCT order_id) AS Total_Orders
FROM fact_sales
GROUP BY Year, Month
ORDER BY Year, Month;

-- =====================================================
-- 20. Customer State-wise Orders
-- =====================================================
SELECT
    dc.customer_state,
    COUNT(DISTINCT fs.order_id) AS Total_Orders
FROM fact_sales fs
JOIN dim_customer dc
ON fs.customer_id = dc.customer_id
GROUP BY dc.customer_state
ORDER BY Total_Orders DESC;