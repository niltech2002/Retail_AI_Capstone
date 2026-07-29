import streamlit as st
 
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
 
st.button("🎯 Recommend Products", use_container_width=True)
 
st.divider()
 
# ==================== Recommended Products ====================
 
st.subheader("📦 Recommended Products")
 
col1, col2, col3 = st.columns(3)
 
with col1:
    st.container(border=True)
    st.image("https://placehold.co/300x200")
    st.markdown("### Product 1")
    st.write("⭐ 4.7")
    st.write("💰 ₹24,999")
    st.button("View Details", key="p1")
 
with col2:
    st.container(border=True)
    st.image("https://placehold.co/300x200")
    st.markdown("### Product 2")
    st.write("⭐ 4.5")
    st.write("💰 ₹18,499")
    st.button("View Details", key="p2")
 
with col3:
    st.container(border=True)
    st.image("https://placehold.co/300x200")
    st.markdown("### Product 3")
    st.write("⭐ 4.8")
    st.write("💰 ₹29,999")
    st.button("View Details", key="p3")
 
st.divider()
 
# ==================== Backend Integration ====================
 
st.info(
    "🚧 Product recommendations will appear here after integrating the Recommendation Engine and RAG backend."
)