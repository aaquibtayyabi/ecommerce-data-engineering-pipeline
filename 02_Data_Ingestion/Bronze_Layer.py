# Databricks notebook source
from pyspark.sql.functions import current_timestamp, col

base = "/Volumes/ecom_lakehouse/pipeline"

bronze_df = (
    spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaLocation", f"{base}/_schemas/bronze_orders")
        .load(f"{base}/raw_landing/")
        .withColumn("ingest_ts", current_timestamp())
        .withColumn("source_file", col("_metadata.file_path"))
)

(
    bronze_df.writeStream
        .option("checkpointLocation", f"{base}/_checkpoints/bronze_orders")
        .trigger(availableNow=True)
        .toTable("ecom_lakehouse.pipeline.bronze_orders")
)

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT COUNT (*) FROM ecom_lakehouse.pipeline.bronze_orders