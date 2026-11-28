"""Reproducible sales analysis utilities and command-line entry point.

The bundled sample dataset is synthetic and is intended only to demonstrate
that the analysis workflow runs from a fresh clone.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

REQUIRED_COLUMNS = {
    "Order_ID", "Order_Date", "Customer_ID", "Region",
    "Category", "Product_Name", "State", "Sales",
}


def load_sales_data(csv_path: str | Path) -> pd.DataFrame:
    """Load and validate a sales CSV, remove duplicates, and clean key fields."""
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Pass a CSV path with --input."
        )

    df = pd.read_csv(path, encoding="latin1")
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")

    df = df.drop_duplicates().copy()
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], dayfirst=True, errors="coerce")
    df = df.dropna(subset=["Sales", "Order_Date", "Order_ID", "Customer_ID"])
    if df.empty:
        raise ValueError("No valid sales records remain after data cleaning.")
    return df


def summarize_sales(df: pd.DataFrame) -> dict:
    """Calculate headline KPIs and grouped revenue summaries."""
    total_revenue = float(df["Sales"].sum())
    total_orders = int(df["Order_ID"].nunique())
    total_customers = int(df["Customer_ID"].nunique())

    monthly = (
        df.assign(Month=df["Order_Date"].dt.to_period("M").astype(str))
        .groupby("Month")["Sales"].sum().sort_index()
    )
    region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    products = df.groupby("Product_Name")["Sales"].sum().sort_values(ascending=False).head(10)

    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "total_customers": total_customers,
        "average_order_value": round(total_revenue / total_orders, 2) if total_orders else 0,
        "top_region": str(region.index[0]),
        "top_category": str(category.index[0]),
        "best_sales_month": str(monthly.idxmax()) if not monthly.empty else None,
        "monthly_revenue": {str(k): round(float(v), 2) for k, v in monthly.items()},
        "revenue_by_region": {str(k): round(float(v), 2) for k, v in region.items()},
        "revenue_by_category": {str(k): round(float(v), 2) for k, v in category.items()},
        "top_products": {str(k): round(float(v), 2) for k, v in products.items()},
    }


def save_report(df: pd.DataFrame, output_dir: str | Path) -> dict:
    """Write a JSON KPI report and PNG charts to the output directory."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    summary = summarize_sales(df)
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    monthly = pd.Series(summary["monthly_revenue"])
    region = pd.Series(summary["revenue_by_region"])
    category = pd.Series(summary["revenue_by_category"])
    top_products = pd.Series(summary["top_products"])

    charts = [
        (monthly, "Monthly Revenue Trend", "Month", "Revenue", "monthly_revenue.png", "line"),
        (region, "Revenue by Region", "Region", "Revenue", "revenue_by_region.png", "bar"),
        (category, "Revenue by Category", "Category", "Revenue", "revenue_by_category.png", "bar"),
        (top_products.sort_values(), "Top 10 Products by Sales", "Revenue", "Product", "top_products.png", "barh"),
    ]
    for values, title, xlabel, ylabel, filename, kind in charts:
        fig, ax = plt.subplots(figsize=(10, 5))
        if kind == "line":
            values.plot(kind=kind, marker="o", ax=ax)
        else:
            values.plot(kind=kind, ax=ax)
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        fig.tight_layout()
        fig.savefig(out / filename, dpi=150)
        plt.close(fig)

    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze sales data and export KPIs and charts.")
    parser.add_argument("--input", default="data/sample_sales.csv", help="Path to a sales CSV file.")
    parser.add_argument("--output", default="outputs", help="Directory for generated reports and charts.")
    args = parser.parse_args()

    data = load_sales_data(args.input)
    summary = save_report(data, args.output)
    print("Sales analysis completed.")
    print(f"Revenue: {summary['total_revenue']:.2f}")
    print(f"Orders: {summary['total_orders']}")
    print(f"Customers: {summary['total_customers']}")
    print(f"Average order value: {summary['average_order_value']:.2f}")
    print(f"Report files saved to: {Path(args.output).resolve()}")


if __name__ == "__main__":
    main()
