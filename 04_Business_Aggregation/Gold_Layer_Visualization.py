# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE ecom_lakehouse.pipeline.gold_daily_sales AS
# MAGIC
# MAGIC SELECT 
# MAGIC DATE(order_ts) AS order_date,
# MAGIC COUNT(DISTINCT order_id) AS total_orders,
# MAGIC SUM (total_amount) AS revenue
# MAGIC FROM
# MAGIC ecom_lakehouse.pipeline.silver_orders
# MAGIC GROUP BY DATE(order_ts);

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE ecom_lakehouse.pipeline.gold_top_products AS
# MAGIC
# MAGIC SELECT
# MAGIC product,
# MAGIC SUM (quantity) AS units_sold,
# MAGIC SUM(total_amount) AS revenue
# MAGIC FROM
# MAGIC ecom_lakehouse.pipeline.silver_orders
# MAGIC GROUP BY product
# MAGIC ORDER BY revenue DESC;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM ecom_lakehouse.pipeline.gold_daily_sales

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM ecom_lakehouse.pipeline.gold_top_products