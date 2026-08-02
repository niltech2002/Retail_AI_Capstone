# ==================== Imports ====================
 
import streamlit as st
 
from components.hero import render_hero
from components.search import render_search
from components.metrics import render_metrics
from components.feature_cards import render_feature_cards
from components.footer import render_footer
 
 
# ==================== Page Configuration ====================
 
st.set_page_config(
    page_title="Retail AI Assistant",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)
 
 
# ==================== Custom CSS ====================
 
st.markdown(
    """
    <style>
        .block-container{
            padding-top:2rem;
            padding-bottom:2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)
 
 
# ==================== Main Application ====================
 
def main():
 
    render_hero()
 
    render_search()
 
    render_metrics()
 
    render_feature_cards()
 
    render_footer()
 
 
# ==================== Run Application ====================
 
if __name__ == "__main__":
    main()