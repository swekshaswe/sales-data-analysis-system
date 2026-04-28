# tests/test_analysis.py
# Simple smoke tests for the analysis module
# These run automatically in the GitHub Actions CI pipeline

import sys
import os

# Make sure Python can find the parent directory modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analysis import (
    load_and_clean_data,
    get_total_revenue,
    get_best_selling_product,
    get_monthly_revenue,
    get_revenue_by_product,
    get_summary_stats,
)


def test_data_loads():
    df = load_and_clean_data("data/sales_data.csv")
    assert len(df) > 0, "DataFrame should not be empty"
    print("✅ test_data_loads passed")


def test_revenue_column_exists():
    df = load_and_clean_data("data/sales_data.csv")
    assert "revenue" in df.columns, "'revenue' column should exist after cleaning"
    print("✅ test_revenue_column_exists passed")


def test_total_revenue_positive():
    df = load_and_clean_data("data/sales_data.csv")
    total = get_total_revenue(df)
    assert total > 0, "Total revenue should be greater than 0"
    print(f"✅ test_total_revenue_positive passed — Total: ₹{total:,.0f}")


def test_best_selling_product_is_string():
    df = load_and_clean_data("data/sales_data.csv")
    best = get_best_selling_product(df)
    assert isinstance(best, str), "Best selling product should be a string"
    print(f"✅ test_best_selling_product_is_string passed — Best: {best}")


def test_monthly_trend_has_rows():
    df = load_and_clean_data("data/sales_data.csv")
    monthly = get_monthly_revenue(df)
    assert len(monthly) >= 1, "Monthly revenue should have at least one row"
    print("✅ test_monthly_trend_has_rows passed")


def test_summary_stats_keys():
    df = load_and_clean_data("data/sales_data.csv")
    stats = get_summary_stats(df)
    required_keys = ["total_revenue", "total_orders", "best_product", "top_region"]
    for key in required_keys:
        assert key in stats, f"Missing key: {key}"
    print("✅ test_summary_stats_keys passed")


if __name__ == "__main__":
    print("\n🔍 Running tests...\n")
    test_data_loads()
    test_revenue_column_exists()
    test_total_revenue_positive()
    test_best_selling_product_is_string()
    test_monthly_trend_has_rows()
    test_summary_stats_keys()
    print("\n🎉 All tests passed!\n")
