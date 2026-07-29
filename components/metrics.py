import streamlit as st
 
 
def render_metrics():
 
    st.divider()
 
    c1, c2, c3, c4 = st.columns(4)
 
    c1.metric("🛍 Products", "15K+")
    c2.metric("👥 Customers", "50K+")
    c3.metric("⭐ Rating", "4.8")
    c4.metric("🤖 AI Accuracy", "96%")
 
    st.divider()