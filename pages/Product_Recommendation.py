import streamlit as st
from services.recommendation_service import recommend_products
 
 
st.set_page_config(page_title="Product Recommendation", page_icon="🛍️")
 
# ==================== Page Title ====================
 
st.title("🛍️ Product Recommendation")
st.write("Find personalized product recommendations based on your preferences.")
 
st.divider()
 
# ==================== Filters ====================
 
col1, col2 = st.columns(2)
 
with col1:
    product = st.text_input(
        "🔍 Search Product",
        placeholder="e.g. iPhone, Laptop, Shoes..."
    )
 
    category = st.selectbox(
        "📂 Category",
        [
            "All",
            "Electronics",
            "Fashion",
            "Home & Kitchen",
            "Beauty",
            "Sports"
        ]
    )
 
with col2:
    rating = st.slider(
        "⭐ Minimum Rating",
        0.0,
        5.0,
        4.0,
        0.5
    )
 
    price = st.slider(
        "💰 Price Range",
        0,
        100000,
        (1000, 30000)
    )
 
if st.button("Recommend Products", use_container_width=True):
    with st.spinner("Finding the best products for you..."):
        response = recommend_products(
            product=product,
            category=category,
            rating=rating,
            price=price,
        )
    st.success("Recommendations Generated!")
 
    st.markdown(response)
 
st.divider()
 
# ==================== Recommended Products ====================
 