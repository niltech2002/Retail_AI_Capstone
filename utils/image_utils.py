from __future__ import annotations

from urllib.parse import quote, quote_plus


_CATEGORY_STYLES: dict[str, tuple[str, str]] = {
    "electronics": ("0b1220", "f8fafc"),
    "sports": ("0f3d2e", "f0fdf4"),
    "home & kitchen": ("3b2f2f", "fffaf0"),
    "beauty": ("4a2545", "fdf2f8"),
    "fashion": ("2a2a72", "eef2ff"),
}


def _is_generic_placeholder(url: str) -> bool:
    lowered = (url or "").strip().lower()
    return (
        "placehold.co/600x400" in lowered
        or "placehold.co/400x220" in lowered
        or "placehold.co/175x105" in lowered
    )


def _is_non_specific_demo_image(url: str) -> bool:
    lowered = (url or "").strip().lower()
    return (
        "picsum.photos/seed/" in lowered
        or "source.unsplash.com/random" in lowered
    )


def _placeholder_for_product(name: str, category: str, width: int, height: int) -> str:
    bg, fg = _CATEGORY_STYLES.get((category or "").strip().lower(), ("334155", "f8fafc"))
    text = quote_plus(name or category or "Product")
    return f"https://placehold.co/{width}x{height}/{bg}/{fg}?text={text}"


def _svg_fallback_data_url(name: str, category: str, width: int, height: int) -> str:
    bg, fg = _CATEGORY_STYLES.get((category or "").strip().lower(), ("334155", "f8fafc"))
    title = (name or "Product")[:34]
    subtitle = (category or "Retail Catalog")[:30]
    svg = (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}'>"
        f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'>"
        f"<stop offset='0%' stop-color='#{bg}'/><stop offset='100%' stop-color='#1f2937'/></linearGradient></defs>"
        f"<rect width='100%' height='100%' fill='url(#g)'/>"
        f"<text x='50%' y='44%' dominant-baseline='middle' text-anchor='middle' fill='#{fg}' font-family='Arial, sans-serif' font-size='26' font-weight='700'>"
        f"{title}</text>"
        f"<text x='50%' y='63%' dominant-baseline='middle' text-anchor='middle' fill='#{fg}' opacity='0.86' font-family='Arial, sans-serif' font-size='16'>"
        f"{subtitle}</text>"
        "</svg>"
    )
    return f"data:image/svg+xml;utf8,{quote(svg, safe='/:;,+%=?#@()[]{}')}"


def resolve_product_image(product: dict, width: int = 400, height: int = 220) -> str:
    """Return a stable image URL for product cards.

    - Keeps real product URLs when present.
    - Replaces generic placeholders with product-specific placeholders.
    - Falls back safely when image_url is empty.
    """
    url = str(product.get("image_url") or "").strip()
    if url and not _is_generic_placeholder(url) and not _is_non_specific_demo_image(url):
        return url

    name = str(product.get("name") or "Product")
    category = str(product.get("category") or "")
    return _svg_fallback_data_url(name=name, category=category, width=width, height=height)


def resolve_product_image_with_fallback(product: dict, width: int = 400, height: int = 220) -> tuple[str, str]:
    """Return a primary image URL and guaranteed local fallback image URL."""
    name = str(product.get("name") or "Product")
    category = str(product.get("category") or "")
    primary = resolve_product_image(product=product, width=width, height=height)
    fallback = _svg_fallback_data_url(name=name, category=category, width=width, height=height)
    return primary, fallback
