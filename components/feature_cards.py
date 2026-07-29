import streamlit as st
 
def render_feature_cards():
 
    st.markdown("## 🚀 Features")
 
    col1, col2 = st.columns(2)
 
    with col1:
        st.info("🤖 AI Shopping Assistant")
        st.info("🎯 Smart Product Recommendations")
 
    with col2:
        st.info("📊 Product Comparison")
        st.info("📈 Customer Insights Dashboard")