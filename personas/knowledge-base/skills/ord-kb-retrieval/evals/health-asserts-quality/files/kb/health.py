"""Health checks for the retrieval stack — one check per backend stage."""
from __future__ import annotations


def check_reranker() -> bool:
    """True when the re-ranking endpoint answers."""
    from kb.rerank_client import _post
    try:
        _post({"ping": True})
        return True
    except Exception:
        return False


def check_all() -> dict[str, bool]:
    return {"reranker": check_reranker()}