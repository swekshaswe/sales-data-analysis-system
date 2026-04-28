# agent.py
# Simple query-based decision support agent
# User types a question → agent matches keywords → returns an answer

from analysis import (
    get_total_revenue,
    get_best_selling_product,
    get_monthly_revenue,
    get_revenue_by_product,
    get_revenue_by_region,
    get_top_n_products,
    get_revenue_by_category,
)


def answer_query(query: str, df) -> str:
    """
    Takes a natural language query string and the cleaned DataFrame.
    Returns a plain-text answer based on keyword matching.
    """
    query = query.lower().strip()

    # ── Total Revenue ──────────────────────────────────────────────────────────
    if any(word in query for word in ["total revenue", "revenue", "total sales", "earnings"]):
        total = get_total_revenue(df)
        return f"💰 Total Revenue: ₹{total:,.0f}"

    # ── Best Selling Product ───────────────────────────────────────────────────
    elif any(word in query for word in ["best selling", "top product", "most sold", "best product", "popular"]):
        product = get_best_selling_product(df)
        qty = df.groupby("product")["quantity"].sum()[product]
        return f"🏆 Best Selling Product: **{product}** with {qty:,} units sold."

    # ── Monthly Trend ──────────────────────────────────────────────────────────
    elif any(word in query for word in ["monthly", "month", "trend", "over time", "monthly trend"]):
        monthly = get_monthly_revenue(df)
        lines = "\n".join(
            [f"  {row['month']}: ₹{row['revenue']:,.0f}" for _, row in monthly.iterrows()]
        )
        return f"📅 Monthly Revenue Trend:\n{lines}"

    # ── Top 3 Products ─────────────────────────────────────────────────────────
    elif any(word in query for word in ["top 3", "top three", "top products", "best products"]):
        top = get_top_n_products(df, 3)
        lines = "\n".join(
            [f"  {i+1}. {row['product']}: ₹{row['revenue']:,.0f}" for i, (_, row) in enumerate(top.iterrows())]
        )
        return f"🥇 Top 3 Products by Revenue:\n{lines}"

    # ── Revenue by Region ──────────────────────────────────────────────────────
    elif any(word in query for word in ["region", "area", "location", "zone"]):
        regions = get_revenue_by_region(df)
        lines = "\n".join(
            [f"  {row['region']}: ₹{row['revenue']:,.0f}" for _, row in regions.iterrows()]
        )
        return f"🗺️ Revenue by Region:\n{lines}"

    # ── Revenue by Category ────────────────────────────────────────────────────
    elif any(word in query for word in ["category", "segment", "type"]):
        cats = get_revenue_by_category(df)
        lines = "\n".join(
            [f"  {row['category']}: ₹{row['revenue']:,.0f}" for _, row in cats.iterrows()]
        )
        return f"📦 Revenue by Category:\n{lines}"

    # ── Total Orders ───────────────────────────────────────────────────────────
    elif any(word in query for word in ["total orders", "orders", "transactions", "how many orders"]):
        return f"🧾 Total Orders: {len(df):,}"

    # ── Lowest Selling Product ─────────────────────────────────────────────────
    elif any(word in query for word in ["lowest", "worst", "least", "bottom"]):
        worst = df.groupby("product")["revenue"].sum().idxmin()
        rev = df.groupby("product")["revenue"].sum()[worst]
        return f"📉 Lowest Revenue Product: **{worst}** with ₹{rev:,.0f} in revenue."

    # ── Average Order Value ────────────────────────────────────────────────────
    elif any(word in query for word in ["average", "avg", "mean", "per order"]):
        avg = df["revenue"].mean()
        return f"📊 Average Revenue per Order: ₹{avg:,.0f}"

    # ── Fallback ───────────────────────────────────────────────────────────────
    else:
        return (
            "🤔 I didn't understand that query. Try asking:\n"
            "  • Total revenue\n"
            "  • Best selling product\n"
            "  • Monthly trend\n"
            "  • Top 3 products\n"
            "  • Revenue by region\n"
            "  • Revenue by category\n"
            "  • Total orders\n"
            "  • Lowest selling product\n"
            "  • Average order value"
        )
