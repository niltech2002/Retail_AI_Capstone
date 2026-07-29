# ==================== Imports ====================
 
import streamlit as st
 
 
# ==================== Search Section ====================
 
def render_search():
 
    st.markdown("## 🔍 Find Your Perfect Product")
 
    st.write(
        "Search from thousands of products and let AI help you choose the best one."
    )
 
    # Search Bar
 
    search = st.text_input(
        label="",
        placeholder="Search products (e.g. iPhone, Laptop, Headphones...)",
    )
 
    # Filters
 
    col1, col2, col3 = st.columns(3)
 
    with col1:
 
        category = st.selectbox(
            "📂 Category",
            [
                "All Categories",
                "Electronics",
                "Fashion",
                "Home & Kitchen",
                "Books",
                "Sports",
                "Beauty",
            ],
        )
 
    with col2:
 
        price = st.selectbox(
            "💲 Price Range",
            [
                "All Prices",
                "$0 - $100",
                "$100 - $500",
                "$500 - $1000",
                "$1000+",
            ],
        )
 
    with col3:
 
        rating = st.selectbox(
            "⭐ Customer Rating",
            [
                "All Ratings",
                "3★ & Above",
                "4★ & Above",
                "4.5★ & Above",
                "5★",
            ],
        )
 
    # Search Button
 
    if st.button("🚀 Search Products", use_container_width=True):
 
        if search.strip():
 
            st.success(f"Searching for **{search}**...")
 
        else:
 
            st.warning("Please enter a product name.")
 
    # Quick Search Suggestions
 
    st.caption("🔥 Popular Searches")
 
    quick1, quick2, quick3, quick4, quick5 = st.columns(5)
 
    with quick1:
        st.button("💻 Laptop")
 
    with quick2:
        st.button("📱 Mobile")
 
    with quick3:
        st.button("⌚ Smart Watch")
 
    with quick4:
        st.button("🎧 Headphones")
 
    with quick5:
        st.button("👟 Shoes")
 
    st.divider()