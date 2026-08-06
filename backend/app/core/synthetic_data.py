from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.core.config import settings
from app.seed.mock_catalog import MOCK_PRODUCTS


def _read_json(path: Path, fallback: Any) -> Any:
    if not path.exists():
        return fallback
    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        return fallback
    return json.loads(raw)


@lru_cache(maxsize=1)
def load_product_seed_data() -> list[dict[str, Any]]:
    data = _read_json(Path(settings.data_dir) / "products.json", MOCK_PRODUCTS)
    return data if isinstance(data, list) and data else MOCK_PRODUCTS


@lru_cache(maxsize=1)
def load_faq_documents() -> list[dict[str, Any]]:
    data = _read_json(Path(settings.data_dir) / "faqs.json", [])
    return data if isinstance(data, list) else []


@lru_cache(maxsize=1)
def load_customer_interactions() -> list[dict[str, Any]]:
    data = _read_json(Path(settings.data_dir) / "customer_interactions.json", [])
    return data if isinstance(data, list) else []