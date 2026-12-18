# Sales Lakehouse - Databricks Project

End-to-end **medallion architecture** (Bronze → Silver → Gold) on Delta Lake using PySpark,
with sample data, data-quality checks and a Databricks Asset Bundle job.

```
CSV (raw) → bronze_* → silver_* (clean, dedupe, join) → gold_* (BI-ready) → quality checks
```

## Project structure
| Path | Purpose |
|---|---|
| `data/raw/` | Sample CSVs (customers, products, orders) with intentional dirty data |
| `generate_data.py` | Regenerates the sample data |
| `notebooks/00_setup.py` | Creates schema + Volume |
| `notebooks/01-03` | Bronze, Silver, Gold transformations |
| `notebooks/04_data_quality_checks.py` | Assertions; fails the job on bad data |
| `databricks.yml`, `resources/` | Asset Bundle job definition |
| `tests/` | Local pytest checks |

## Quick start (Databricks Free Edition)
1. Sign up at https://www.databricks.com/learn/free-edition
2. **Workspace → Create → Git folder**, paste this repo's URL.
3. Run `notebooks/00_setup.py`.
4. **Catalog → workspace → sales_lakehouse → raw (Volume) → Upload** the 3 CSVs from `data/raw/`.
5. Run notebooks `01` → `04` in order (or deploy the job below).

## Deploy as a job (optional)
```bash
pip install databricks-cli   # or install the new Databricks CLI
databricks auth login --host https://<your-workspace>.cloud.databricks.com
databricks bundle deploy -t dev
databricks bundle run sales_pipeline
```

## Gold tables produced
- `gold_monthly_revenue` – revenue and orders per month/category
- `gold_top_products` – best-selling products
- `gold_customer_ltv` – lifetime value per customer

## Ideas to extend
Auto Loader streaming ingest, Lakeflow Declarative Pipelines, a Databricks SQL dashboard, MLflow churn model.

## License
MIT
