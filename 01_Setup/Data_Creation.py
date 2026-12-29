# Databricks notebook source
# MAGIC %md
# MAGIC Creating Catalog + Schema + Volume

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS ecom_lakehouse;
# MAGIC CREATE SCHEMA IF NOT EXISTS ecom_lakehouse.pipeline;
# MAGIC CREATE VOLUME IF NOT EXISTS ecom_lakehouse.pipeline.raw_landing;    

# COMMAND ----------

# MAGIC %md
# MAGIC ##Creating dummy files

# COMMAND ----------

import random, datetime
import pandas as pd

path = "/Volumes/ecom_lakehouse/pipeline/raw_landing/"
products = ["Laptop", "Phone", "Headphones", "Keyboard", "Monitor", "Mouse"]
prices = {
    "Laptop" : 900,
    "Phone" : 600,
    "Headphones" : 80,
    "Keyboard" : 45,
    "Monitor" : 220,
    "Mouse" : 20
    }

rows = []
for i in range(500):
    p = random.choice(products)
    rows.append({
        "order_id": random.randint(1, 100000),
        "customer_id": random.randint(1, 300),
        "product": p,
        "quantity": random.randint(1, 4) if random.random() > 0.03 else -1,
        "price": prices[p],
        "order_ts": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

df = pd.DataFrame(rows)
df = pd.concat([df, df.head(20)]) #Duplicates created on purpose
file_name = f"orders_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
df.to_csv(path + file_name, index=False)
print("Created", file_name)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM ecom_lakehouse.pipeline.bronze_orders