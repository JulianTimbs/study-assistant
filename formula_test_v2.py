#!/usr/bin/env python3
"""Compare the current formula setup with Granite Docling V2 on a few pages of a PDF,
before re-ingesting anything.

    python formula_test_v2.py raw_store/library/communications/Fundamentals_of_Communication_Systems_2e.pdf \
        --pages 160-190 2>/dev/null

Runs, on the same pages:
  current                   docling's standard pipeline + Granite-Docling 258M formula
                            enrichment at FORMULA_MARGIN (what ingest uses now)
  granite_docling_v2_500m   Granite Docling V2 500M reading each whole page (VLM pipeline)
  granite_docling_v2_2b     Granite Docling V2 2B, if your docling has that preset

and reports per setup: equations found, broken (equation-number-only, loops, huge),
empty, total time and seconds per page. Each setup's output is also saved as
Markdown in formula_test_out/, so you can open them side by side and check the
equations and the text around them by eye.

  --setups current,granite_docling_v2_500m     choose which to run (comma-separated)
  --show 8                                     equations printed side by side

Run with Qwen unloaded (curl http://localhost:8080/unload), like an ingest. The first
run of each V2 model downloads its weights from Hugging Face.
"""
import argparse
import time
from pathlib import Path

from docling_core.types.doc import FormulaItem

from sa import config
from sa.parse import _converter, clean_latex, formula_looks_broken

DEFAULT_SETUPS = "current,granite_docling_v2_500m,granite_docling_v2_2b"
OUT = Path("formula_test_out")


def _vlm_converter(preset: str):
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import VlmConvertOptions, VlmPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.pipeline.vlm_pipeline import VlmPipeline

    # from_preset picks MLX on Apple silicon when mlx-vlm is installed
    opts = VlmPipelineOptions(vlm_options=VlmConvertOptions.from_preset(preset))
    return DocumentConverter(format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_cls=VlmPipeline, pipeline_options=opts),
    })


def run(name: str, pdf: str, pages: tuple[int, int]) -> dict:
    try:
        conv = _converter(False, True) if name == "current" else _vlm_converter(name)
    except Exception as e:  # unknown preset, missing mlx-vlm, old docling...
        return {"name": name, "error": f"{type(e).__name__}: {e}"}
    t0 = time.time()
    try:
        doc = conv.convert(pdf, page_range=pages).document
    except Exception as e:
        return {"name": name, "error": f"{type(e).__name__}: {e}"}
    seconds = time.time() - t0
    if name == "current":
        _converter.cache_clear()  # free its models before the next setup loads
    formulas = [clean_latex(item.text or "") for item, _ in doc.iterate_items() if isinstance(item, FormulaItem)]
    OUT.mkdir(exist_ok=True)
    md = OUT / f"{name}_p{pages[0]}-{pages[1]}.md"
    md.write_text(doc.export_to_markdown(), encoding="utf-8")
    return {
        "name": name,
        "formulas": formulas,
        "broken": [f for f in formulas if f and formula_looks_broken(f)],
        "empty": sum(1 for f in formulas if not f),
        "seconds": seconds,
        "per_page": seconds / (pages[1] - pages[0] + 1),
        "md": md,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--pages", default="160-190", help="PDF page range, e.g. 160-190 (1-based, inclusive)")
    ap.add_argument("--setups", default=DEFAULT_SETUPS, help="comma-separated: current and/or docling VLM presets")
    ap.add_argument("--show", type=int, default=8, help="equations to print side by side")
    a = ap.parse_args()
    first, last = (int(x) for x in a.pages.split("-"))

    results = []
    for name in [s.strip() for s in a.setups.split(",") if s.strip()]:
        label = f"current (margin {config.FORMULA_MARGIN:.2f})" if name == "current" else name
        print(f"{label}: converting pages {first}-{last}...", flush=True)
        r = run(name, a.pdf, (first, last))
        if "error" in r:
            print(f"  skipped: {r['error'][:200]}", flush=True)
        else:
            print(f"  done in {r['seconds']:.0f}s", flush=True)
        results.append(r)

    ok = [r for r in results if "error" not in r]
    print(f"\n{'setup':<26} {'equations':>10} {'broken':>7} {'empty':>6} {'time':>7} {'s/page':>7}")
    for r in ok:
        print(f"{r['name']:<26} {len(r['formulas']):>10} {len(r['broken']):>7} {r['empty']:>6} "
              f"{r['seconds']:>6.0f}s {r['per_page']:>7.1f}")
    for r in results:
        if "error" in r:
            print(f"{r['name']:<26} skipped ({r['error'][:80]})")

    for r in ok:
        if r["broken"]:
            print(f"\nbroken in {r['name']} (first 3):")
            for f in r["broken"][:3]:
                print(f"  {f[:110]}")

    n = min([a.show] + [len(r["formulas"]) for r in ok]) if ok else 0
    if n:
        print(f"\nfirst {n} equations per setup (the setups may split equations differently,")
        print("so the same number isn't always the same equation; the Markdown files are easier):")
        for i in range(n):
            print(f"\n#{i + 1}")
            for r in ok:
                print(f"  {r['name'][:24]:<24} {r['formulas'][i][:100]}")
    if ok:
        print("\nMarkdown for each setup:")
        for r in ok:
            print(f"  {r['md']}")


if __name__ == "__main__":
    main()
