"""Client for the shared embedding / re-ranking backend."""
from __future__ import annotations

import json
import urllib.request

BACKEND_URL = "http://embed.internal:8080"


class BackendError(Exception):
    pass


def _post(payload: dict) -> dict:
    req = urllib.request.Request(
        BACKEND_URL, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def embed_one(chunk: str) -> list[float]:
    """Embed a single chunk. Retries whatever fails, forever."""
    try:
        return _post({"input": chunk})["vector"]
    except Exception:
        return embed_one(chunk)