# ==================== Imports ====================
 
import streamlit as st

# ==================== Page Configuration ====================
 
st.set_page_config(
    page_title="Retail AI Assistant",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from components.hero import render_hero
from components.search import render_search
from components.metrics import render_metrics
from components.feature_cards import render_feature_cards
from components.footer import render_footer
 
home = st.Page("pages/Home.py", title="Home")
recommend = st.Page("pages/Product_Recommendation.py", title="Product Recommendation")
compare = st.Page("pages/Product_Comparison.py", title="Product Comparison")
insights = st.Page("pages/Customer_Insights.py", title="Customer Insights")
ask = st.Page("pages/Ask_AI.py", title="Ask AI")
about = st.Page("pages/About.py", title="About")
team = st.Page("pages/Team.py", title="Team")
 
pg = st.navigation([
    home,
    recommend,
    compare,
    insights,
    ask,
    about,
    team,
])
 
pg.run()
 
 