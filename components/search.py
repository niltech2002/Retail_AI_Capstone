import streamlit as st
 
 
def render_search():
 
    search = st.text_input(
        "🔍 Search Products",
        placeholder="Laptop, Shoes, Mobile..."
    )
 
    if search:
        st.success(f"Searching for: {search}")