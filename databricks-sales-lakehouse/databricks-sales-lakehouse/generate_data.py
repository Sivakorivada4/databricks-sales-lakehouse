"""Generate sample e-commerce CSVs (with a few intentional data-quality issues)."""
import csv, random
from datetime import date, timedelta

random.seed(42)
cities = ["Hyderabad", "Mumbai", "Delhi", "Bengaluru", "Chennai", "Pune", "Kolkata"]
cats = {"Electronics": (2000, 60000), "Fashion": (300, 5000),
        "Home": (200, 15000), "Books": (100, 1200), "Sports": (400, 9000)}

with open("data/raw/customers.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["customer_id", "name", "email", "city", "signup_date"])
    for i in range(1, 501):
        city = random.choice(cities)
        if i % 37 == 0: city = city.upper()            # inconsistent casing
        email = f"user{i}@example.com" if i % 53 else ""  # some missing emails
        w.writerow([i, f"Customer {i}", email, city,
                    date(2023, 1, 1) + timedelta(days=random.randint(0, 600))])

products = []
with open("data/raw/products.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["product_id", "product_name", "category", "unit_price"])
    for i in range(1, 51):
        c = random.choice(list(cats)); lo, hi = cats[c]
        p = round(random.uniform(lo, hi), 2); products.append((i, p))
        w.writerow([i, f"{c} Item {i}", c, p])

with open("data/raw/orders.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order_id", "customer_id", "product_id", "quantity", "order_date", "status"])
    rows = []
    for i in range(1, 5001):
        rows.append([i, random.randint(1, 500), random.choice(products)[0],
                     random.randint(1, 5),
                     date(2024, 1, 1) + timedelta(days=random.randint(0, 364)),
                     random.choices(["completed", "cancelled", "returned"], [85, 10, 5])[0]])
    rows += random.sample(rows, 40)                    # duplicate orders
    rows.append([9999, 1, 1, -3, "2024-05-01", "completed"])  # bad quantity
    random.shuffle(rows); w.writerows(rows)
print("Data generated in data/raw/")
