# Databricks notebook source
# MAGIC %md
# MAGIC # 03 - Gold: business-ready tables

# COMMAND ----------
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "sales_lakehouse")
catalog, schema = dbutils.widgets.get("catalog"), dbutils.widgets.get("schema")
t = lambda n: f"{catalog}.{schema}.{n}"

orders = spark.table(t("silver_orders")).filter(F.col("status") == "completed")
customers = spark.table(t("silver_customers"))

# COMMAND ----------
# Monthly revenue by category
(orders.groupBy(F.date_trunc("month", "order_date").alias("month"), "category")
    .agg(F.sum("revenue").alias("revenue"), F.countDistinct("order_id").alias("orders"))
    .write.mode("overwrite").saveAsTable(t("gold_monthly_revenue")))

# Top products
(orders.groupBy("product_id", "product_name", "category")
    .agg(F.sum("revenue").alias("revenue"), F.sum("quantity").alias("units_sold"))
    .orderBy(F.desc("revenue"))
    .write.mode("overwrite").saveAsTable(t("gold_top_products")))

# Customer lifetime value
(orders.groupBy("customer_id").agg(F.sum("revenue").alias("lifetime_value"),
                                   F.count("order_id").alias("order_count"))
    .join(customers.select("customer_id", "name", "city"), "customer_id")
    .write.mode("overwrite").saveAsTable(t("gold_customer_ltv")))

display(spark.table(t("gold_monthly_revenue")).orderBy("month"))
