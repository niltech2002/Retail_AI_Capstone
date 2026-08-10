import streamlit as st
import requests
import streamlit_shadcn_ui as ui
import re

from utils.backend_client import backend_post
from utils.product_icon import get_product_icon_html

st.markdown("""
<style>
    .block-container{padding-top:1.5rem;max-width:1280px;}
</style>
""", unsafe_allow_html=True)
 
# ==================== Page Title ====================

st.markdown("""
<div style="background:linear-gradient(135deg,#0c4a6e,#075985,#0369a1);
            border-radius:14px;padding:1.75rem 2rem;margin-bottom:1.5rem;color:white;">
    <h1 style="margin:0;font-size:2rem;font-weight:800;">Product Recommendation</h1>
    <p style="margin:0.4rem 0 0;opacity:.75;">AI-powered recommendations using LangGraph retrieval and accessory bundling.</p>
</div>
""", unsafe_allow_html=True)
 
st.divider()
 
# ==================== Filters ====================

# pre-fill query when navigating from homepage search card
_prefill = st.session_state.pop("prefill_rec_query", "")
 
col1, col2 = st.columns(2)
 
with col1:
    product = st.text_input(
        "Search Product",
        value=_prefill,
        placeholder="e.g. iPhone, Laptop, Shoes..."
    )

    category = st.selectbox(
        "Category",
        ["All", "Electronics", "Fashion", "Home & Kitchen", "Beauty", "Sports"]
    )
 
with col2:
    rating = st.slider("Minimum Rating", 0.0, 5.0, 4.0, 0.5)
    price = st.slider("Price Range (Rs)", 0, 100000, (1000, 30000))
 
if "recommendation_response" not in st.session_state:
    st.session_state.recommendation_response = None


def _format_summary_text(summary: str) -> str:
    text = (summary or "").strip()
    if not text:
        return "Recommendations generated."

    # Convert compressed markdown-like chunks into readable lines.
    text = text.replace(" - **", "\n- **")
    text = re.sub(r"\s{2,}", " ", text)
    return text

if ui.button("Get Recommendations", key="recommend_submit", variant="default"):
    payload = {
        "query": product or "best products",
        "category": None if category == "All" else category,
        "min_rating": rating,
        "min_price": price[0],
        "max_price": price[1],
        "limit": 3,
    }
    try:
        with st.spinner("Loading recommendations..."):
            st.session_state.recommendation_response = backend_post("/api/v1/recommendations", payload, timeout=90)
    except requests.RequestException as exc:
        st.error(f"Recommendation request failed: {exc}")
        st.session_state.recommendation_response = None
 
st.divider()
 
# ==================== Recommended Products ====================

st.subheader("Recommended Products")

response = st.session_state.recommendation_response
if response:
    summary = _format_summary_text(response.get("summary", "Recommendations generated."))
    with st.container(border=True):
        st.markdown("**Recommendations ready**")
        st.markdown(summary)
    items = response.get("recommendations", [])
    if items:
        columns = st.columns(min(3, len(items)))
        for index, item in enumerate(items[:3]):
            product_data = item.get("product", {})
            avail = product_data.get("availability", "")
            avail_v = "default" if "stock" in avail.lower() and "out" not in avail.lower() else "destructive"
            matched = item.get("matched_attributes", [])
            with columns[index]:
                icon_html = get_product_icon_html(product_data, height=180)
                st.markdown(f"""
                <div style="background:white;border:1px solid #e2e8f0;border-radius:14px;
                            overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.06);">
                    {icon_html}
                    <div style="padding:1rem 1rem 0.5rem;">
                        <div style="font-weight:700;font-size:1rem;color:#0f172a;margin-bottom:2px;">
                            {product_data.get('name','')}
                        </div>
                        <div style="font-size:0.8rem;color:#64748b;margin-bottom:0.5rem;">
                            {product_data.get('brand','')} | {product_data.get('category','')}
                        </div>
                        <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;">
                            <span style="font-weight:700;font-size:1.05rem;">Rs {float(product_data.get('price',0)):,.0f}</span>
                            <span style="color:#f59e0b;font-weight:600;">Rating: {product_data.get('rating','-')}</span>
                        </div>
                        <div style="font-size:0.8rem;color:#64748b;font-style:italic;">{item.get('reason','')}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                badge_items = [{"label": avail, "variant": avail_v}]
                if matched:
                    badge_items += [{"label": m, "variant": "secondary"} for m in matched[:2]]
                ui.badges(badge_list=badge_items, class_name="flex gap-1 flex-wrap px-4 pb-3", key=f"rec_badges_{index}")
    else:
        st.info("No recommendations found. Try adjusting the filters.")
else:
    st.info("Set your preferences above and click Get Recommendations.")
 
st.divider()