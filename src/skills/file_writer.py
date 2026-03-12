"""Write output files for the demo."""

from __future__ import annotations

from pathlib import Path


def write_file(path: str, content: str) -> bool:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return True
