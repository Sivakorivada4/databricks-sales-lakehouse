# Databricks notebook source
# MAGIC %md
# MAGIC # 02 - Silver: cleaned data
# MAGIC Dedupe, fix casing, remove invalid rows, join orders with products.

# COMMAND ----------
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "sales_lakehouse")
catalog, schema = dbutils.widgets.get("catalog"), dbutils.widgets.get("schema")
t = lambda n: f"{catalog}.{schema}.{n}"

# COMMAND ----------
customers = (spark.table(t("bronze_customers"))
    .dropDuplicates(["customer_id"])
    .withColumn("city", F.initcap("city"))
    .withColumn("email", F.when(F.trim("email") == "", None).otherwise(F.lower("email")))
    .withColumn("signup_date", F.to_date("signup_date"))
    .drop("_ingested_at", "_source_file"))
customers.write.mode("overwrite").saveAsTable(t("silver_customers"))

products = spark.table(t("bronze_products")).dropDuplicates(["product_id"]) \
    .drop("_ingested_at", "_source_file")
products.write.mode("overwrite").saveAsTable(t("silver_products"))

# COMMAND ----------
orders = (spark.table(t("bronze_orders"))
    .dropDuplicates(["order_id"])
    .filter(F.col("quantity") > 0)                      # drop invalid quantities
    .withColumn("order_date", F.to_date("order_date"))
    .join(products.select("product_id", "product_name", "category", "unit_price"),
          "product_id", "left")
    .withColumn("revenue", F.round(F.col("quantity") * F.col("unit_price"), 2))
    .drop("_ingested_at", "_source_file"))
orders.write.mode("overwrite").saveAsTable(t("silver_orders"))
print("silver_orders:", orders.count())
