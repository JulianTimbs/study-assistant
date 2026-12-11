"""HTTP clients for the N100 llama-server endpoints."""
import math

import httpx

from . import config

# llama-server closes idle keep-alive connections after ~5 s; expire ours sooner
# so a pooled connection isn't reused after the server has dropped it.
_client = httpx.Client(
    timeout=httpx.Timeout(120.0, connect=5.0),
    limits=httpx.Limits(keepalive_expiry=2.0),
)


def _post(url: str, payload: dict) -> httpx.Response:
    """POST with one retry on a dropped connection."""
    for attempt in (1, 2):
        try:
            r = _client.post(url, json=payload)
            r.raise_for_status()
            return r
        except (httpx.RemoteProtocolError, httpx.ReadError, httpx.ConnectError):
            if attempt == 2:
                raise


def _normalise(v: list[float]) -> list[float]:
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def embed(texts: list[str], batch: int = 8) -> list[list[float]]:
    """Embed passages. Vectors are L2-normalised, so Chroma's default L2
    distance ranks exactly like cosine similarity."""
    out: list[list[float]] = []
    for i in range(0, len(texts), batch):
        r = _post(f"{config.EMBED_URL}/v1/embeddings", {"input": texts[i : i + batch]})
        data = sorted(r.json()["data"], key=lambda d: d["index"])
        out.extend(_normalise(d["embedding"]) for d in data)
    return out


def embed_query(q: str) -> list[float]:
    return embed([f"Instruct: {config.QUERY_INSTRUCTION}\nQuery: {q}"])[0]


def rerank(query: str, documents: list[str]) -> list[float]:
    """Return one relevance score per document, in the input order."""
    if not documents:
        return []
    r = _post(
        f"{config.RERANK_URL}/v1/rerank",
        {"query": query, "documents": documents, "top_n": len(documents)},
    )
    scores = [0.0] * len(documents)
    for item in r.json()["results"]:
        scores[item["index"]] = float(item["relevance_score"])
    return scores
