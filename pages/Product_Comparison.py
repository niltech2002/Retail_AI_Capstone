import streamlit as st
import pandas as pd
import requests
import streamlit_shadcn_ui as ui
import re

from utils.backend_client import backend_get, backend_post
from utils.product_icon import get_product_icon_html

st.markdown("""
<style>
    .block-container{padding-top:1.5rem;max-width:1280px;}
</style>
""", unsafe_allow_html=True)

# ==================== Page Title ====================

st.markdown("""
<div style="background:linear-gradient(135deg,#0f172a,#1e293b);
            border-radius:14px;padding:1.75rem 2rem;margin-bottom:1.5rem;color:white;">
    <h1 style="margin:0;font-size:2rem;font-weight:800;">Product Comparison</h1>
    <p style="margin:0.4rem 0 0;opacity:.75;">Compare two products side-by-side - price, rating, features, and AI verdict.</p>
</div>
""", unsafe_allow_html=True)

try:
    products_payload = backend_get("/api/v1/products", params={"limit": 100, "offset": 0})
    products = products_payload.get("products", [])
except requests.RequestException as exc:
    st.error(f"Failed to load products: {exc}")
    products = []

product_options = {product["name"]: product["id"] for product in products}
product_names = sorted(product_options.keys())

if "comparison_response" not in st.session_state:
    st.session_state.comparison_response = None
 
# ==================== Product Selection ====================

selected_products = st.multiselect(
    "Select 2 products to compare",
    options=product_names,
    default=[],
    max_selections=2,
    placeholder="Type to search products and pick exactly two",
)

if ui.button("Compare Products", key="cmp_btn", variant="default"):
    if len(selected_products) != 2:
        st.warning("Please select exactly two products.")
    else:
        product1, product2 = selected_products
        try:
            with st.spinner("Comparing products..."):
                st.session_state.comparison_response = backend_post(
                    "/api/v1/comparisons",
                    {"product_1_id": product_options[product1], "product_2_id": product_options[product2]},
                    timeout=90,
                )
        except requests.RequestException as exc:
            st.error(f"Comparison request failed: {exc}")
            st.session_state.comparison_response = None
 
st.divider()
 
# ==================== Product Overview ====================
 
response = st.session_state.comparison_response


def _clean_summary_text(summary: str) -> str:
    text = (summary or "").strip()
    if not text:
        return "Comparison completed."
    text = text.replace(" - **", "\n- **")
    text = re.sub(r"\s{2,}", " ", text)
    return text

if response:
    p1 = response.get("product_1", {})
    p2 = response.get("product_2", {})
    winner = response.get("winner", "")

    col1, col2 = st.columns(2)
    for col, prod, label in [(col1, p1, "Product 1"), (col2, p2, "Product 2")]:
        is_winner = prod.get("name") == winner
        icon_html = get_product_icon_html(prod, height=200)
        with col:
            with st.container(border=True):
                st.markdown(icon_html, unsafe_allow_html=True)
                if is_winner:
                    st.markdown(
                        "<div style='display:inline-block;background:#4f46e5;color:white;font-size:0.72rem;font-weight:700;padding:3px 12px;border-radius:20px;margin:0.7rem 0 0.4rem;letter-spacing:0.06em;'>WINNER</div>",
                        unsafe_allow_html=True,
                    )
                st.markdown(
                    f"<div style='font-size:1.9rem;font-weight:800;color:#0f172a;line-height:1.15;margin-bottom:0.2rem;'>{prod.get('name', label)}</div>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f"<div style='font-size:0.9rem;color:#64748b;margin-bottom:0.75rem;'>{prod.get('brand', '')} | {prod.get('category', '')}</div>",
                    unsafe_allow_html=True,
                )
                k1, k2, k3 = st.columns(3)
                with k1:
                    st.metric("Price", f"Rs {float(prod.get('price', 0)):,.0f}")
                with k2:
                    st.metric("Rating", str(prod.get("rating", "-")))
                with k3:
                    st.metric("Reviews", f"{prod.get('review_count', 0):,}")

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f"**Winner: {winner}**")
        st.markdown(_clean_summary_text(response.get("summary", "")))
else:
    st.info("Select two products above and click Compare to see the AI analysis.")
 
st.divider()
 
# ==================== Comparison Table ====================
 
st.subheader("Feature Comparison")

if response:
    rows = response.get("feature_rows", [])
    frame = pd.DataFrame(
        [{"Feature": r.get("feature"), "Product 1": r.get("product_1_value"),
                    "Product 2": r.get("product_2_value"), "Winner": r.get("winner") or "-"}
         for r in rows]
    )
    if not frame.empty:
        ui.table(data=frame, key="cmp_table")
else:
    st.write("No comparison data yet.")
 
st.divider()
