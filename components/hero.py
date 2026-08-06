import streamlit as st
import streamlit_shadcn_ui as ui
 
 
def render_hero():
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #1e1b4b 0%, #3730a3 55%, #4f46e5 100%);
        border-radius: 20px; padding: 3rem 2.5rem; margin-bottom: 1.5rem; color: white;
        box-shadow: 0 20px 60px rgba(79,70,229,0.35);
    ">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem;">
            <div style="flex:1; min-width:260px;">
                <div style="display:flex; align-items:center; gap:12px; margin-bottom:1.25rem;">
                    <span style="font-size:1rem; font-weight:700;">RAI</span>
                    <span style="font-size:0.8rem; background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.25); padding:4px 14px; border-radius:20px; font-weight:500; letter-spacing:0.05em;">AI-POWERED PLATFORM</span>
                </div>
                <h1 style="font-size:3rem; font-weight:900; margin:0 0 0.6rem; line-height:1.05; letter-spacing:-0.03em;">Retail AI Assistant</h1>
                <p style="font-size:1.1rem; opacity:0.8; margin:0 0 2rem; max-width:520px; line-height:1.6;">
                    Discover products, compare alternatives, get AI recommendations and customer insights - all in one intelligent platform.
                </p>
                <div style="display:flex; flex-wrap:wrap; gap:10px;">
                    <span style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); border-radius:20px; padding:5px 14px; font-size:0.82rem; font-weight:500;">AI Recommendations</span>
                    <span style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); border-radius:20px; padding:5px 14px; font-size:0.82rem; font-weight:500;">Product Comparison</span>
                    <span style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); border-radius:20px; padding:5px 14px; font-size:0.82rem; font-weight:500;">Customer Insights</span>
                    <span style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); border-radius:20px; padding:5px 14px; font-size:0.82rem; font-weight:500;">Ask AI</span>
                </div>
            </div>
            <div style="font-size:3rem; opacity:0.18; user-select:none; font-weight:900; letter-spacing:0.2em;">SHOP</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([2, 2, 4])
    with col1:
        if ui.button("Start Exploring", key="hero_explore", variant="default"):
            st.switch_page("pages/Product_Recommendation.py")
    with col2:
        if ui.button("View Dashboard", key="hero_dash", variant="outline"):
            st.switch_page("pages/Customer_Insights.py")

    st.divider()
