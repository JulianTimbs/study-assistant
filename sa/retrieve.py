"""Retrieval by source.

Each source (course material, lecture recordings, textbooks) is searched on its
own, vector + BM25 fused with reciprocal rank fusion, so a big or chatty source
can't crowd another out of the candidates. Each source then fills its places
(see config.PLACES_*), and the results are interleaved: course #1, lectures #1,
textbooks #1, course #2, ... so the context budget trims every source evenly.

Scope:
  "all"     every indexed unit plus the library   (general mode)
  "EGB342"  that unit only                         (focused mode)
"""
import time
from dataclasses import dataclass, field

from . import config, services
from .store import get_store, indexed_units

RRF_K = 60
SOURCES = ("course", "lectures", "textbooks")


def source_of(c: dict) -> str:
    if c["unit"] == config.LIBRARY:
        return "textbooks"
    return "lectures" if c["type"] == "lecture_transcripts" else "course"


@dataclass
class Hit:
    chunk: dict
    fused_rank: int
    score: float | None = None  # reranker score

    @property
    def source(self) -> str:
        return source_of(self.chunk)

    @property
    def cite(self) -> str:
        c = self.chunk
        if c.get("t_end"):  # lecture recording: point at the moment, not a page
            from .parse import _mmss

            where = f"{c['source'].removesuffix('.transcript.json')} @ {_mmss(c['t_start'])}"
        else:
            page = ""
            if c["page_start"]:
                page = f" p.{c['page_start']}" + (f"-{c['page_end']}" if c["page_end"] != c["page_start"] else "")
            where = f"{c['source']}{page}"
            if c["unit"] == config.LIBRARY:  # textbook: authors and title from books.yaml
                from .books import label

                book = label(c["source"])
                if book:
                    where = f"{book},{page}" if page else book
        return f"{c['unit']} · {where}"


@dataclass
class Result:
    query: str
    scope: str = ""
    general: bool = False
    mode: str = "off"
    fused: list[Hit] = field(default_factory=list)  # every candidate, interleaved by source
    hits: list[Hit] = field(default_factory=list)  # what the model gets
    mentions: list | None = None  # exact-text counts for "is X covered?" questions (find.py)
    seconds: float = 0.0

    @property
    def top_score(self) -> float | None:
        """Best reranker score among the results (None if nothing was scored)."""
        scores = [h.score for h in self.fused if h.score is not None]
        return max(scores) if scores else None

    @property
    def coverage(self) -> str | None:
        """'none' (notes don't cover it), 'low' (answer with care), 'ok', or None (not checked)."""
        s = self.top_score
        if s is None:
            return None
        if s < config.GATE_REFUSE:
            return "none"
        if s < config.GATE_LOW:
            return "low"
        return "ok"


import re

# Slides that list topics without explaining any of them. They match almost every
# question, so they're moved below real content unless the question asks for an overview.
OVERVIEW_SLIDE = re.compile(
    r"what did we (learn|cover)|^\W*(lecture |week'?s? |today'?s? )?(outline|overview|agenda|recap|summary)\W*$"
    r"|(outline|overview|summary) of (this|today|the lecture|the week)"
    r"|at the end of (this|today'?s?)\b.{0,30}(lecture|week)"
    r"|you should be able to|learning (outcomes|objectives)|^\W*(table of )?contents\b",
    re.I,
)
OVERVIEW_QUESTION = re.compile(
    r"what did (we|i) (learn|cover|do)|what (was|is|were|are) covered|what does week|week \d+ (cover|about)"
    r"|\b(outline|overview|summary|summarise|summarize|learning outcomes|topics)\b",
    re.I,
)


def is_overview(c: dict) -> bool:
    head = f"{c.get('headings', '')}\n{c['text'][:200]}"
    return any(OVERVIEW_SLIDE.search(line) for line in head.splitlines() if line.strip())


def rrf(*rankings: list[str]) -> list[str]:
    score: dict[str, float] = {}
    for ranking in rankings:
        for rank, cid in enumerate(ranking):
            score[cid] = score.get(cid, 0.0) + 1.0 / (RRF_K + rank + 1)
    return sorted(score, key=score.get, reverse=True)


def resolve_scope(scope: str) -> tuple[list[str], dict[str, int], bool]:
    """-> (units to search, places per source, general?)"""
    if scope.lower() == "all":
        units = indexed_units()
        if not units:
            raise SystemExit("Nothing indexed yet.")
        return units, dict(config.PLACES_GENERAL), True
    return [scope], dict(config.PLACES_FOCUSED), False


def _unit_key(c: dict):
    """Slides are grouped per page; everything else stays one chunk per unit."""
    if c["type"] in config.PAGE_UNIT_TYPES and c["page_start"]:
        return ("page", c["unit"], c["source"], c["page_start"])
    return ("chunk", c["id"])


def _build_units(fused_ids: list[str], lookup: dict, by_key: dict) -> list[dict]:
    """Collapse fused chunk ids into retrieval units ranked by their best member.
    A slide unit contains every chunk on that slide, in document order, even ones
    retrieval didn't find (e.g. the equation half of a split slide)."""
    units, seen = [], set()
    for cid in fused_ids:
        if cid not in lookup:
            continue
        key = _unit_key(lookup[cid])
        if key in seen:
            continue
        seen.add(key)
        members = by_key[key]
        if len(members) == 1:
            units.append(members[0])
            continue
        first = members[0]
        units.append({
            **first,
            "id": "+".join(m["id"] for m in members),
            "member_ids": [m["id"] for m in members],
            "page_end": max(m["page_end"] for m in members),
            "text": "\n\n".join(m["text"] for m in members),
        })
    return units


def _where(source: str, week, max_week, types) -> dict | None:
    clauses = []
    if source == "course":
        clauses.append({"type": {"$ne": "lecture_transcripts"}})
    elif source == "lectures":
        clauses.append({"type": {"$eq": "lecture_transcripts"}})
    if week is not None:
        clauses.append({"week": {"$eq": week}})
    if max_week is not None:
        clauses.append({"week": {"$lte": max_week}})
    if types:
        clauses.append({"type": {"$in": types}})
    if not clauses:
        return None
    return clauses[0] if len(clauses) == 1 else {"$and": clauses}


def _interleave(lists: list[list]) -> list:
    out, i = [], 0
    while any(i < len(lst) for lst in lists):
        out.extend(lst[i] for lst in lists if i < len(lst))
        i += 1
    return out


def retrieve(
    scope: str,
    query: str,
    week: int | None = None,
    max_week: int | None = None,
    types: list[str] | None = None,
    mode: str | None = None,
    places: dict[str, int] | None = None,
) -> Result:
    t0 = time.time()
    mode = (mode or config.RERANK_MODE).lower()
    if mode not in ("gate", "full", "off"):
        raise ValueError(f"RERANK_MODE must be gate, full or off, not {mode!r}")
    units, default_places, general = resolve_scope(scope)
    places = places or default_places
    filtered = week is not None or max_week is not None or bool(types)

    stores = [get_store(u) for u in units]
    lookup: dict[str, dict] = {}
    by_key: dict = {}
    for st in stores:
        for c in st.load_chunks():  # file order == document order within a source
            lookup[c["id"]] = c
            by_key.setdefault(_unit_key(c), []).append(c)

    qvec = services.embed_query(query)
    per_source: dict[str, list[dict]] = {}
    for source in SOURCES:
        if places.get(source, 0) <= 0:
            continue
        rankings = []
        for st in stores:
            is_lib = st.unit == config.LIBRARY
            if (source == "textbooks") != is_lib:
                continue
            # week filters only make sense for unit material, not the library
            wk, mx = (None, None) if is_lib else (week, max_week)
            members = [
                c for c in st.load_chunks()
                if source_of(c) == source
                and (wk is None or c["week"] == wk)
                and (mx is None or c["week"] <= mx)
                and (not types or c["type"] in types)
            ]
            if not members:
                continue
            key = None if filtered else f"{source}"
            rankings.append(st.vector_search(qvec, config.CANDIDATES, _where(source, wk, mx, types)))
            rankings.append(st.bm25_group(query, config.CANDIDATES, members, key))
        if rankings:
            per_source[source] = _build_units(rrf(*rankings), lookup, by_key)

    if "course" in per_source and not OVERVIEW_QUESTION.search(query):
        units_ = per_source["course"]
        per_source["course"] = [u for u in units_ if not is_overview(u)] + [u for u in units_ if is_overview(u)]

    order = [s for s in SOURCES if s in per_source]
    result = Result(query, scope=scope, general=general, mode=mode)
    rank_lists = {s: [Hit(u, i) for i, u in enumerate(per_source[s])] for s in order}

    if mode == "full":  # rerank each source's leading candidates and reorder within it
        for s in order:
            pool = rank_lists[s][: max(places[s] * 3, places[s])]
            if pool:
                for hit, sc in zip(pool, services.rerank(query, [h.chunk["text"] for h in pool])):
                    hit.score = sc
                rank_lists[s] = sorted(pool, key=lambda h: h.score, reverse=True) + rank_lists[s][len(pool):]

    result.fused = _interleave([rank_lists[s] for s in order])
    chosen = _interleave([rank_lists[s][: places[s]] for s in order])

    if mode == "gate" and chosen:  # score the leading results for the coverage check
        scored = chosen[: config.GATE_TOP]
        for hit, sc in zip(scored, services.rerank(query, [h.chunk["text"] for h in scored])):
            hit.score = sc

    budget = config.CONTEXT_TOKENS
    for hit in chosen:
        cost = len(hit.chunk["text"]) // 4  # rough tokens; fine for a budget
        if result.hits and cost > budget:
            continue  # skip this one, a shorter one from another source may still fit
        result.hits.append(hit)
        budget -= cost
    from .find import coverage_report  # local import: find.py imports this module

    result.mentions = coverage_report(scope, query)
    result.seconds = time.time() - t0
    return result
