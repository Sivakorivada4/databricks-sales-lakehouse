# Sales Lakehouse: Databricks Project

An end-to-end data engineering project on Databricks using the **medallion architecture** (Bronze → Silver → Gold), PySpark and Delta Lake. It includes sample data, data-quality checks and a job definition you can deploy with Databricks Asset Bundles.

## Architecture

```
CSV files (Volume)
      │
      ▼
 Bronze  → raw copy of the data + audit columns
      │
      ▼
 Silver  → deduplicated, cleaned, joined
      │
      ▼
 Gold    → business-ready tables for dashboards
      │
      ▼
 Data quality checks
```

## Tech stack

- Databricks (Free Edition works)
- PySpark and Delta Lake
- Unity Catalog Volumes for file storage
- Databricks Asset Bundles for deployment
- pytest for local checks

## Project structure

```
databricks-sales-lakehouse/
├── data/raw/                     # Sample CSVs
│   ├── customers.csv
│   ├── products.csv
│   └── orders.csv
├── notebooks/
│   ├── 00_setup.py               # Creates schema and Volume
│   ├── 01_bronze_ingest.py       # Raw ingestion
│   ├── 02_silver_transform.py    # Cleaning and joins
│   ├── 03_gold_aggregates.py     # Business tables
│   └── 04_data_quality_checks.py # Assertions
├── resources/pipeline_job.yml    # Job definition
├── tests/test_data.py            # Local tests
├── databricks.yml                # Bundle config
├── generate_data.py              # Regenerates sample data
└── requirements.txt
```

## Dataset

| File | Rows | Description |
|---|---|---|
| customers.csv | 500 | Customer name, email, city, signup date |
| products.csv | 50 | Product name, category, unit price |
| orders.csv | ~5,000 | Orders with quantity, date and status |

The data contains intentional quality issues: duplicate orders, a negative quantity, inconsistent city casing and missing emails. The Silver layer fixes them.

## Getting started

### 1. Get a workspace
Sign up for Databricks Free Edition: https://www.databricks.com/learn/free-edition

### 2. Clone into Databricks
**Workspace → Create → Git folder**, then paste this repository's URL.

### 3. Create the schema and Volume
Run `notebooks/00_setup.py`. It creates `workspace.sales_lakehouse` and a Volume named `raw`.

### 4. Upload the data
**Catalog → workspace → sales_lakehouse → raw → Upload to this volume**, then upload the three CSVs from `data/raw/`.

### 5. Run the pipeline
Run notebooks `01` → `02` → `03` → `04` in order.

## Deploy as a scheduled job (optional)

```bash
# Install the Databricks CLI: https://docs.databricks.com/dev-tools/cli/install.html
databricks auth login --host https://<your-workspace>.cloud.databricks.com
databricks bundle deploy -t dev
databricks bundle run sales_pipeline
```

Replace the `host` value in `databricks.yml` with your workspace URL first.

## Output tables

| Layer | Table | Purpose |
|---|---|---|
| Bronze | bronze_customers, bronze_products, bronze_orders | Raw data |
| Silver | silver_customers, silver_products, silver_orders | Clean data |
| Gold | gold_monthly_revenue | Revenue and orders by month and category |
| Gold | gold_top_products | Best-selling products |
| Gold | gold_customer_ltv | Lifetime value per customer |

## Example query

```sql
SELECT category, ROUND(SUM(revenue), 2) AS total_revenue
FROM workspace.sales_lakehouse.gold_monthly_revenue
GROUP BY category
ORDER BY total_revenue DESC;
```

## Run local tests

```bash
pip install -r requirements.txt
pytest
```

## Roadmap

- [ ] Auto Loader for incremental ingestion
- [ ] Lakeflow Declarative Pipelines version
- [ ] Databricks SQL dashboard on the Gold tables
- [ ] MLflow customer churn model
- [ ] CI with GitHub Actions

## Contributing

1. Fork the repo
2. Create a branch: `git checkout -b feature/my-change`
3. Commit and push
4. Open a pull request

## License

MIT. See [LICENSE](LICENSE).
