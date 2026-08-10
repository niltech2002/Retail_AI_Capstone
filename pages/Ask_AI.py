import streamlit as st
 
from services.ask_ai_service import ask_ai
 
 
 
st.set_page_config(page_title="Ask AI", page_icon="🤖")
 
# ==================== Page Title ====================
 
st.title("🤖 Ask AI")
st.write("Ask questions about products and receive AI-powered recommendations.")
 
st.divider()
 
# ==================== Chat History ====================
 
st.subheader("💬 Conversation")
 
with st.chat_message("assistant"):
    st.write("👋 Hello! I'm your Retail AI Assistant. How can I help you today?")
 
with st.chat_message("user"):
    st.write("Suggest me the best gaming laptop under ₹80,000.")
 
with st.chat_message("assistant"):
    st.write(
        "Sure! Once the AI backend is connected, I'll recommend the best products based on your query."
    )
 
st.divider()
 
# ==================== User Input ====================
question = st.text_area(
    "Ask your question",
    placeholder="e.g. Which laptop is best under ₹50,000?"
) 

if st.button("Ask AI", use_container_width=True):
    with st.spinner("Thinking..."):
        response = ask_ai(question)
 
    st.success("Response Generated!")
    st.markdown(response)
 
st.divider()
 
# ==================== Suggested Questions ====================
 
st.subheader("💡 Try Asking")
 
col1, col2 = st.columns(2)
 
with col1:
    st.button("Best smartphone under ₹30,000")
    st.button("Top-rated wireless headphones")
    st.button("Recommend a gaming laptop")
 
with col2:
    st.button("Best budget smartwatch")
    st.button("Compare iPhone and Samsung")
    st.button("Best products for students")
 
st.divider()
 
# ==================== Backend Integration ====================
 
#st.info(
 #   "🚧 This chat interface will be connected to the LangGraph + RAG pipeline by the AI team."
#)
 

 

 
