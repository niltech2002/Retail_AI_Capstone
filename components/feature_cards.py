# ==================== Imports ====================
 
import streamlit as st
import streamlit_shadcn_ui as ui
 
 
_CARDS = [
    {
        "icon": "AI",
        "title": "AI Product Recommendation",
        "desc": "Get personalized product picks powered by LangGraph retrieval and rule-based accessory bundling.",
        "badge": "RAG + LLM",
        "btn": "Explore",
        "key": "recommendation",
        "page": "pages/Product_Recommendation.py",
    },
    {
        "icon": "CMP",
        "title": "Product Comparison",
        "desc": "Side-by-side comparison of price, rating, features and availability to help you decide faster.",
        "badge": "AI Analysis",
        "btn": "Compare",
        "key": "comparison",
        "page": "pages/Product_Comparison.py",
    },
    {
        "icon": "CHAT",
        "title": "AI Shopping Assistant",
        "desc": "Ask anything about products and get retrieval-grounded answers with cited sources instantly.",
        "badge": "Ask Anything",
        "btn": "Chat Now",
        "key": "assistant",
        "page": "pages/Ask_AI.py",
    },
    {
        "icon": "INS",
        "title": "Customer Insights",
        "desc": "Analyze sentiment trends, top complaints, category performance and review patterns.",
        "badge": "Analytics",
        "btn": "View Insights",
        "key": "insights",
        "page": "pages/Customer_Insights.py",
    },
]


# ==================== Feature Cards ====================
 
def render_feature_cards():
    st.markdown("## Key Features")
    st.caption("Explore the intelligent capabilities designed to enhance your shopping experience.")
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    cols = [col1, col2, col3, col4]

    for col, card in zip(cols, _CARDS):
        with col:
            st.markdown(f"""
            <div style="background:white; border:1px solid #e2e8f0; border-radius:14px;
                        padding:1.5rem 1.25rem 1rem; min-height:200px;
                        box-shadow:0 1px 3px rgba(0,0,0,0.06); margin-bottom:0.5rem;">
                <div style="font-size:2.2rem; margin-bottom:0.75rem;">{card['icon']}</div>
                <div style="font-size:0.72rem; font-weight:600; color:#4f46e5;
                            text-transform:uppercase; letter-spacing:0.08em;
                            margin-bottom:0.5rem;">{card['badge']}</div>
                <div style="font-weight:700; font-size:1rem; color:#0f172a;
                            margin-bottom:0.5rem;">{card['title']}</div>
                <div style="font-size:0.85rem; color:#64748b; line-height:1.55;">{card['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if ui.button(card["btn"], key=card["key"], variant="outline"):
                st.switch_page(card["page"])

    st.divider()
 