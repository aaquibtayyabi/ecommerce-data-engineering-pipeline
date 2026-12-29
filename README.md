An end-to-end data engineering project built using Python, Databricks, PySpark, SQL, Delta Lake, and Power BI.

This project simulates an e-commerce data pipeline, from generating raw transactional data to processing it through a Medallion Architecture and producing business-ready analytical datasets for visualization.



**ARCHITECTURE:**

Python & Pandas → Databricks Auto Loader → Bronze → Silver → Gold → Power BI

The project follows the Medallion Architecture, organizing data into three layers:

Bronze: Raw ingested data.

Silver: Cleaned and transformed data.

Gold: Aggregated data ready for business intelligence.



**PROJECT WORKFLOW**

**1. Data Generation**

Generated synthetic e-commerce transaction data using Python and Pandas.

The dataset contains:

Order ID
Customer ID
Product
Quantity
Price
Order Timestamp

Introduced duplicate records and invalid quantities to simulate real-world data quality issues.


**2. Bronze Layer – Data Ingestion**

Implemented Databricks Auto Loader to ingest incoming CSV files from a Unity Catalog Volume.

Key implementations:

Schema inference and schema tracking.
Incremental file ingestion.
Checkpointing to track processed files.
Ingestion timestamps.
Source file metadata.

Raw records are stored in a Bronze Delta table without applying business-level cleaning.


**3. Silver Layer – Data Transformation**

Used PySpark to clean and transform the Bronze data.

Transformations include:

Filtering records with invalid quantities.
Removing duplicate records.
Converting timestamp columns into appropriate data types.
Calculating transaction amounts using quantity and price.
The resulting data is stored in a Silver Delta table.


**4. Gold Layer – Business Aggregation**

Used SQL to create analytical tables from the Silver layer.

Daily Sales (gold_daily_sales)

Total orders per day.
Revenue per day.

Top Products (gold_top_products)

Units sold per product.
Revenue per product.

These tables provide business-ready datasets for downstream reporting.


**5. Power BI Dashboard**

Connected Power BI to the Gold-layer analytical tables to build an e-commerce sales dashboard.

The dashboard includes:

Total Revenue
Total Orders
Daily Revenue Trends
Revenue by Product
Units Sold by Product


