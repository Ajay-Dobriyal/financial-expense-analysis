# Expense and Budget Variance Analysis

Explore synthetic monthly spend by department and category. The script compares actual expenses with budget, identifies the largest variances, and produces a trend chart. No real financial data is included.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

Outputs include a monthly ledger, department/category variance summaries, and a chart under `outputs/`.

## Definitions
Variance is actual spend minus budget; positive values indicate overspend. Variance percentage divides by budget. The fictional budgets and seasonal patterns are generated for demonstration only. In practice, align accounting periods, currency, accrual treatment, and budget version before comparing.
