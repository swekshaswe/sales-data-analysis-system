# app.py
# Streamlit Dashboard — Sales Data Analysis and Decision Support System

import streamlit as st
import pandas as pd
import plotly.express as px

from analysis import load_and_clean_data, get_summary_stats, get_revenue_by_product, get_monthly_revenue, get_revenue_by_region, get_revenue_by_category
from agent import answer_query

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Sales Decision Support System",
    page_icon="📊",
    layout="wide",
)

# ── Load Data ──────────────────────────────────────────────────────────────────
@st.cache_data
def get_data():
    return load_and_clean_data("data/sales_data.csv")

df = get_data()
stats = get_summary_stats(df)

# ── Title ──────────────────────────────────────────────────────────────────────
st.title("📊 Sales Data Analysis & Decision Support System")
st.caption("Final Year B.Tech CSE Project | Data Analytics + Agentic AI + DevOps")
st.divider()

# ── KPI Cards ──────────────────────────────────────────────────────────────────
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("💰 Total Revenue", f"₹{stats['total_revenue']:,.0f}")
col2.metric("🧾 Total Orders", f"{stats['total_orders']:,}")
col3.metric("📦 Products", f"{stats['total_products']}")
col4.metric("🏆 Best Product", stats["best_product"])
col5.metric("🗺️ Top Region", stats["top_region"])

st.divider()

# ── Charts Row 1 ───────────────────────────────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("📅 Monthly Revenue Trend")
    monthly = get_monthly_revenue(df)
    fig1 = px.line(
        monthly, x="month", y="revenue",
        markers=True,
        labels={"month": "Month", "revenue": "Revenue (₹)"},
        color_discrete_sequence=["#4F8EF7"]
    )
    fig1.update_layout(xaxis_tickangle=-45, margin=dict(t=20, b=20))
    st.plotly_chart(fig1, use_container_width=True)

with col_b:
    st.subheader("🏷️ Revenue by Product")
    prod_rev = get_revenue_by_product(df)
    fig2 = px.bar(
        prod_rev, x="product", y="revenue",
        labels={"product": "Product", "revenue": "Revenue (₹)"},
        color="revenue",
        color_continuous_scale="Blues"
    )
    fig2.update_layout(margin=dict(t=20, b=20), coloraxis_showscale=False)
    st.plotly_chart(fig2, use_container_width=True)

# ── Charts Row 2 ───────────────────────────────────────────────────────────────
col_c, col_d = st.columns(2)

with col_c:
    st.subheader("🗺️ Revenue by Region")
    region_rev = get_revenue_by_region(df)
    fig3 = px.pie(
        region_rev, names="region", values="revenue",
        color_discrete_sequence=px.colors.sequential.Blues_r
    )
    fig3.update_layout(margin=dict(t=20, b=20))
    st.plotly_chart(fig3, use_container_width=True)

with col_d:
    st.subheader("📦 Revenue by Category")
    cat_rev = get_revenue_by_category(df)
    fig4 = px.bar(
        cat_rev, x="category", y="revenue",
        labels={"category": "Category", "revenue": "Revenue (₹)"},
        color="revenue",
        color_continuous_scale="Teal"
    )
    fig4.update_layout(margin=dict(t=20, b=20), coloraxis_showscale=False)
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ── Raw Data Table ─────────────────────────────────────────────────────────────
with st.expander("🔍 View Raw Data"):
    st.dataframe(df, use_container_width=True)

st.divider()

# ── AI Query Agent ─────────────────────────────────────────────────────────────
st.subheader("🤖 Ask the Decision Support Agent")
st.caption("Type a question about your sales data and get an instant answer.")

# Suggested queries as quick buttons
st.write("**Quick queries:**")
q_cols = st.columns(4)
suggestions = [
    "Total revenue",
    "Best selling product",
    "Monthly trend",
    "Top 3 products",
    "Revenue by region",
    "Revenue by category",
    "Total orders",
    "Average order value",
]

# Session state for query input
if "query_input" not in st.session_state:
    st.session_state.query_input = ""

for i, suggestion in enumerate(suggestions):
    if q_cols[i % 4].button(suggestion, key=f"btn_{i}"):
        st.session_state.query_input = suggestion

# Text input
user_query = st.text_input(
    "Your question:",
    value=st.session_state.query_input,
    placeholder="e.g. What is the best selling product?",
    key="main_input"
)

if st.button("🔍 Ask", type="primary") and user_query:
    with st.spinner("Thinking..."):
        response = answer_query(user_query, df)
    st.success(response)

st.divider()
st.caption("Built with Python · Pandas · Streamlit · Plotly | Deployed via GitHub Actions CI/CD")
