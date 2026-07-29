# ==================== Imports ====================
 
import streamlit as st
 
 
# ==================== Feature Cards ====================
 
def render_feature_cards():
 
    st.markdown("## ✨ Key Features")
 
    st.write(
        "Explore the intelligent capabilities designed to enhance your shopping experience."
    )
 
    col1, col2, col3 = st.columns(3)
 
    with col1:
 
        with st.container(border=True):
 
            st.subheader("🤖 AI Product Recommendation")
 
            st.write(
                "Get personalized product recommendations based on your preferences and search history."
            )
 
            st.button(
                "Explore",
                key="recommendation"
            )
 
    with col2:
 
        with st.container(border=True):
 
            st.subheader("⚖️ Product Comparison")
 
            st.write(
                "Compare multiple products side by side based on price, ratings, and features."
            )
 
            st.button(
                "Compare",
                key="comparison"
            )
 
    with col3:
 
        with st.container(border=True):
 
            st.subheader("💬 AI Shopping Assistant")
 
            st.write(
                "Ask questions about products and receive intelligent answers instantly."
            )
 
            st.button(
                "Chat Now",
                key="assistant"
            )
 
    st.divider()
 