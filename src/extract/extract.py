import pandas as pd

from src.utils.config import RAW_DATA_PATH


def extract_data():
    """
    Reads all raw CSV files
    and returns them as a dictionary.
    """

    datasets = {
        "customers": pd.read_csv(RAW_DATA_PATH / "olist_customers_dataset.csv"),
        "geolocation": pd.read_csv(RAW_DATA_PATH / "olist_geolocation_dataset.csv"),
        "order_items": pd.read_csv(RAW_DATA_PATH / "olist_order_items_dataset.csv"),
        "payments": pd.read_csv(RAW_DATA_PATH / "olist_order_payments_dataset.csv"),
        "reviews": pd.read_csv(RAW_DATA_PATH / "olist_order_reviews_dataset.csv"),
        "orders": pd.read_csv(RAW_DATA_PATH / "olist_orders_dataset.csv"),
        "products": pd.read_csv(RAW_DATA_PATH / "olist_products_dataset.csv"),
        "sellers": pd.read_csv(RAW_DATA_PATH / "olist_sellers_dataset.csv"),
        "category_translation": pd.read_csv(RAW_DATA_PATH / "product_category_name_translation.csv")
    }

    return datasets