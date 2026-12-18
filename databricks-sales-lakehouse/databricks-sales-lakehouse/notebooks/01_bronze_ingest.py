# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Bronze: raw ingestion
# MAGIC Load CSVs as-is into Delta tables plus audit columns.

# COMMAND ----------
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "sales_lakehouse")
catalog, schema = dbutils.widgets.get("catalog"), dbutils.widgets.get("schema")
raw_path = f"/Volumes/{catalog}/{schema}/raw"

# COMMAND ----------
for name in ["customers", "products", "orders"]:
    df = (spark.read.option("header", True).option("inferSchema", True)
          .csv(f"{raw_path}/{name}.csv")
          .withColumn("_ingested_at", F.current_timestamp())
          .withColumn("_source_file", F.lit(f"{name}.csv")))
    df.write.mode("overwrite").option("overwriteSchema", True) \
      .saveAsTable(f"{catalog}.{schema}.bronze_{name}")
    print(f"bronze_{name}: {df.count()} rows")
