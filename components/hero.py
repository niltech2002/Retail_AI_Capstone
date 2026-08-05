import streamlit as st
 
 
def render_hero():
 
    left, right = st.columns([3, 2], gap="large")
 
    # ---------------- LEFT ---------------- #
 
    with left:
 
        st.title("🛒 Retail AI Assistant")
 
        st.subheader("Your Intelligent Shopping Companion")
 
        st.write(
            """
            Welcome to the next generation of retail intelligence.
 
            Our AI-powered assistant helps customers discover products,
            compare alternatives, receive personalized recommendations,
            and gain valuable shopping insights—all from one platform.
            """
        )
 
        col1, col2 = st.columns(2)
 
        with col1:
            if st.button("Start Exploring", use_container_width=True):
                st.switch_page("pages/Product_Recommendation.py")
 
        with col2:
            if st.button("View Dashboard", use_container_width=True):
                st.switch_page("pages/Customer_Insights.py")
 
        st.success(
            "✨ AI Recommendations • Product Comparison • Customer Insights"
        )
 
    # ---------------- RIGHT ---------------- #
 
    with right:
 
        st.markdown("##")
 
        st.markdown(
            "<div style='text-align:center;font-size:120px;'>🛍️</div>",
            unsafe_allow_html=True,
        )
 
        st.markdown(
            "<h2 style='text-align:center;'>AI Powered Shopping</h2>",
            unsafe_allow_html=True,
        )
 
        st.markdown(
            "<p style='text-align:center;color:gray;'>"
            "Smart Recommendations</p>",
            unsafe_allow_html=True,
        )
 
        st.markdown(
            "<p style='text-align:center;color:gray;'>"
            "Better Decisions</p>",
            unsafe_allow_html=True,
        )
 
        st.markdown(
            "<p style='text-align:center;color:gray;'>"
            "Faster Shopping</p>",
            unsafe_allow_html=True,
        )
 
    st.divider()