#!/usr/bin/env python3
"""Compare equation margins for the formula model on a few pages of a PDF, before
re-ingesting a whole book.

    python formula_test_v1.py raw_store/library/communications/Fundamentals_of_Communication_Systems_2e.pdf \
        --pages 160-190 --margins 0.18,0.10,0.05 2>/dev/null

For each margin it converts those pages with --formulas and reports:
  loops     equations the model started repeating (docling cut them off)
  broken    equations that came out as only an equation number or a loop
  time      seconds for the page range
Then it prints the first --show equations side by side, so you can check a smaller
margin isn't clipping subscripts or superscripts. Pick the margin with the fewest
problems whose equations still look complete, and set FORMULA_MARGIN in .env.
(`2>/dev/null` hides docling's progress lines; the report goes to stdout.)
Run with Qwen unloaded, like an ingest.
"""
import argparse
import logging
import time

from docling_core.types.doc import FormulaItem

from sa.parse import _converter, formula_looks_broken


class _LoopCounter(logging.Handler):
    def __init__(self):
        super().__init__(logging.INFO)
        self.count = 0

    def emit(self, record):
        if "TailRepetitionStopper" in record.getMessage():
            self.count += 1


def run(pdf: str, pages: tuple[int, int], margin: float) -> dict:
    counter = _LoopCounter()
    log = logging.getLogger("docling.models.inference_engines")
    log.addHandler(counter)
    t0 = time.time()
    doc = _converter(False, True, margin).convert(pdf, page_range=pages).document
    seconds = time.time() - t0
    log.removeHandler(counter)
    _converter.cache_clear()  # free this margin's models before loading the next
    formulas = [item.text or "" for item, _ in doc.iterate_items() if isinstance(item, FormulaItem)]
    return {
        "margin": margin,
        "formulas": formulas,
        "loops": counter.count,
        "broken": [f for f in formulas if f and formula_looks_broken(f)],
        "empty": sum(1 for f in formulas if not f),
        "seconds": seconds,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--pages", default="1-20", help="PDF page range, e.g. 160-190 (1-based, inclusive)")
    ap.add_argument("--margins", default="0.18,0.10,0.05", help="comma-separated margins to compare")
    ap.add_argument("--show", type=int, default=8, help="equations to print side by side")
    a = ap.parse_args()
    first, last = (int(x) for x in a.pages.split("-"))
    margins = [float(m) for m in a.margins.split(",")]

    results = []
    for m in margins:
        print(f"margin {m:.2f}: converting pages {first}-{last}...", flush=True)
        results.append(run(a.pdf, (first, last), m))

    print(f"\n{'margin':>7} {'equations':>10} {'loops':>6} {'broken':>7} {'empty':>6} {'time':>7}")
    for r in results:
        print(f"{r['margin']:>7.2f} {len(r['formulas']):>10} {r['loops']:>6} {len(r['broken']):>7} "
              f"{r['empty']:>6} {r['seconds']:>6.0f}s")

    for r in results:
        if r["broken"]:
            print(f"\nbroken at margin {r['margin']:.2f} (first 3):")
            for f in r["broken"][:3]:
                print(f"  {f[:110]}")

    n = min(a.show, *(len(r["formulas"]) for r in results)) if results else 0
    if n:
        print(f"\nfirst {n} equations, per margin (check nothing is clipped):")
        for i in range(n):
            print(f"\n#{i + 1}")
            for r in results:
                print(f"  {r['margin']:.2f}: {r['formulas'][i][:110]}")
    print("\nCounts can differ slightly between margins: layout detection runs once per margin.")


if __name__ == "__main__":
    main()
