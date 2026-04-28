# analysis.py
# Data cleaning and analysis logic for Sales Decision Support System

import pandas as pd


def load_and_clean_data(filepath="data/sales_data.csv"):
    """
    Load CSV and clean the data using Pandas.
    - Parses dates
    - Removes duplicates
    - Drops rows with missing values
    - Adds calculated columns
    """
    df = pd.read_csv(filepath)

    # Parse date column
    df["date"] = pd.to_datetime(df["date"])

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # Drop rows with any missing values
    df.dropna(inplace=True)

    # Add calculated columns
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["month_name"] = df["date"].dt.strftime("%b %Y")

    return df


def get_total_revenue(df):
    """Return total revenue across all sales."""
    return df["revenue"].sum()


def get_best_selling_product(df):
    """Return the product with highest total quantity sold."""
    return df.groupby("product")["quantity"].sum().idxmax()


def get_revenue_by_product(df):
    """Return a DataFrame of total revenue per product, sorted descending."""
    return (
        df.groupby("product")["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=False)
    )


def get_monthly_revenue(df):
    """Return monthly revenue trend as a DataFrame."""
    monthly = df.groupby("month")["revenue"].sum().reset_index()
    monthly = monthly.sort_values("month")
    return monthly


def get_revenue_by_category(df):
    """Return revenue split by product category."""
    return (
        df.groupby("category")["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=False)
    )


def get_revenue_by_region(df):
    """Return revenue split by sales region."""
    return (
        df.groupby("region")["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=False)
    )


def get_top_n_products(df, n=3):
    """Return top N products by revenue."""
    return get_revenue_by_product(df).head(n)


def get_summary_stats(df):
    """Return a quick summary dictionary for the dashboard header."""
    return {
        "total_revenue": get_total_revenue(df),
        "total_orders": len(df),
        "total_products": df["product"].nunique(),
        "best_product": get_best_selling_product(df),
        "top_region": df.groupby("region")["revenue"].sum().idxmax(),
    }
