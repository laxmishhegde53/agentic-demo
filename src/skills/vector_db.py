"""Tiny local 'vector DB' stand-in.

Uses keyword overlap scoring over a JSON document list.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def retrieve(query: str, k: int = 3, memory_path: str = "data/memory.json") -> list[str]:
    p = Path(memory_path)
    data = json.loads(p.read_text(encoding="utf-8"))
    q = _tokenize(query)

    scored: list[tuple[int, str]] = []
    for doc in data.get("documents", []):
        tokens = _tokenize(doc.get("title", "") + " " + doc.get("text", ""))
        score = len(q.intersection(tokens))
        scored.append((score, doc.get("text", "")))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [t for s, t in scored[:k] if t]
