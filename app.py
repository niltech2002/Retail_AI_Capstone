# ==================== Imports ====================

import streamlit as st


# ==================== Page Configuration ====================

st.set_page_config(
    page_title="Retail AI",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==================== Global CSS ====================

st.markdown("""
<style>
/* ── Base ─────────────────────────────────────── */
.stApp { background: #f8fafc; }
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1280px; }
h1 { font-weight: 800 !important; letter-spacing: -0.03em !important; }
h2 { font-weight: 700 !important; letter-spacing: -0.02em !important; }
h3 { font-weight: 600 !important; }
hr { border-color: #f1f5f9 !important; margin: 1.5rem 0 !important; }

/* ── Inputs ───────────────────────────────────── */
.stTextInput > div > div > input,
.stTextArea textarea {
    border-radius: 8px !important; border: 1.5px solid #e2e8f0 !important;
}
.stTextInput > div > div > input:focus,
.stTextArea textarea:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 3px rgba(79,70,229,0.12) !important;
}
.stSelectbox > div > div { border-radius: 8px !important; }

/* ── Buttons ──────────────────────────────────── */
.stButton > button {
    border-radius: 8px !important; font-weight: 500 !important;
    transition: all 0.15s ease !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(79,70,229,0.25) !important;
}

/* ── Misc ─────────────────────────────────────── */
.stAlert { border-radius: 10px !important; }
[data-testid="stMetric"] {
    background: white; padding: 1.25rem;
    border-radius: 12px; border: 1px solid #e2e8f0;
}

/* ── Dark Sidebar ─────────────────────────────── */
section[data-testid="stSidebar"] {
    background: #0f172a !important;
    border-right: 1px solid #1e293b !important;
    overflow: hidden !important;
}
section[data-testid="stSidebar"] > div,
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    overflow: hidden !important;
}
section[data-testid="stSidebar"] * { color: #cbd5e1 !important; }

/* Nav section headers */
section[data-testid="stSidebar"] p {
    font-size: 0.68rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    color: #475569 !important;
    margin: 0.75rem 0 0.25rem !important;
}

/* Nav links */
section[data-testid="stSidebar"] a {
    display: flex !important;
    align-items: center !important;
    gap: 10px !important;
    padding: 8px 12px !important;
    border-radius: 8px !important;
    margin: 2px 0 !important;
    color: #94a3b8 !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    text-decoration: none !important;
    transition: all 0.15s !important;
}
section[data-testid="stSidebar"] a:hover {
    background: rgba(79,70,229,0.18) !important;
    color: #e2e8f0 !important;
}
section[data-testid="stSidebar"] a[aria-current="page"] {
    background: rgba(79,70,229,0.3) !important;
    color: white !important;
    border-left: 3px solid #4f46e5 !important;
    padding-left: 9px !important;
}
section[data-testid="stSidebarNav"] a[aria-current="page"],
section[data-testid="stSidebarNav"] a[aria-current="page"] *,
section[data-testid="stSidebar"] a[aria-current="page"],
section[data-testid="stSidebar"] a[aria-current="page"] * {
    color: #ffffff !important;
    font-weight: 700 !important;
}

/* Sidebar collapse toggle */
button[data-testid="collapsedControl"] {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    color: white !important;
}

/* Scroll disabled by request */
</style>
""", unsafe_allow_html=True)


# ==================== Sidebar Branding ============

with st.sidebar:
    st.markdown("""
<div style="padding:1.25rem 0.5rem 0.75rem;">
    <div style="display:flex;align-items:center;gap:10px;">
        <div style="width:40px;height:40px;background:linear-gradient(135deg,#4f46e5,#7c3aed);
                    border-radius:10px;display:flex;align-items:center;justify-content:center;
                    font-size:1rem;font-weight:700;flex-shrink:0;">RAI</div>
        <div>
            <div style="font-weight:800;font-size:1.05rem;color:white!important;
                        letter-spacing:-0.02em;">Retail AI</div>
            <div style="font-size:0.7rem;color:#475569!important;">Intelligent Shopping</div>
        </div>
    </div>
</div>
<hr style="border-color:#1e293b!important;margin:0.5rem 0 0.75rem!important;">
""", unsafe_allow_html=True)


# ==================== Navigation ====================

pg = st.navigation(
    [
        st.Page("home.py", title="Home", default=True),
        st.Page("pages/Ask_AI.py", title="Ask AI"),
        st.Page("pages/Product_Recommendation.py", title="Recommendations"),
        st.Page("pages/Product_Comparison.py", title="Compare"),
        st.Page("pages/Customer_Insights.py", title="Customer Insights"),
        st.Page("pages/About.py", title="About"),
        st.Page("pages/Team.py", title="Team"),
    ]
)
pg.run()

