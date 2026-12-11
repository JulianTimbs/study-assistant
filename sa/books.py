"""Titles and authors for the textbook library, from raw_store/library/books.yaml:

    Fundamentals_of_Communication_Systems_2e.pdf:
      title: Fundamentals of Communication Systems
      authors: [John G. Proakis, Masoud Salehi]
      edition: 2nd
      year: 2014

Used in citations and in the excerpt labels the model sees, e.g.
"library · Proakis & Salehi (2014), Fundamentals of Communication Systems, 2nd ed., p.161".
Read fresh whenever the file changes, so edits need no re-ingest or restart.
"""
from pathlib import Path

import yaml

from . import config

_cache: dict = {"mtime": None, "books": {}}


def _path() -> Path:
    return config.RAW_STORE / config.LIBRARY / "books.yaml"


def _books() -> dict:
    p = _path()
    mtime = p.stat().st_mtime if p.exists() else None
    if mtime != _cache["mtime"]:
        data = yaml.safe_load(p.read_text()) if p.exists() else None
        _cache.update(mtime=mtime, books={str(k).lower(): v for k, v in (data or {}).items() if isinstance(v, dict)})
    return _cache["books"]


def _surnames(authors) -> str:
    if isinstance(authors, str):
        authors = [a.strip() for a in authors.replace(" and ", ",").split(",") if a.strip()]
    names = [a.split()[-1] for a in authors or []]
    if not names:
        return ""
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} & {names[1]}"
    return f"{names[0]} et al."


def label(source: str) -> str | None:
    """'communications/Fundamentals_of_Communication_Systems_2e.pdf' ->
    'Proakis & Salehi (2014), Fundamentals of Communication Systems, 2nd ed.' or None."""
    book = _books().get(Path(source).name.lower())
    if not book:
        return None
    who = _surnames(book.get("authors"))
    year = f" ({book['year']})" if book.get("year") else ""
    title = book.get("title") or Path(source).stem.replace("_", " ")
    ed = f", {book['edition']} ed." if book.get("edition") else ""
    return f"{who}{year}, {title}{ed}" if who else f"{title}{ed}"
