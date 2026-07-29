import streamlit as st
from PIL import Image
 
def render_hero():
 
    left, right = st.columns([3,2])
 
    with left:
        st.title("🛒 Retail AI Assistant")
        st.subheader("Your Intelligent Shopping Companion")
 
        st.write("""
Discover smarter shopping with AI-powered recommendations,
product comparison, customer insights, and an intelligent shopping assistant.
""")
 
        if st.button("🚀 Start Exploring", use_container_width=True):
            st.success("Navigate using the sidebar.")
 
    with right:
        hero = Image.open("assets/hero.png")
        st.image(hero, use_container_width=True)