USE bi_platform;

CREATE INDEX idx_customer
ON dim_customer(customer_id);

CREATE INDEX idx_product
ON dim_product(product_id);

CREATE INDEX idx_seller
ON dim_seller(seller_id);

CREATE INDEX idx_order
ON fact_sales(order_id);

CREATE INDEX idx_payment_order
ON dim_payment(order_id);

CREATE INDEX idx_date
ON fact_sales(order_purchase_timestamp);