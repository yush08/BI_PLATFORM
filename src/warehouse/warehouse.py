import pandas as pd
def build_dim_customer(datasets):

    customers = datasets["customers"].copy()

    dim_customer = customers[
        [
            "customer_id",
            "customer_unique_id",
            "customer_city",
            "customer_state"
        ]
    ]

    return dim_customer

def build_dim_product(datasets):

    products = datasets["products"].copy()

    translation = datasets["category_translation"].copy()

    dim_product = products.merge(
        translation,
        on="product_category_name",
        how="left"
    )

    dim_product = dim_product[
        [
            "product_id",
            "product_category_name_english",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ]

    return dim_product

def build_dim_seller(datasets):

    sellers = datasets["sellers"].copy()

    dim_seller = sellers[
        [
            "seller_id",
            "seller_city",
            "seller_state"
        ]
    ]

    return dim_seller

def build_dim_payment(datasets):

    payments = datasets["payments"].copy()

    dim_payment = payments[
        [
            "order_id",
            "payment_type",
            "payment_installments",
            "payment_value"
        ]
    ]

    return dim_payment

def build_fact_sales(datasets):
    """
    One row per order item.

    Payments are not joined here: they belong to the whole order, so an
    order with several items would repeat its payment and overstate revenue.
    Payment figures live in dim_payment (one row per payment).
    """

    orders = datasets["orders"].copy()
    order_items = datasets["order_items"].copy()

    # Merge orders with order items
    fact_sales = orders.merge(
        order_items,
        on="order_id",
        how="inner",
        validate="one_to_many"
    )

    # Revenue = item price + freight
    fact_sales["revenue"] = fact_sales["price"] + fact_sales["freight_value"]

    return fact_sales

def build_dim_date(datasets):

    orders = datasets["orders"].copy()

    dim_date = orders[
        [
            "order_purchase_timestamp"
        ]
    ].copy()

    dim_date["order_purchase_timestamp"] = pd.to_datetime(
        dim_date["order_purchase_timestamp"]
    )

    dim_date["date"] = dim_date["order_purchase_timestamp"].dt.date
    dim_date["year"] = dim_date["order_purchase_timestamp"].dt.year
    dim_date["month"] = dim_date["order_purchase_timestamp"].dt.month
    dim_date["month_name"] = dim_date["order_purchase_timestamp"].dt.month_name()
    dim_date["day"] = dim_date["order_purchase_timestamp"].dt.day
    dim_date["weekday"] = dim_date["order_purchase_timestamp"].dt.day_name()
    dim_date["quarter"] = dim_date["order_purchase_timestamp"].dt.quarter

    dim_date = dim_date.drop_duplicates()

    return dim_date