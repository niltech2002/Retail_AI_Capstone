import streamlit as st
 
st.set_page_config(page_title="Product Comparison", page_icon="⚖️")
 
# ==================== Page Title ====================
 
st.title("⚖️ Product Comparison")
st.write("Compare two products side-by-side to make better purchasing decisions.")
 
st.divider()
 
# ==================== Product Selection ====================
 
col1, col2 = st.columns(2)
 
with col1:
    product1 = st.selectbox(
        "📦 Select Product 1",
        [
            "Select Product",
            "Product A",
            "Product B",
            "Product C",
            "Product D"
        ]
    )
 
with col2:
    product2 = st.selectbox(
        "📦 Select Product 2",
        [
            "Select Product",
            "Product A",
            "Product B",
            "Product C",
            "Product D"
        ]
    )
 
st.button("⚖️ Compare Products", use_container_width=True)
 
st.divider()
 
# ==================== Product Overview ====================
 
col1, col2 = st.columns(2)
 
with col1:
    with st.container(border=True):
        st.image("https://placehold.co/300x200")
        st.subheader("Product A")
        st.write("⭐ Rating: 4.6")
        st.write("💰 Price: ₹24,999")
        st.write("🏷️ Brand: Example Brand")
 
with col2:
    with st.container(border=True):
        st.image("https://placehold.co/300x200")
        st.subheader("Product B")
        st.write("⭐ Rating: 4.4")
        st.write("💰 Price: ₹21,999")
        st.write("🏷️ Brand: Example Brand")
 
st.divider()
 
# ==================== Comparison Table ====================
 
st.subheader("📊 Feature Comparison")
 
comparison_data = {
    "Feature": [
        "Price",
        "Rating",
        "Brand",
        "Category",
        "Availability"
    ],
    "Product A": [
        "₹24,999",
        "4.6 ⭐",
        "Brand X",
        "Electronics",
        "In Stock"
    ],
    "Product B": [
        "₹21,999",
        "4.4 ⭐",
        "Brand Y",
        "Electronics",
        "In Stock"
    ]
}
 
st.table(comparison_data)
 
st.divider()
 
# ==================== Backend Integration ====================
 
st.info(
    "🚧 Product comparison data will be displayed here after integrating the backend recommendation and product database."
)