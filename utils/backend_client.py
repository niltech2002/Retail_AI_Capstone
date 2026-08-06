import os
from pathlib import Path
from typing import Any

import requests

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
except ImportError:
    pass


_DEFAULT_BACKEND_URL = "http://127.0.0.1:8000"
_LOCAL_FALLBACK_BACKEND_URL = "http://127.0.0.1:8001"


def backend_base_url() -> str:
    return os.getenv("RETAIL_AI_BACKEND_URL", _DEFAULT_BACKEND_URL).rstrip("/")


def _backend_candidates() -> list[str]:
    configured = os.getenv("RETAIL_AI_BACKEND_URL")
    primary = backend_base_url()
    candidates: list[str] = [primary]

    # Keep local fallbacks available even when a local URL is explicitly configured.
    # This avoids hard failures when users accidentally set the wrong local port.
    if "127.0.0.1" in primary or "localhost" in primary:
        for fallback in (_DEFAULT_BACKEND_URL, _LOCAL_FALLBACK_BACKEND_URL):
            if fallback not in candidates:
                candidates.append(fallback)

    if not configured and _LOCAL_FALLBACK_BACKEND_URL not in candidates:
        candidates.append(_LOCAL_FALLBACK_BACKEND_URL)

    return candidates


def _friendly_connect_error() -> str:
    candidates = ", ".join(_backend_candidates())
    return (
        "Cannot connect to the backend service. "
        f"Tried: {candidates}. "
        "Start FastAPI with 'cd backend; python -m uvicorn app.main:app --reload' "
        "or set RETAIL_AI_BACKEND_URL to the correct backend URL."
    )


def _friendly_timeout_error(path: str, timeout: int) -> str:
    return (
        f"Backend request timed out after {timeout}s for {path}. "
        "The service is reachable but taking too long. "
        "Please retry or increase request timeout."
    )


def _request_json(method: str, path: str, timeout: int, **kwargs) -> dict[str, Any]:
    last_error: Exception | None = None
    for base_url in _backend_candidates():
        url = f"{base_url}{path}"
        try:
            response = requests.request(method, url, timeout=timeout, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.Timeout as exc:
            # Timeout means backend is reachable but response is slow.
            raise requests.RequestException(_friendly_timeout_error(path, timeout)) from exc
        except requests.ConnectionError as exc:
            last_error = exc
            continue
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else "unknown"
            raise requests.RequestException(
                f"Backend returned HTTP {status} for {path}. Please try again."
            ) from exc
        except requests.RequestException as exc:
            raise requests.RequestException(f"Backend request failed for {path}: {exc}") from exc

    raise requests.RequestException(_friendly_connect_error()) from last_error


def backend_get(path: str, params: dict[str, Any] | None = None, timeout: int = 20) -> dict[str, Any]:
    return _request_json("GET", path, params=params, timeout=timeout)


def backend_post(path: str, payload: dict[str, Any], timeout: int = 20) -> dict[str, Any]:
    return _request_json("POST", path, json=payload, timeout=timeout)