# ==================== Imports ====================
 
import streamlit as st
import streamlit_shadcn_ui as ui

from utils.backend_client import backend_get
 
 
# ==================== Metrics Section ====================
 
def render_metrics():
    st.markdown("## Platform Overview")
    st.caption("Live statistics from the Retail AI catalog and feedback store.")
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    try:
        catalog = backend_get("/api/v1/products", params={"limit": 100, "offset": 0}, timeout=5)
        catalog_products = catalog.get("products", [])
        product_count = str(catalog.get("total", 0))
        if catalog_products:
            avg_rating_value = sum(float(p.get("rating", 0)) for p in catalog_products) / len(catalog_products)
            avg_rating = f"{avg_rating_value:.1f}"
        else:
            avg_rating = "-"
        product_desc = "Live catalog"
    except Exception:
        product_count, product_desc, avg_rating = "-", "Backend offline", "-"

    try:
        fb = backend_get("/api/v1/feedback/summary", timeout=5)
        total_feedback = int(fb.get("total", 0))
        helpful_feedback = int(fb.get("helpful", 0))
        fb_label = str(total_feedback)
        accuracy = f"{(helpful_feedback / total_feedback * 100):.0f}%" if total_feedback > 0 else "-"
        fb_desc = "User interactions"
    except Exception:
        fb_label, fb_desc, accuracy = "-", "", "-"

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        ui.metric_card("Products", product_count, description=product_desc, key="mc_products")
    with col2:
        ui.metric_card("AI Interactions", fb_label, description=fb_desc, key="mc_feedback")
    with col3:
        ui.metric_card("Average Catalog Rating", avg_rating, description="Across all categories", key="mc_rating")
    with col4:
        ui.metric_card("Helpful Feedback Rate", accuracy, description="Based on user feedback", key="mc_accuracy")

    st.divider()
 