import streamlit as st
import pandas as pd
from services.customer_insights_service import customer_insights
import matplotlib.pyplot as plt
 
 
st.set_page_config(page_title="Customer Insights", page_icon="📊")
 
# ==================== Page Title ====================
 
st.title("📊 Customer Insights")
st.write("Analyze customer behavior, product trends, and sales performance.")
 
st.divider()
 
# ==================== KPI Cards ====================
 
# col1, col2, col3, col4 = st.columns(4)
 
# with col1:
#     st.metric("👥 Total Customers", "12,450")
 
# with col2:
#     st.metric("🛒 Orders", "3,280")
 
# with col3:
#     st.metric("⭐ Avg Rating", "4.6")
 
# with col4:
#     st.metric("💰 Revenue", "$125K")

products = pd.read_csv("data/product_catalog_300_products.csv")
 
col1, col2, col3, col4 = st.columns(4)
 
with col1:
    st.metric("Products", len(products))
 
with col2:
    st.metric("Categories", products["Category"].nunique())
 
with col3:
    st.metric("Average Rating", round(products["Rating"].mean(), 2))
 
with col4:
    st.metric("Average Price", f"₹{int(products['Price'].mean())}")
 
st.divider()
 
# ==================== Charts ====================
 
col1, col2 = st.columns(2)
 
with col1:
    st.subheader("Category Revenue")
 
    category_sales = (
        products.groupby("Category")["Price"]
        .sum()
        .sort_values(ascending=False)
    )
 
    st.bar_chart(category_sales)
 
with col2:
    st.subheader("Stock Distribution")
 
    stock = (
        products.groupby("Category")["Stock"]
        .sum()
        .sort_values(ascending=False)
    )
 
    fig, ax = plt.subplots(figsize=(6, 6))
 
    ax.pie(
        stock,
        labels=stock.index,
        autopct="%1.1f%%",
        startangle=90
    )
 
    ax.set_title("Stock Distribution by Category")
 
    st.pyplot(fig)

reviews = st.text_area(
    "Paste customer reviews here..."
)

if st.button("Analyze Reviews", use_container_width=True):
        with st.spinner("Analyzing customer reviews..."):
            response = customer_insights(reviews)
 
        st.success("Analysis Completed!")
        st.markdown(response)