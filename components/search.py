# ==================== Imports ====================

import requests
import streamlit as st
import streamlit_shadcn_ui as ui

from utils.backend_client import backend_get
from utils.product_icon import get_product_icon_html


PRICE_FILTERS = {
    "All Prices": (None, None),
    "Rs 0 - Rs 5,000": (0, 5000),
    "Rs 5,000 - Rs 20,000": (5000, 20000),
    "Rs 20,000 - Rs 50,000": (20000, 50000),
    "Rs 50,000+": (50000, None),
}

RATING_FILTERS = {
    "All Ratings": None,
    "3 and above": 3.0,
    "4 and above": 4.0,
    "4.5 and above": 4.5,
    "5": 5.0,
}

_FALLBACK_CATEGORIES = ["All Categories", "Electronics", "Fashion", "Home & Kitchen", "Sports", "Beauty"]


def _initialize_search_state() -> None:
    if "home_search_results" not in st.session_state:
        st.session_state.home_search_results = None
    if "home_search_offset" not in st.session_state:
        st.session_state.home_search_offset = 0
    if "home_search_has_more" not in st.session_state:
        st.session_state.home_search_has_more = False
    if "home_search_last_params" not in st.session_state:
        st.session_state.home_search_last_params = None
    if "home_categories" not in st.session_state:
        try:
            data = backend_get("/api/v1/products/meta/categories", timeout=5)
            st.session_state.home_categories = ["All Categories"] + sorted(data.get("categories", []))
        except Exception:
            st.session_state.home_categories = _FALLBACK_CATEGORIES
    if "home_trending_loaded" not in st.session_state:
        st.session_state.home_trending_loaded = False
        _load_trending()


def _load_trending() -> None:
    params = {"limit": 6, "offset": 0}
    try:
        payload = backend_get("/api/v1/products", params=params, timeout=10)
        st.session_state.home_search_results = payload
        products = payload.get("products", [])
        st.session_state.home_search_offset = len(products)
        st.session_state.home_search_has_more = payload.get("total", 0) > len(products)
        st.session_state.home_search_last_params = {
            "query": None,
            "category": None,
            "min_rating": None,
            "min_price": None,
            "max_price": None,
            "limit": 6,
            "offset": 0,
        }
        st.session_state.home_trending_loaded = True
    except Exception:
        st.session_state.home_trending_loaded = True


def _run_search(search: str, category: str, price: str, rating: str) -> None:
    min_price, max_price = PRICE_FILTERS[price]
    min_rating = RATING_FILTERS[rating]

    params = {
        "query": search.strip() or None,
        "category": None if category == "All Categories" else category,
        "min_rating": min_rating,
        "min_price": min_price,
        "max_price": max_price,
        "limit": 6,
        "offset": 0,
    }

    try:
        with st.spinner("Searching products..."):
            payload = backend_get("/api/v1/products", params=params, timeout=20)
        st.session_state.home_search_results = payload
        products = payload.get("products", [])
        st.session_state.home_search_offset = len(products)
        st.session_state.home_search_has_more = payload.get("total", 0) > len(products)
        st.session_state.home_search_last_params = dict(params)
    except requests.RequestException as exc:
        st.session_state.home_search_results = None
        st.error(f"Search request failed: {exc}")


def _load_more_search_results() -> None:
    payload = st.session_state.home_search_results
    last_params = st.session_state.home_search_last_params
    if not payload or not last_params:
        return

    next_params = dict(last_params)
    next_params["offset"] = st.session_state.home_search_offset

    try:
        with st.spinner("Loading more products..."):
            next_payload = backend_get("/api/v1/products", params=next_params, timeout=20)

        current_products = payload.get("products", [])
        new_products = next_payload.get("products", [])
        merged_products = current_products + new_products

        st.session_state.home_search_results = {
            **next_payload,
            "products": merged_products,
        }
        st.session_state.home_search_offset = len(merged_products)
        st.session_state.home_search_has_more = next_payload.get("total", 0) > len(merged_products)
    except requests.RequestException as exc:
        st.error(f"Could not load more products: {exc}")


def _availability_badge(availability: str) -> str:
    if availability and availability.lower() == "in stock":
        return "In Stock"
    if availability and availability.lower() == "out of stock":
        return "Out of Stock"
    return availability or "Unknown"


def _as_list(value) -> list[str]:
    if isinstance(value, list):
        return value
    if isinstance(value, str) and value.strip():
        # space-separated string from API compact serialization
        return [v.strip() for v in value.split(" ") if v.strip()]
    return []


def _render_search_results(label: str = "Search Results") -> None:
    payload = st.session_state.home_search_results
    if not payload:
        return

    products = payload.get("products", [])
    total = payload.get("total", 0)
    filters = payload.get("filters", {})
    is_trending = not filters.get("query") and not filters.get("category")

    if is_trending:
        st.markdown(
            f"### Trending Products &nbsp;"
            f"<span style='font-size:0.85em;color:#64748b;font-weight:400;'>({total} in catalog)</span>",
            unsafe_allow_html=True,
        )
    else:
        ui.alert(
            title=f"Found {total} product(s)",
            description="Showing top matches for your search criteria.",
            key="search_alert",
        )

    if not products:
        st.info("No products match your search criteria. Try adjusting the filters.")
        return

    columns = st.columns(3)
    for index, product in enumerate(products):
        col = columns[index % 3]
        features = _as_list(product.get("features", []))
        tags = _as_list(product.get("tags", []))
        avail = product.get("availability", "")
        avail_variant = "default" if "stock" in avail.lower() and "out" not in avail.lower() else "destructive"

        with col:
            icon_html = get_product_icon_html(product, height=180)
            st.markdown(f"""
            <div style="background:white; border:1px solid #e2e8f0; border-radius:14px;
                        overflow:hidden; margin-bottom:1rem;
                        box-shadow:0 1px 3px rgba(0,0,0,0.06);
                        transition:box-shadow 0.2s;">
                {icon_html}
                <div style="padding:1rem 1rem 0.75rem;">
                    <div style="font-weight:700; font-size:1rem; color:#0f172a; margin-bottom:2px;">
                        {product.get('name','Product')}
                    </div>
                    <div style="font-size:0.8rem; color:#64748b; margin-bottom:0.6rem;">
                        {product.get('brand','')} | {product.get('category','')}
                    </div>
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
                        <span style="font-size:1.1rem; font-weight:700; color:#0f172a;">
                            Rs {float(product.get('price',0)):,.0f}
                        </span>
                        <span style="font-size:0.85rem; color:#f59e0b; font-weight:600;">
                            Rating: {product.get('rating','-')}
                            <span style="color:#94a3b8; font-weight:400;">({product.get('review_count',0):,})</span>
                        </span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            badge_list = [(avail, avail_variant)]
            if tags:
                badge_list += [(t, "secondary") for t in tags[:2]]
            ui.badges(badge_list, key=f"badges_{product.get('id', index)}")

            with st.expander("Details"):
                st.write(product.get("description", "No description available."))
                if features:
                    for feat in features:
                        st.markdown(f"- {feat}")

            if ui.button(
                "Get AI Recommendations",
                key=f"rec_btn_{product.get('id', index)}",
                variant="default",
            ):
                st.session_state.prefill_rec_query = product.get("name", "")
                st.switch_page("pages/Product_Recommendation.py")

    if st.session_state.home_search_has_more:
        if st.button("Load More Products", key="home_load_more", use_container_width=True):
            _load_more_search_results()
            st.rerun()


# ==================== Search Section ====================

def render_search():
    _initialize_search_state()

    st.markdown("## Find Your Perfect Product")
    st.write("Search the product catalog and get instant matches from the backend.")

    search = st.text_input(
        label="",
        key="home_search_query",
        placeholder="Search products (e.g. iPhone, Laptop, Headphones...)",
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        category = st.selectbox(
            "Category",
            st.session_state.home_categories,
            key="home_search_category",
        )

    with col2:
        price = st.selectbox(
            "Price Range",
            list(PRICE_FILTERS.keys()),
            key="home_search_price",
        )

    with col3:
        rating = st.selectbox(
            "Customer Rating",
            list(RATING_FILTERS.keys()),
            key="home_search_rating",
        )

    if st.button("Search Products", use_container_width=True, key="home_search_button"):
        _run_search(search, category, price, rating)

    st.caption("Popular Searches")
    quick1, quick2, quick3, quick4, quick5 = st.columns(5)

    with quick1:
        if st.button("Laptop", key="quick_laptop"):
            st.session_state.home_search_query = "Laptop"
            _run_search("Laptop", category, price, rating)
    with quick2:
        if st.button("Mobile", key="quick_mobile"):
            st.session_state.home_search_query = "Mobile"
            _run_search("Mobile", category, price, rating)
    with quick3:
        if st.button("Smart Watch", key="quick_watch"):
            st.session_state.home_search_query = "Smart Watch"
            _run_search("Smart Watch", category, price, rating)
    with quick4:
        if st.button("Headphones", key="quick_headphones"):
            st.session_state.home_search_query = "Headphones"
            _run_search("Headphones", category, price, rating)
    with quick5:
        if st.button("Shoes", key="quick_shoes"):
            st.session_state.home_search_query = "Shoes"
            _run_search("Shoes", category, price, rating)

    _render_search_results()
    st.divider()