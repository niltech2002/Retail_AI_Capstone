# ==================== Imports ====================
 
import streamlit as st
 
 
# ==================== Metrics Section ====================
 
def render_metrics():
 
    st.markdown("## 📊 Platform Overview")
 
    st.write(
        "Discover the power of our AI-driven retail platform through key statistics."
    )
 
    col1, col2, col3, col4 = st.columns(4)
 
    with col1:
        st.metric(
            label="🛍️ Products",
            value="25K+",
            delta="2K Added"
        )
 
    with col2:
        st.metric(
            label="👥 Customers",
            value="10K+",
            delta="850 New"
        )
 
    with col3:
        st.metric(
            label="⭐ Average Rating",
            value="4.9",
            delta="0.2 Increase"
        )
 
    with col4:
        st.metric(
            label="🤖 AI Accuracy",
            value="98%",
            delta="1.5% Better"
        )
 
    st.divider()
 