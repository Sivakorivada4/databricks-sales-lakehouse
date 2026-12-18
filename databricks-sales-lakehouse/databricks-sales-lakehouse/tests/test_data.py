"""Local sanity tests for the raw CSVs (run: pytest)."""
import csv

def rows(name):
    with open(f"data/raw/{name}.csv") as f:
        return list(csv.DictReader(f))

def test_files_not_empty():
    for n in ["customers", "products", "orders"]:
        assert len(rows(n)) > 0

def test_orders_reference_valid_ids():
    cust = {r["customer_id"] for r in rows("customers")}
    prod = {r["product_id"] for r in rows("products")}
    for r in rows("orders"):
        assert r["customer_id"] in cust and r["product_id"] in prod
