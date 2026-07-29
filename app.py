import streamlit as st
 
from utils.css_loader import load_css
 
from components.hero import render_hero
from components.search import render_search
from components.metrics import render_metrics
from components.feature_cards import render_feature_cards
from components.footer import render_footer
 
load_css()
 
st.set_page_config(
    page_title="Retail AI Assistant",
    page_icon="🛒",
    layout="wide"
)
 
render_hero()
render_search()
render_metrics()
render_feature_cards()
render_footer()