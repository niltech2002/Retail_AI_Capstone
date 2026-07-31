import streamlit as st
import pandas as pd
 
st.set_page_config(page_title="Customer Insights", page_icon="📊")
 
# ==================== Page Title ====================
 
st.title("📊 Customer Insights")
st.write("Analyze customer behavior, product trends, and sales performance.")
 
st.divider()
 
# ==================== KPI Cards ====================
 
col1, col2, col3, col4 = st.columns(4)
 
with col1:
    st.metric("👥 Total Customers", "12,450")
 
with col2:
    st.metric("🛒 Orders", "3,280")
 
with col3:
    st.metric("⭐ Avg Rating", "4.6")
 
with col4:
    st.metric("💰 Revenue", "$125K")
 
st.divider()
 
# ==================== Charts ====================
 
col1, col2 = st.columns(2)
 
with col1:
    st.subheader("Monthly Sales")
 
    sales = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Sales": [120, 160, 180, 140, 220, 260]
    })
 
    st.line_chart(sales.set_index("Month"))
 
with col2:
    st.subheader("Category Performance")

    category_perf = pd.DataFrame({
        "Category": ["Electronics", "Fashion", "Home & Kitchen", "Beauty", "Sports"],
        "Sales": [500, 300, 200, 150, 100]
    })

    st.bar_chart(category_perf.set_index("Category"))