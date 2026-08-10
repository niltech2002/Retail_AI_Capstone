import streamlit as st

st.markdown("""
<style>.block-container{padding-top:1.5rem;max-width:1100px;}</style>
""", unsafe_allow_html=True)
 
# ==================== Page Title ====================
 
st.title("Meet Our Team")
 
st.write(
    "Our Retail AI Assistant is the result of a collaborative effort, with each team member contributing to different aspects of the project."
)
 
st.divider()
 
# ==================== Team Members ====================
 
col1, col2 = st.columns(2)
 
with col1:
    with st.container(border=True):
        st.subheader("Rudranil")
        st.write("**Role:** Frontend Developer")
        st.write(
            "Designed and developed the complete Streamlit user interface, "
            "including page layouts, navigation, reusable UI components, and overall user experience."
        )
 
with col2:
    with st.container(border=True):
        st.subheader("Divyanshu")
        st.write("**Role:** Backend, API Layer & AI Agent")
        st.write(
            "Developing the backend services, API integration, and AI agent workflow for seamless application functionality."
        )
 
col3, col4 = st.columns(2)
 
with col3:
    with st.container(border=True):
        st.subheader("Surya")
        st.write("**Role:** Backend, API Layer & AI Agent")
        st.write(
            "Contributing to backend development, API implementation, and AI agent orchestration."
        )
 
with col4:
    with st.container(border=True):
        st.subheader("Koushik")
        st.write("**Role:** Backend, API Layer & AI Agent")
        st.write(
            "Building backend components and supporting AI agent integration with APIs."
        )
 
col5, col6 = st.columns(2)
 
with col5:
    with st.container(border=True):
        st.subheader("Anshul")
        st.write("**Role:** RAG Developer")
        st.write(
            "Implementing the Retrieval-Augmented Generation (RAG) pipeline for intelligent product retrieval and context-aware responses."
        )
 
with col6:
    with st.container(border=True):
        st.subheader("Himanshu")
        st.write("**Role:** RAG Developer")
        st.write(
            "Developing and optimizing the RAG pipeline to enhance AI-generated recommendations and responses."
        )
 
st.divider()
 
# ==================== Team Vision ====================
 
st.success(
    "Together, our team combines expertise in Frontend Development, Backend Engineering, API Integration, AI Agents, and Retrieval-Augmented Generation (RAG) to build an intelligent Retail AI Assistant."
)
 