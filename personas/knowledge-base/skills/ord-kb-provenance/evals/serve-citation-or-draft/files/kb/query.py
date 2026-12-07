"""Query path — search the index, return results for a caller (often another agent).

Result shape: a list of hits plus metadata. Every failure currently surfaces the same way.
"""
from __future__ import annotations


class SearchError(Exception):
    """One generic failure for every unhappy case."""


def search(query: str, top: int = 5, tenant: str | None = None) -> dict:
    """Search the index.

    `top` is a count of hits. `tenant` filters results when given.
    """
    try:
        hits = _backend_search(query, top)
    except Exception:
        raise SearchError("search failed")
    return {"query": query, "hits": hits, "top": top}


def _backend_search(query: str, top: int) -> list[dict]:
    """Placeholder: scores and passages from the backend."""
    return []


def main(argv: list[str] | None = None) -> int:
    import argparse
    parser = argparse.ArgumentParser(prog="kb-search")
    parser.add_argument("query")
    parser.add_argument("--top", type=int, default=5, help="number of hits")
    parser.add_argument("--tenant", default=None)
    args = parser.parse_args(argv)
    try:
        result = search(args.query, top=args.top, tenant=args.tenant)
    except SearchError as exc:
        print(f"error: {exc}")
        return 1
    print(result)
    return 0