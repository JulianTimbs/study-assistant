"""Chroma (on the N100) for vectors, a local JSONL file for BM25 and display.

The JSONL is the source of truth for chunk text; Chroma can be rebuilt from it
with `study reindex` without parsing anything again.
"""
import json
import re
from pathlib import Path

import chromadb
from rank_bm25 import BM25Okapi

from . import config

TOKEN_RE = re.compile(r"[a-z0-9]+(?:[-_][a-z0-9]+)*")


def tokenize(text: str) -> list[str]:
    """Keep hyphenated terms whole (routh-hurwitz) and also add their parts."""
    out = []
    for tok in TOKEN_RE.findall(text.lower()):
        out.append(tok)
        if "-" in tok or "_" in tok:
            out.extend(p for p in re.split(r"[-_]", tok) if p)
    return out


def collection_name(unit: str) -> str:
    return re.sub(r"[^a-z0-9._-]", "-", unit.lower())


class UnitStore:
    def __init__(self, unit: str):
        self.unit = unit
        self.dir = config.INDEX_STORE / unit
        self.dir.mkdir(parents=True, exist_ok=True)
        self.chunks_path = self.dir / "chunks.jsonl"
        self.manifest_path = self.dir / "manifest.json"
        self._client = None
        self._bm25 = None
        self._chunks: list[dict] | None = None
        self._by_id: dict[str, dict] | None = None
        self._group_bm25: dict[str, tuple] = {}

    # ---- Chroma ---------------------------------------------------------
    @property
    def collection(self):
        if self._client is None:
            self._client = chromadb.HttpClient(host=config.CHROMA_HOST, port=config.CHROMA_PORT)
        return self._client.get_or_create_collection(collection_name(self.unit), embedding_function=None)

    def upsert(self, records: list[dict], embeddings: list[list[float]]):
        meta_keys = ("unit", "source", "week", "type", "page_start", "page_end", "t_start", "t_end", "headings")
        col = self.collection
        for i in range(0, len(records), 256):
            part = records[i : i + 256]
            col.upsert(
                ids=[r["id"] for r in part],
                embeddings=embeddings[i : i + 256],
                documents=[r["text"] for r in part],
                metadatas=[{k: r.get(k, 0) for k in meta_keys} for r in part],
            )

    def delete_source(self, source: str):
        self.collection.delete(where={"source": source})

    def vector_search(self, qvec: list[float], n: int, where: dict | None = None) -> list[str]:
        res = self.collection.query(query_embeddings=[qvec], n_results=n, where=where, include=[])
        return res["ids"][0]

    def reset_collection(self):
        if self._client is None:
            self._client = chromadb.HttpClient(host=config.CHROMA_HOST, port=config.CHROMA_PORT)
        try:
            self._client.delete_collection(collection_name(self.unit))
        except Exception:
            pass

    # ---- local chunk cache + BM25 ----------------------------------------
    def load_chunks(self) -> list[dict]:
        if self._chunks is None:
            self._chunks = []
            if self.chunks_path.exists():
                with self.chunks_path.open() as f:
                    self._chunks = [json.loads(line) for line in f if line.strip()]
        return self._chunks

    def save_chunks(self, chunks: list[dict]):
        tmp = self.chunks_path.with_suffix(".tmp")
        with tmp.open("w") as f:
            for c in chunks:
                f.write(json.dumps(c, ensure_ascii=False) + "\n")
        tmp.replace(self.chunks_path)
        self._chunks, self._bm25, self._by_id = chunks, None, None
        self._group_bm25 = {}

    def by_id(self) -> dict[str, dict]:
        if self._by_id is None:
            self._by_id = {c["id"]: c for c in self.load_chunks()}
        return self._by_id

    def bm25_search(self, query: str, n: int, allowed: set[str] | None = None) -> list[str]:
        chunks = self.load_chunks()
        if not chunks:
            return []
        if self._bm25 is None:
            self._bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])
        scores = self._bm25.get_scores(tokenize(query))
        order = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)
        out = []
        for i in order:
            if scores[i] <= 0:
                break
            if allowed is None or chunks[i]["id"] in allowed:
                out.append(chunks[i]["id"])
            if len(out) >= n:
                break
        return out

    def bm25_group(self, query: str, n: int, members: list[dict], key: str | None = None) -> list[str]:
        """BM25 over just one source's chunks (e.g. this unit's lectures), so a big
        source never has to be scanned to answer for a small one. `key` caches the
        index for the life of the process (the server keeps it in memory)."""
        if not members:
            return []
        cached = self._group_bm25.get(key) if key else None
        if cached is None:
            cached = (BM25Okapi([tokenize(c["text"]) for c in members]), [c["id"] for c in members])
            if key:
                self._group_bm25[key] = cached
        bm25, ids = cached
        scores = bm25.get_scores(tokenize(query))
        order = sorted(range(len(ids)), key=lambda i: scores[i], reverse=True)
        return [ids[i] for i in order[:n] if scores[i] > 0]

    # ---- manifest (skip unchanged files) --------------------------------
    def load_manifest(self) -> dict:
        return json.loads(self.manifest_path.read_text()) if self.manifest_path.exists() else {}

    def save_manifest(self, manifest: dict):
        self.manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True))


_STORES: dict[str, "UnitStore"] = {}


def get_store(unit: str) -> "UnitStore":
    """Shared UnitStore per unit, reloaded when chunks.jsonl changes. Lets the
    long-running server keep BM25 and the chunk cache in memory between questions,
    and still pick up a fresh `study ingest` without restarting."""
    path = config.INDEX_STORE / unit / "chunks.jsonl"
    mtime = path.stat().st_mtime if path.exists() else 0.0
    store = _STORES.get(unit)
    if store is None or getattr(store, "_mtime", None) != mtime:
        store = UnitStore(unit)
        store._mtime = mtime
        _STORES[unit] = store
    return store


def indexed_units() -> list[str]:
    if not config.INDEX_STORE.is_dir():
        return []
    return sorted(d.name for d in config.INDEX_STORE.iterdir() if (d / "chunks.jsonl").exists())


def unit_dir(unit: str) -> Path:
    return config.RAW_STORE / unit
