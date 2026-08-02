import streamlit as st
 
st.set_page_config(page_title="About", page_icon="ℹ️", layout="wide")
 
st.title("ℹ️ About")
 
import streamlit as st
 
st.set_page_config(page_title="About", page_icon="ℹ️")
 
# ==================== Page Title ====================
 
st.title("ℹ️ About Retail AI Assistant")
st.write(
    "An AI-powered retail assistant designed to help users discover, compare, and analyze products using Generative AI technologies."
)
 
st.divider()
 
# ==================== Project Overview ====================
 
st.header("📖 Project Overview")
 
st.write("""
The Retail AI Assistant is a smart shopping assistant that enhances the customer experience by providing personalized product recommendations, intelligent product comparisons, AI-powered conversations, and customer insights through an interactive web interface.
""")
 
st.divider()
 
# ==================== Key Features ====================
 
st.header("✨ Key Features")
 
st.markdown("""
- 🤖 AI-powered Product Recommendations
- ⚖️ Intelligent Product Comparison
- 💬 Conversational AI Assistant
- 📊 Customer Insights Dashboard
- 🔍 Smart Product Search
- 📈 Interactive Analytics
""")
 
st.divider()
 
# ==================== Technology Stack ====================
 
st.header("🛠️ Technology Stack")
 
tech1, tech2, tech3 = st.columns(3)
 
with tech1:
    st.info("""
**Frontend**
- Streamlit
- Python
""")
 
with tech2:
    st.info("""
**AI**
- LangChain
- LangGraph
- RAG
- LLM
""")
 
with tech3:
    st.info("""
**Backend**
- Pandas
- Vector Database
- CSV Dataset
""")
 
st.divider()
 
# ==================== Future Scope ====================
 
st.header("🚀 Future Enhancements")
 
st.markdown("""
- Voice-enabled AI assistant
- Real-time product recommendations
- Multi-language support
- Sentiment analysis
- User authentication
- Cloud deployment
""")
 
st.divider()
 
# ==================== Acknowledgement ====================
 
st.success(
    "🎓 This project was developed as part of the Generative AI Capstone Project using Streamlit, LangChain, LangGraph, and Retrieval-Augmented Generation (RAG)."
)

 
 