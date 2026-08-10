import streamlit as st
from services.comparison_service import compare_products
 
st.set_page_config(
    page_title="Product Comparison"
    )
 
# ==========================
# Page Title
# ==========================
 
st.title("Product Comparison")
st.write("Compare any two products side-by-side to make better purchasing decisions.")
 
st.divider()
 
# ==========================
# Product Inputs
# ==========================
 
col1, col2 = st.columns(2)
 
with col1:
    product1 = st.text_input(
        "Product 1",
        placeholder="e.g. iPhone 16 Pro"
    )
 
with col2:
    product2 = st.text_input(
        "Product 2",
        placeholder="e.g. Samsung Galaxy S25"
    )
 
# ==========================
# Compare Button
# ==========================
 
if st.button("Compare Products", use_container_width=True):
 
    if not product1 or not product2:
        st.warning("Please enter both product names.")
    else:
        with st.spinner("Comparing products..."):
 
            response = compare_products(
                product1=product1,
                product2=product2
            )
 
        st.success("Comparison Generated!")
        st.markdown(response)
 
st.divider()
 
# ==========================
# Sample Comparisons
# ==========================
 
st.subheader("Try Comparing")
 
col1, col2 = st.columns(2)
 
with col1:
    st.button("iPhone 16 Pro vs Samsung Galaxy S25")
 
with col2:
    st.button("MacBook Air M4 vs Dell XPS 13")
 
st.info(
    "Enter any two products above and click Compare Products to generate an AI-powered comparison."
)