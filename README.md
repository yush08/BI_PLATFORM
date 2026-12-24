# BI_PLATFORM

An end-to-end Business Intelligence platform built using Python, MySQL, SQL, and Power BI. This project demonstrates the complete BI workflow, from extracting raw data and transforming it into a star schema data warehouse to creating analytical dashboards for business insights.

![Executive page of the Power BI dashboard](powerbi/screenshots/executive.png)

---

## Key Findings

January to August 2018, compared with the same months of 2017:

- **Revenue more than doubled** to R$8.64M (+139%), from 53,774 orders.
- **Late deliveries more than doubled too**, from 3.5% to 7.7% of delivered orders, peaking at 19% in March 2018.
- **Few customers come back:** only 2.1% ordered more than once in the period.
- **Health and beauty** is the largest category, with R$0.89M in revenue.

---

## Features

- ETL Pipeline (Extract, Transform, Load)
- MySQL Data Warehouse
- Star Schema Design
- SQL Views for Business Analytics
- Business Intelligence Queries
- Data Exploration using Jupyter Notebook
- Interactive four-page Power BI Dashboard

---

## Tech Stack

- Python
- Pandas
- SQLAlchemy
- MySQL
- Jupyter Notebook
- Power BI
- Git & GitHub

---

## Project Structure

```
BI_PLATFORM/
├── data/
│   └── raw/
├── notebooks/
├── sql/
│   ├── 01_indexes.sql
│   ├── 02_views.sql
│   └── 03_business_queries.sql
├── src/
│   ├── extract/
│   ├── transform/
│   ├── warehouse/
│   ├── load/
│   ├── utils/
│   └── main.py
├── powerbi/
│   ├── olist_dashboard/
│   │   └── bi_platform.pbip
│   └── screenshots/
├── README.md
└── requirements.txt
```

---

## ETL Workflow

1. Extract raw Olist e-commerce dataset.
2. Transform and clean the data.
3. Load the processed data into a MySQL data warehouse.
4. Create SQL views and business queries.

The Power BI dashboard has its own star schema, built from the same raw CSV files, so it opens without a MySQL connection.

---

## Data Warehouse

### Fact Table

- Fact Sales: one row per order item, with `revenue` = item price + freight

### Dimension Tables

- Customer
- Product
- Seller
- Payment: one row per payment
- Date

Payments are kept out of the fact table on purpose. An order can have several items, so joining payments to items repeats the payment and overstates revenue (by 27% on this dataset).

---

## SQL Analytics

The project includes SQL views for:

- Sales Summary
- Top Products
- Seller Performance
- Payment Analysis

Business queries include:

- Monthly Revenue
- Top Sellers
- Revenue by State
- Product Performance
- Payment Distribution

---

## Dashboard

| Page | What it shows |
|---|---|
| **Executive** | Revenue, orders and customers against last year, top categories, customer states, late deliveries |
| **Products** | Category revenue, freight share, prices and review scores |
| **Customers** | Customer locations, review scores, repeat customers, payment types |
| **Sellers** | Top sellers, delivery times, and where deliveries run late |

Every page can be filtered by period and customer state.

### Products

![Products page](powerbi/screenshots/products.png)

### Customers

![Customers page](powerbi/screenshots/customers.png)

### Sellers

![Sellers page](powerbi/screenshots/sellers.png)

---

## Getting Started

### Open the dashboard

1. Open `powerbi/olist_dashboard/bi_platform.pbip` in Power BI Desktop.
2. Go to **Transform data > Edit parameters** and set `DataFolder` to the full path of your `data\raw\` folder, including the last backslash.
3. Apply the changes and click **Refresh**.

### Build the MySQL warehouse

1. Install the Python packages:

   ```
   pip install -r requirements.txt
   ```

2. Create an empty MySQL database called `bi_platform`.
3. Create `src/utils/config.py` with your own settings. Git ignores this file, so your password stays private.

   ```python
   from pathlib import Path

   PROJECT_ROOT = Path(__file__).resolve().parents[2]
   RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"

   DB_HOST = "localhost"
   DB_PORT = 3306
   DB_USER = "your_user"
   DB_PASSWORD = "your_password"
   DB_NAME = "bi_platform"
   ```

4. Load the warehouse from the project folder:

   ```
   python -m src.main
   ```

5. Run `sql/01_indexes.sql`, then `sql/02_views.sql` in MySQL. Run the index script again after every load, because loading recreates the tables.

---

## Dataset

This project uses the **Brazilian E-Commerce Public Dataset by Olist**.

---

## Future Improvements

- Deploy the dashboard to Power BI Service

---

## Author

**Kumar Ayush**

GitHub: https://github.com/yush08
