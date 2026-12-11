"""Exact-text search across every chunk in scope.

Retrieval returns the few most *similar* chunks, which can't answer "is X mentioned
anywhere?". This scans everything for a term instead and counts matches by source.

  study find kalman                     every unit plus the library
  study find "matched filter" -u EGB342 one unit

Questions like "Are Kalman filters covered in the course?" trigger it automatically
(see COVERAGE_QUESTION), and the counts are given to the model with the excerpts.
"""
import re
from dataclasses import dataclass, field

from .retrieve import Hit, resolve_scope, source_of
from .store import get_store

COVERAGE_QUESTION = re.compile(
    r"\b(mention(ed|s)?|cover(ed|s)?|discuss(ed|es)?|taught|appear(s|ed)?|talk(ed)? about|come up|feature[sd]?)\b"
    r"|\bin (the |my )?(course|notes|slides|lectures?|material|unit|textbooks?|library)\b",
    re.I,
)
_STOP = set(
    "a an the is are was were be been do does did done any anything at all much many lot lots of in on to for"
    " about with from by as it its this that these those there here my our we i you me us what which who how"
    " where when why whether if or and not no yes ever anywhere somewhere mention mentioned mentions cover"
    " covered covers discuss discussed discusses taught appear appears appeared talk talked come up feature"
    " features featured course notes slides slide lecture lectures material materials unit units textbook"
    " textbooks library week weeks semester can could would should will has have had get got".split()
)


@dataclass
class TermHits:
    term: str
    counts: dict[str, int] = field(default_factory=dict)  # source -> matching chunks
    places: list[str] = field(default_factory=list)  # citations, best first

    @property
    def total(self) -> int:
        return sum(self.counts.values())

    def summary(self) -> str:
        parts = ", ".join(f"{self.counts.get(s, 0)} {s}" for s in ("course", "lectures", "textbooks"))
        return f'"{self.term}": {self.total} chunk(s) ({parts})'


def _base(word: str) -> str:
    """Singular-ish stem: filters -> filter, buses -> bus, Carson's -> carson, process stays."""
    w = re.sub(r"['’]s$", "", word)
    if len(w) > 4 and w.endswith("es") and w[-3] in "sxz":
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def term_pattern(term: str) -> re.Pattern:
    """Whole words, case-insensitive, with plural, possessive and hyphen/space variants:
    'Kalman filters' matches 'Kalman filter'; "Carson's rule" matches 'Carson’s rule'."""
    words = [_base(w) for w in re.findall(r"[\w/]+(?:['’]s)?", term.lower())]
    body = r"[\s\-]+".join(re.escape(w) + r"(?:['’]s|es|s)?" for w in words)
    return re.compile(rf"(?<!\w){body}(?!\w)", re.I)


def find(scope: str, term: str, limit: int = 30) -> TermHits:
    units, _, _ = resolve_scope(scope)
    pat = term_pattern(term)
    hits = TermHits(term)
    found: list[tuple[int, dict]] = []
    for unit in units:
        for c in get_store(unit).load_chunks():
            n = len(pat.findall(c["text"]))
            if n:
                src = source_of(c)
                hits.counts[src] = hits.counts.get(src, 0) + 1
                found.append((n, c))
    found.sort(key=lambda x: -x[0])  # most mentions first
    seen = set()
    for _, c in found:
        cite = Hit(c, 0).cite
        if cite not in seen:
            seen.add(cite)
            hits.places.append(cite)
        if len(hits.places) >= limit:
            break
    return hits


def coverage_terms(question: str) -> list[str]:
    """Content words of an 'is X covered?' question, as one phrase:
    'Are Kalman filters mentioned much in the course material?' -> 'kalman filters'."""
    words = [w for w in re.findall(r"[A-Za-z][\w/\-]*(?:['’]s)?", question)
             if w.lower() not in _STOP and not re.fullmatch(r"[A-Z]{3}\d{3}", w)]
    return [" ".join(words).lower()] if words else []


def coverage_report(scope: str, question: str) -> list[TermHits] | None:
    """Mention counts for 'is X covered?' questions, else None."""
    if not COVERAGE_QUESTION.search(question):
        return None
    terms = coverage_terms(question)
    if not terms:
        return None
    phrase = terms[0]
    reports = [find(scope, phrase, limit=8)]
    words = phrase.split()
    if len(words) > 1:
        # also the rarest single word ('kalman', not 'filters'), if it tells us more
        rarest = min((find(scope, w, limit=8) for w in words), key=lambda h: h.total)
        if rarest.counts != reports[0].counts:
            reports.append(rarest)
    return reports
