# ==================== Imports ====================
 
import streamlit as st
 
 
# ==================== Footer ====================
 
def render_footer():
 
    st.divider()
 
    col1, col2, col3 = st.columns(3)
 
    with col1:
        st.markdown("### 🛒 Retail AI Assistant")
        st.caption(
            "An AI-powered shopping platform that helps users discover, compare, and choose products intelligently."
        )
 
    with col2:
        st.markdown("### 📌 Quick Links")
        st.write("🏠 Home")
        if st.button("🔍 Search",key="footer_search"):
            st.switch_page("pages/Product_Recommendation.py")
        if st.button("📊 Dashboard",key="footer_dashboard"):
            st.switch_page("pages/Customer_Insights.py")
        if st.button("🤖 AI Assistant",key="footer_ai"):
            st.switch_page("pages/Ask_AI.py")
 
    with col3:
        st.markdown("### 👨‍💻 Developed By")
        st.write("Retail AI Capstone Team")
        st.caption("Powered by Streamlit • Python • AI")
 
    st.markdown(
        """
        <div style="text-align:center; color:gray; padding-top:20px;">
            © 2026 Retail AI Assistant | All Rights Reserved
        </div>
        """,
        unsafe_allow_html=True,
    )