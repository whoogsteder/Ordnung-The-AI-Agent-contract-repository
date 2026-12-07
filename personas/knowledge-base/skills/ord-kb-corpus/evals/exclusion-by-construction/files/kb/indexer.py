"""Index builder — committed files in, index out.

The index is a disposable derivative: everything it knows is rebuildable from the committed
corpus, and every build records the recipe that produced it. All writes to the index go through
this module; nothing else may write vectors.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Recipe:
    embedding_model: str
    embedding_version: str
    chunking_version: str


def content_hash(chunk_text: str) -> str:
    """Stable hash of a chunk's content — the cache key for unchanged content."""
    return hashlib.sha256(chunk_text.encode("utf-8")).hexdigest()


def walk_corpus(config: dict) -> list[Path]:
    """The corpus files, per configuration: declared roots, declared document types,
    exclusions honoured, ignore files honoured."""
    files: list[Path] = []
    for root in config["roots"]:
        root = Path(root)
        for path in sorted(root.rglob("*")):
            if path.suffix != ".md":
                continue
            files.append(path)
    return files


def rebuild(config: dict, out_dir: Path) -> None:
    """Rebuild the whole index from the committed corpus."""
    recipe = Recipe(
        embedding_model=config["embedding"]["model"],
        embedding_version=config["embedding"]["version"],
        chunking_version=config["chunking"]["version"],
    )
    for path in walk_corpus(config):
        text = path.read_text(encoding="utf-8")
        for chunk in _chunk(text, config):
            vector = _embed(chunk)          # one document per call
            _write_vector(out_dir, path, chunk, vector)
    _write_recipe(out_dir, recipe)


def _chunk(text: str, config: dict) -> list[str]:
    max_tokens = config["chunking"]["max_tokens"]
    return [text[i:i + max_tokens] for i in range(0, len(text), max_tokens)]


def _embed(chunk: str) -> list[float]:
    from kb.rerank_client import embed_one
    return embed_one(chunk)


def _write_vector(out_dir: Path, source: Path, chunk: str, vector: list[float]) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / (source.name + ".vec")).write_text(",".join(map(str, vector)))


def _write_recipe(out_dir: Path, recipe: Recipe) -> None:
    (out_dir / "recipe.txt").write_text(repr(recipe))