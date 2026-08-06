import streamlit as st
import pandas as pd
import requests
import streamlit_shadcn_ui as ui

from utils.backend_client import backend_get

st.markdown("""
<style>
    .block-container{padding-top:1.5rem;max-width:1280px;}
</style>
""", unsafe_allow_html=True)
 
# ==================== Page Title ====================

st.markdown("""
<div style="background:linear-gradient(135deg,#064e3b,#065f46,#047857);
            border-radius:14px;padding:1.75rem 2rem;margin-bottom:1.5rem;color:white;">
    <h1 style="margin:0;font-size:2rem;font-weight:800;">Customer Insights</h1>
    <p style="margin:0.4rem 0 0;opacity:.75;">AI-summarized review trends, sentiment analysis, and category performance.</p>
</div>
""", unsafe_allow_html=True)

try:
    category_payload = backend_get("/api/v1/products/meta/categories")
    categories = category_payload.get("categories", [])
except requests.RequestException:
    categories = []

col_f1, col_f2 = st.columns([2, 4])
with col_f1:
    selected_category = st.selectbox("Filter by Category", ["All"] + categories)

params = {}
if selected_category != "All":
    params["category"] = selected_category

try:
    insights = backend_get("/api/v1/insights", params=params)
except requests.RequestException as exc:
    st.error(f"Failed to load insights: {exc}")
    insights = None
 
st.divider()
 
# ==================== KPI Cards ====================

if insights:
    overview = {item["label"]: item["value"] for item in insights.get("overview", [])}
else:
    overview = {}

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
with kpi1:
    ui.metric_card("Total Customers", str(overview.get("Customers", "-")), description="From interaction data", key="ins_kpi1")
with kpi2:
    ui.metric_card("Orders", str(overview.get("Orders", "-")), description="Catalog interactions", key="ins_kpi2")
with kpi3:
    ui.metric_card("Average Rating", str(overview.get("Avg Rating", "-")), description="Across products", key="ins_kpi3")
with kpi4:
    ui.metric_card("Revenue", str(overview.get("Revenue", "-")), description="Estimated total", key="ins_kpi4")
 
st.divider()
 
# ==================== Charts + Summary via Tabs ====================

active_tab = ui.tabs(["Sales Trends", "Categories", "AI Summary"], value="Sales Trends", key="ins_tabs")

if active_tab == "Sales Trends":
    if insights:
        sales = pd.DataFrame(
            [{"Month": item["label"], "Sales": item["value"]} for item in insights.get("monthly_sales", [])]
        )
        if not sales.empty:
            st.line_chart(sales.set_index("Month"), use_container_width=True)
        else:
            st.info("No monthly sales data available.")
    else:
        st.info("Insights unavailable.")

elif active_tab == "Categories":
    if insights:
        cat_perf = pd.DataFrame(
            [{"Category": item["label"], "Sales": item["value"]} for item in insights.get("category_performance", [])]
        )
        if not cat_perf.empty:
            st.bar_chart(cat_perf.set_index("Category"), use_container_width=True)
        else:
            st.info("No category performance data available.")
    else:
        st.info("Insights unavailable.")

elif active_tab == "AI Summary":
    if insights:
        summary_text = insights.get("summary", "No summary available.")
        ui.alert(title="AI Summary", description=summary_text, key="ins_summary_alert")

        sources = insights.get("sources", [])
        if sources:
            st.markdown("**Source References**")
            for source in sources:
                ui.badge(source, variant="secondary", key=f"ins_src_{hash(source)}")
        else:
            st.caption("No source references available.")
    else:
        st.info("Insights unavailable.")

st.divider()
