from __future__ import annotations

import html


_CATEGORY_THEME: dict[str, tuple[str, str, str]] = {
    "electronics": ("ELEC", "#0b1220", "#dbeafe"),
    "sports": ("SPRT", "#0f3d2e", "#dcfce7"),
    "home & kitchen": ("HOME", "#3b2f2f", "#fef3c7"),
    "beauty": ("BEAU", "#4a2545", "#fce7f3"),
    "fashion": ("FSHN", "#2a2a72", "#e0e7ff"),
}


def get_product_icon_html(product: dict, height: int = 180) -> str:
    """Return a product icon block to render in place of product images."""
    category = str(product.get("category") or "Product").strip()
    label, bg, fg = _CATEGORY_THEME.get(category.lower(), ("PRD", "#334155", "#e2e8f0"))
    name = html.escape(str(product.get("name") or "Product"))
    category_text = html.escape(category)

    return (
        f"<div style=\"height:{height}px;display:flex;flex-direction:column;align-items:center;justify-content:center;"
        f"background:linear-gradient(135deg,{bg},#111827);color:{fg};\">"
        f"<div style=\"font-size:0.78rem;letter-spacing:0.14em;font-weight:800;opacity:0.95;\">{label}</div>"
        f"<div style=\"margin-top:8px;font-size:0.95rem;font-weight:700;padding:0 10px;text-align:center;line-height:1.3;\">{name}</div>"
        f"<div style=\"margin-top:5px;font-size:0.72rem;opacity:0.82;\">{category_text}</div>"
        "</div>"
    )
