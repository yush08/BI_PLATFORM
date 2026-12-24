from sqlalchemy import create_engine
from sqlalchemy.types import String, Float, Integer, DateTime

from src.utils.config import (
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)


def get_engine():
    """
    Create and return a SQLAlchemy engine.
    """

    connection_string = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    return create_engine(connection_string)


def load_data(cleaned_datasets):
    """
    Load cleaned raw datasets into MySQL.
    """

    engine = get_engine()

    print("\nLoading Raw Tables into MySQL...\n")

    for name, df in cleaned_datasets.items():

        df.to_sql(
            name=name,
            con=engine,
            if_exists="replace",
            index=False
        )

        print(f"{name} loaded successfully!")

    print("\nRaw Data Loading Completed!\n")


def load_warehouse(
    dim_customer,
    dim_product,
    dim_seller,
    dim_payment,
    dim_date,
    fact_sales
):
    """
    Load warehouse tables into MySQL.
    """

    engine = get_engine()

    print("\nLoading Warehouse Tables...\n")

    # -----------------------------
    # Customer Dimension
    # -----------------------------
    dim_customer.to_sql(
        "dim_customer",
        engine,
        if_exists="replace",
        index=False,
        dtype={
            "customer_id": String(32),
            "customer_unique_id": String(32),
            "customer_city": String(100),
            "customer_state": String(2)
        }
    )

    print("dim_customer loaded successfully!")

    # -----------------------------
    # Product Dimension
    # -----------------------------
    dim_product.to_sql(
        "dim_product",
        engine,
        if_exists="replace",
        index=False,
        dtype={
            "product_id": String(32),
            "product_category_name_english": String(100),
            "product_weight_g": Float(),
            "product_length_cm": Float(),
            "product_height_cm": Float(),
            "product_width_cm": Float()
        }
    )

    print("dim_product loaded successfully!")

    # -----------------------------
    # Seller Dimension
    # -----------------------------
    dim_seller.to_sql(
        "dim_seller",
        engine,
        if_exists="replace",
        index=False,
        dtype={
            "seller_id": String(32),
            "seller_city": String(100),
            "seller_state": String(2)
        }
    )

    print("dim_seller loaded successfully!")

    # -----------------------------
    # Payment Dimension
    # -----------------------------
    dim_payment.to_sql(
        "dim_payment",
        engine,
        if_exists="replace",
        index=False,
        dtype={
            "order_id": String(32),
            "payment_type": String(30),
            "payment_installments": Integer(),
            "payment_value": Float(precision=53)
        }
    )

    print("dim_payment loaded successfully!")

    # -----------------------------
    # Date Dimension
    # -----------------------------
    dim_date.to_sql(
        "dim_date",
        engine,
        if_exists="replace",
        index=False,
        dtype={
            "date": DateTime(),
            "day": Integer(),
            "month": Integer(),
            "month_name": String(20),
            "quarter": Integer(),
            "year": Integer(),
            "weekday": String(20),
            "weekend": String(10)
        }
    )

    print("dim_date loaded successfully!")

    # -----------------------------
    # Fact Table
    # -----------------------------
    fact_sales.to_sql(
        "fact_sales",
        engine,
        if_exists="replace",
        index=False,
        dtype={
            "order_id": String(32),
            "customer_id": String(32),
            "product_id": String(32),
            "seller_id": String(32),
            "price": Float(precision=53),
            "freight_value": Float(precision=53),
            "revenue": Float(precision=53),
            "order_purchase_timestamp": DateTime()
        }
    )

    print("fact_sales loaded successfully!")

    print("\nWarehouse Loaded Successfully!\n")