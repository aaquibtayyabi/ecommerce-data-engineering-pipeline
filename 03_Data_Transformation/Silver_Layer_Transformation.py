# Databricks notebook source
from pyspark.sql.functions import col, to_timestamp, round as round

bronze_df = spark.read.table("ecom_lakehouse.pipeline.bronze_orders")

silver_df = (bronze_df
    .filter(col("quantity") > 0)
    .dropDuplicates(["order_id", "customer_id", "product", "order_ts"])
    .withColumn("order_ts", to_timestamp("order_ts"))
    .withColumn("total_amount", round(col("quantity") * col("price"), 2))
    .select("order_id", "customer_id", "product", "quantity", "price", "total_amount", "order_ts")
    )


silver_df.write.mode("overwrite").saveAsTable("ecom_lakehouse.pipeline.silver_orders")


# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT (*) FROM ecom_lakehouse.pipeline.silver_orders