"""Score retrieval against a hand-written question set.

For each answerable question: did a correct slide/page make the top k, before
and after reranking? For unanswerable ones: how high does the reranker still
score the best (wrong) chunk? The gap between the two groups tells you whether
a score threshold can make the assistant say "not in your notes".

Question format:
    - q: What does a zero-order hold do?
      expect: {source: EGB342_Lecture_3, page: 14}      # one location
    - q: ...
      expect:                                            # or any of several
        - {source: EGB342_Oscillators, page: 15}
        - {source: Oscillator_spec_sheet, page: 2}
    - q: ...
      expect: none                                       # not in the notes

`source` matches anywhere in the indexed file path, ignoring case, spaces,
underscores and dashes, so EGB342_Lecture_3 matches "EGB342_Lecture 3.pdf".
`page` is optional (PDF page number).
"""
import re
import statistics
import sys
from pathlib import Path

import yaml

from . import config
from .retrieve import Hit, retrieve
from .store import UnitStore


def _norm(s: str) -> str:
    s = re.sub(r"\.(pdf|pptx|docx|md|html)$", "", str(s).strip(), flags=re.I)
    return re.sub(r"[^a-z0-9]", "", s.lower())


def _expects(expect) -> list[dict]:
    if isinstance(expect, dict):
        return [expect]
    return list(expect)


def _matches(hit: Hit, expects: list[dict], unit: str) -> bool:
    c = hit.chunk
    if c["unit"] != unit:
        return False
    src = _norm(c["source"])
    for e in expects:
        if _norm(e["source"]) not in src:
            continue
        page = e.get("page")
        if page is None or c["page_start"] <= int(page) <= max(c["page_end"], c["page_start"]):
            return True
    return False


def _rank(hits: list[Hit], expects: list[dict], unit: str) -> int | None:
    """Rank within the matching result's own source (results are interleaved by
    source, so a first-place slide can sit at position 3 overall)."""
    for i, h in enumerate(hits):
        if _matches(h, expects, unit):
            return 1 + sum(1 for x in hits[:i] if x.source == h.source)
    return None


def run(path: Path, verbose: bool = False, mode: str | None = None, general: bool = False) -> None:
    from collections import Counter

    mode = (mode or config.RERANK_MODE).lower()
    mix: Counter = Counter()
    spec = yaml.safe_load(path.read_text())
    unit, questions = spec["unit"], spec["questions"]
    scope = "all" if general else unit
    indexed = {_norm(c["source"]) for c in UnitStore(unit).load_chunks()}
    if not indexed:
        sys.exit(f"Nothing indexed for {unit}. Run `study ingest {unit}` first.")

    answerable, unanswerable, skipped, times = [], [], [], []
    coverage_ok, coverage_un = [], []
    for q in questions:
        expect = q.get("expect")
        if expect in (None, "none"):
            res = retrieve(scope, q["q"], mode=mode)
            times.append(res.seconds)
            unanswerable.append((q["q"], res.top_score))
            coverage_un.append(res.coverage)
            continue
        expects = _expects(expect)
        expects = [e for e in expects if any(_norm(e["source"]) in s for s in indexed)]
        if not expects:
            skipped.append(q["q"])
            continue
        res = retrieve(scope, q["q"], mode=mode)
        times.append(res.seconds)
        mix.update(h.source for h in res.hits)
        coverage_ok.append((q["q"], res.coverage))
        k = len(res.hits)
        pre = _rank(res.fused[:k], expects, unit)
        post = _rank(res.hits, expects, unit)
        in_pool = _rank(res.fused, expects, unit)
        answerable.append((q["q"], pre, post, in_pool, res.top_score))
        if verbose or post is None:
            flag = "ok  " if post else "MISS"
            where = f"rank {post}" if post else (
                "not retrieved" if in_pool is None else f"fused #{in_pool}, cut by rerank/budget")
            print(f"{flag} {q['q'][:70]:<70} {where}")
            if post is None and res.hits:
                print(f"      got: {res.hits[0].cite}")

    if skipped:
        print(f"\nSKIPPED {len(skipped)} question(s): their file isn't indexed under {unit} "
              "(check the `source` name or ingest the file)")
        for q in skipped:
            print(f"  - {q[:80]}")

    n = len(answerable)
    if n:
        hit_pre = sum(1 for a in answerable if a[1]) / n
        hit_post = sum(1 for a in answerable if a[2]) / n
        mrr = sum(1 / a[2] for a in answerable if a[2]) / n
        recall = sum(1 for a in answerable if a[3]) / n
        print(f"\n{unit}: {n} answerable questions   ({'general' if general else 'focused'} mode, rerank: {mode})")
        print(f"  sources given to the model per question: "
              + ", ".join(f"{s} {c / n:.1f}" for s, c in sorted(mix.items())))
        print("  (a hit = the expected course location is among them; other sources aren't scored)")
        print(f"  candidate recall (anywhere in fused list): {recall:.0%}")
        if mode == "full":
            print(f"  hit before rerank: {hit_pre:.0%}")
            print(f"  hit after rerank:  {hit_post:.0%}   MRR {mrr:.2f}")
        else:
            print(f"  hit: {hit_post:.0%}   MRR {mrr:.2f}")
    if times:
        print(f"  time per question: mean {statistics.mean(times):.1f}s, max {max(times):.1f}s")

    if unanswerable:
        ok_scores = [a[4] for a in answerable if a[2] and a[4] is not None]
        bad_scores = [s for _, s in unanswerable if s is not None]
        print(f"\n{len(unanswerable)} unanswerable questions (top reranker score)")
        for q, s in unanswerable:
            print(f"  {s:+.2f}  {q[:70]}" if s is not None else f"   n/a  {q[:70]}")
        if ok_scores and bad_scores:
            print(f"\n  answerable top scores:   min {min(ok_scores):+.2f}  median {statistics.median(ok_scores):+.2f}")
            print(f"  unanswerable top scores: max {max(bad_scores):+.2f}  median {statistics.median(bad_scores):+.2f}")
            if max(bad_scores) < min(ok_scores):
                print(f"  clean split: a threshold near {(max(bad_scores) + min(ok_scores)) / 2:+.2f} separates them")
            else:
                over = sum(1 for s in ok_scores if s <= max(bad_scores))
                print(f"  groups overlap: {over} answerable question(s) score at or below the worst unanswerable one")

    if mode != "off" and (coverage_ok or coverage_un):
        wrong_refusals = [q for q, c in coverage_ok if c == "none"]
        low = sum(1 for _, c in coverage_ok if c == "low")
        caught = sum(1 for c in coverage_un if c == "none")
        flagged = sum(1 for c in coverage_un if c == "low")
        print(f"\n  coverage check (refuse < {config.GATE_REFUSE:+.2f}, low confidence < {config.GATE_LOW:+.2f}):")
        print(f"    answerable:   {len(wrong_refusals)} wrongly refused, {low} flagged low confidence")
        print(f"    unanswerable: {caught} of {len(coverage_un)} refused, {flagged} flagged low confidence")
        for q in wrong_refusals:
            print(f"    wrongly refused: {q[:70]}")

    if not n and not unanswerable:
        sys.exit("No questions to score.")
