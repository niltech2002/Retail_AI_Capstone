import streamlit as st
 
st.set_page_config(page_title="Retail AI Assistant", page_icon="🛍️")
 
# ==================== Hero Section ====================
 
st.title("🛍️ Retail AI Assistant")
st.write(
    "Welcome to the Retail AI Assistant! Discover products, compare options, "
    "get AI-powered recommendations, and gain valuable customer insights—all in one place."
)
 
st.divider()
 
# ==================== Features ====================
 
st.subheader("✨ What You Can Do")
 
col1, col2 = st.columns(2)
 
with col1:
    with st.container(border=True):
        st.markdown("### 🤖 AI Recommendations")
        st.write("Receive personalized product recommendations based on your preferences.")
 
    with st.container(border=True):
        st.markdown("### ⚖️ Product Comparison")
        st.write("Compare products side-by-side to make smarter buying decisions.")
 
with col2:
    with st.container(border=True):
        st.markdown("### 💬 Ask AI")
        st.write("Interact with an AI assistant to get product suggestions and answers.")
 
    with st.container(border=True):
        st.markdown("### 📊 Customer Insights")
        st.write("Explore analytics, trends, and customer behavior through interactive dashboards.")
 
st.divider()
 
# ==================== Quick Stats ====================
 
st.subheader("📈 Platform Overview")
 
col1, col2, col3, col4 = st.columns(4)
 
with col1:
    st.metric("🛍️ Products", "10K+")
 
with col2:
    st.metric("👥 Customers", "5K+")
 
with col3:
    st.metric("⭐ Avg Rating", "4.8")
 
with col4:
    st.metric("🤖 AI Support", "24/7")
 
st.divider()
 
# ==================== Quick Navigation ====================
 
st.subheader("🚀 Explore the Platform")
 
st.markdown("""
- 🛍️ **Product Recommendation** – Find products tailored to your needs.
- ⚖️ **Product Comparison** – Compare features, prices, and ratings.
- 💬 **Ask AI** – Chat with the Retail AI Assistant.
- 📊 **Customer Insights** – View analytics and trends.
- 👥 **Team** – Meet the project contributors.
- ℹ️ **About** – Learn more about the project.
""")
 
st.divider()
 
# ==================== Footer ====================
 
st.success(
    "🎉 Welcome! Use the sidebar to navigate through the Retail AI Assistant features."
)
 

 