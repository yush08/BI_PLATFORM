from src.extract.extract import extract_data
from src.transform.transform import transform_data
#from src.load.load import get_engine
#from src.load.load import load_data
from src.warehouse.warehouse import (
    build_dim_customer,
    build_dim_product,
    build_dim_seller,
    build_dim_payment,
    build_dim_date,
    build_fact_sales
)
from src.load.load import load_warehouse

datasets = extract_data()
cleaned = transform_data(datasets)

"""
engine = get_engine()

# Test the connection
with engine.connect() as conn:
    print("\nConnected to MySQL Successfully!")

print("\nTransformation Complete!")

for name, df in cleaned.items():
    print(f"{name}: {df.shape}")

"""


"""
print("========== ETL PIPELINE STARTED ==========\n")
load_data(cleaned)

print("\n========== ETL COMPLETED ==========")
dim_customer = build_dim_customer(cleaned)

print(dim_customer.head())
"""


dim_customer = build_dim_customer(cleaned)
dim_product = build_dim_product(cleaned)
dim_seller = build_dim_seller(cleaned)
dim_payment = build_dim_payment(cleaned)
dim_date = build_dim_date(cleaned)

print("\nCustomer Dimension")
print(dim_customer.head())

print("\nProduct Dimension")
print(dim_product.head())

print("\nSeller Dimension")
print(dim_seller.head())

print("\nPayment Dimension")
print(dim_payment.head())

print("\nDate Dimension")
print(dim_date.head())

fact_sales = build_fact_sales(cleaned)

print("\nFact Sales")
print(fact_sales.head())

load_warehouse(
    dim_customer,
    dim_product,
    dim_seller,
    dim_payment,
    dim_date,
    fact_sales
)