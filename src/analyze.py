from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(97)
    months = pd.date_range("2025-01-01", periods=12, freq="MS")
    depts = ["Operations", "Sales", "Technology", "People"]
    categories = ["Payroll", "Software", "Travel", "Facilities", "Training"]
    rows = []
    for month in months:
        for dept in depts:
            for category in categories:
                budget = {"Payroll": 18000, "Software": 2400, "Travel": 1300, "Facilities": 4200, "Training": 900}[category]
                budget *= {"Operations": 1.2, "Sales": 1.0, "Technology": 1.15, "People": .7}[dept]
                season = 1.12 if month.month in (6, 12) and category in ("Travel", "Training") else 1.0
                actual = max(0, rng.normal(budget * season, budget * .12))
                rows.append((month, dept, category, round(budget, 2), round(actual, 2)))
    df = pd.DataFrame(rows, columns=["month", "department", "category", "budget", "actual"])
    df["variance"] = df.actual - df.budget
    df["variance_pct"] = df.variance / df.budget
    summary = df.groupby(["department", "category"], as_index=False).agg(budget=("budget", "sum"), actual=("actual", "sum"), variance=("variance", "sum"))
    summary["variance_pct"] = summary.variance / summary.budget
    monthly = df.groupby("month", as_index=False).agg(budget=("budget", "sum"), actual=("actual", "sum"), variance=("variance", "sum"))
    OUT.mkdir(exist_ok=True)
    df.to_csv(OUT / "synthetic_expense_ledger.csv", index=False)
    summary.to_csv(OUT / "variance_by_department_category.csv", index=False)
    monthly.to_csv(OUT / "monthly_budget_vs_actual.csv", index=False)
    ax = monthly.plot(x="month", y=["budget", "actual"], marker="o", title="Monthly budget versus actual (synthetic)")
    ax.set_ylabel("Amount ($)")
    ax.tick_params(axis="x", rotation=35)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "budget_vs_actual.png", dpi=150)
    plt.close(ax.figure)
    print(summary.sort_values("variance", ascending=False).head(10).to_string(index=False))


if __name__ == "__main__":
    main()
