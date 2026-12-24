# BI_PLATFORM

An end-to-end Business Intelligence platform built using Python, MySQL, SQL, and Power BI. This project demonstrates the complete BI workflow, from extracting raw data and transforming it into a star schema data warehouse to creating analytical dashboards for business insights.

---

## Features

- ETL Pipeline (Extract, Transform, Load)
- MySQL Data Warehouse
- Star Schema Design
- SQL Views for Business Analytics
- Business Intelligence Queries
- Data Exploration using Jupyter Notebook
- Interactive Power BI Dashboards *(In Progress)*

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
├── README.md
└── requirements.txt
```

---

## ETL Workflow

1. Extract raw Olist e-commerce dataset.
2. Transform and clean the data.
3. Load the processed data into a MySQL data warehouse.
4. Create SQL views and business queries.
5. Connect Power BI to MySQL for interactive dashboards.

---

## Data Warehouse

### Fact Table

- Fact Sales

### Dimension Tables

- Customer
- Product
- Seller
- Payment
- Date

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

## Dashboard (Work in Progress)

The Power BI dashboard will include:

- Executive Dashboard
- Product Dashboard
- Customer Dashboard
- Seller Dashboard

---

## Dataset

This project uses the **Brazilian E-Commerce Public Dataset by Olist**.

---

## Future Improvements

- Complete Power BI dashboards
- Add KPI cards and DAX measures
- Include dashboard screenshots
- Deploy dashboards to Power BI Service

---

## Author

**Kumar Ayush**

GitHub: https://github.com/yush08
