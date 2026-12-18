# Databricks notebook source
# MAGIC %md
# MAGIC # 04 - Data quality checks (job fails if any check fails)

# COMMAND ----------
dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "sales_lakehouse")
catalog, schema = dbutils.widgets.get("catalog"), dbutils.widgets.get("schema")
t = lambda n: f"{catalog}.{schema}.{n}"

checks = {
    "no duplicate order_id": spark.sql(
        f"SELECT COUNT(*) - COUNT(DISTINCT order_id) FROM {t('silver_orders')}").first()[0] == 0,
    "no non-positive quantity": spark.sql(
        f"SELECT COUNT(*) FROM {t('silver_orders')} WHERE quantity <= 0").first()[0] == 0,
    "gold_top_products not empty": spark.table(t("gold_top_products")).count() > 0,
}
for name, ok in checks.items():
    print(("PASS" if ok else "FAIL"), "-", name)
assert all(checks.values()), "Data quality checks failed"
