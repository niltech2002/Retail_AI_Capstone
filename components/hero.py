import streamlit as st
 
def render_hero():
 
    left, right = st.columns([3, 2])
 
    with left:
        st.title("🛒 Retail AI Assistant")
        st.subheader("Your Intelligent Shopping Companion")
 
        st.write("""
        Discover smarter shopping with AI-powered recommendations,
        product comparison, customer insights, and an intelligent
        shopping assistant that helps you make better buying decisions.
        """)
 
        if st.button("🚀 Start Exploring", use_container_width=True):
            st.success("Navigate using the sidebar.")
 
    with right:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align:center; font-size:140px;">
                🛍️
            </div>
            <h3 style="text-align:center;">
                AI Powered Shopping
            </h3>
            <p style="text-align:center;color:gray;">
                Recommendations • Comparison • Insights
            </p>
            """,
            unsafe_allow_html=True,
        )