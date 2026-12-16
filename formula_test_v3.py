#!/usr/bin/env python3
"""Compare the current formula setup with Granite Docling V2 on PDFs (textbook pages,
slide decks, whole folders of slides), before re-ingesting anything.

    # a few textbook pages
    python formula_test_v3.py raw_store/library/communications/Fundamentals_of_Communication_Systems_2e.pdf \
        --pages 160-190 2>/dev/null
    # one slide deck, every page
    python formula_test_v3.py raw_store/EGB342/week_04/slides/Week4_FM.pdf 2>/dev/null
    # every PDF in a week's folder (or several files/folders), totals at the end
    python formula_test_v3.py raw_store/EGB342/week_04 raw_store/EGB342/week_05 2>/dev/null

Paths can be PDFs or folders (searched for PDFs, including subfolders). Without
--pages each PDF is converted in full; with it, the range is clamped to each file's
length. Other formats (.pptx, .docx) are skipped: the V2 models read page images, so
export those to PDF first if you want them in the comparison.

Runs, on the same pages:
  current                   docling's standard pipeline + Granite-Docling 258M formula
                            enrichment at FORMULA_MARGIN (what ingest uses now)
  granite_docling_v2_500m   Granite Docling V2 500M reading each whole page (VLM pipeline)
  granite_docling_v2_2b     Granite Docling V2 2B, if your docling has that preset

and reports per setup: equations found, broken (equation-number-only, loops, huge),
empty, total time and seconds per page. Each setup's output is also saved as
Markdown in formula_test_out/<file>/, so you can open them side by side and check the
equations and the text around them by eye.

  --setups current,granite_docling_v2_500m     choose which to run (comma-separated)
  --show 8                                     equations printed side by side

Run with Qwen unloaded (curl http://localhost:8080/unload), like an ingest. The first
run of each V2 model downloads its weights from Hugging Face.
"""
import argparse
import sys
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


def page_count(pdf: Path) -> int:
    import pypdfium2  # installed with docling

    doc = pypdfium2.PdfDocument(str(pdf))
    try:
        return len(doc)
    finally:
        doc.close()


def find_pdfs(paths: list[str]) -> list[Path]:
    pdfs, skipped = [], []
    for p in map(Path, paths):
        if p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and not f.name.startswith("."):
                    (pdfs if f.suffix.lower() == ".pdf" else skipped).append(f)
        elif p.is_file():
            (pdfs if p.suffix.lower() == ".pdf" else skipped).append(p)
        else:
            sys.exit(f"not found: {p}")
    real_skips = [f for f in skipped if not f.name.endswith((".json", ".txt", ".md", ".yaml"))]
    if real_skips:
        print(f"skipping {len(real_skips)} non-PDF file(s), e.g. {real_skips[0].name}")
    return pdfs


def run(name: str, pdf: Path, pages: tuple[int, int]) -> dict:
    try:
        conv = _converter(False, True) if name == "current" else _vlm_converter(name)
    except Exception as e:  # unknown preset, missing mlx-vlm, old docling...
        return {"name": name, "error": f"{type(e).__name__}: {e}"}
    t0 = time.time()
    try:
        doc = conv.convert(str(pdf), page_range=pages).document
    except Exception as e:
        return {"name": name, "error": f"{type(e).__name__}: {e}"}
    seconds = time.time() - t0
    formulas = [clean_latex(item.text or "") for item, _ in doc.iterate_items() if isinstance(item, FormulaItem)]
    out = OUT / pdf.stem
    out.mkdir(parents=True, exist_ok=True)
    md = out / f"{name}_p{pages[0]}-{pages[1]}.md"
    md.write_text(doc.export_to_markdown(), encoding="utf-8")
    return {
        "name": name,
        "formulas": formulas,
        "broken": [f for f in formulas if f and formula_looks_broken(f)],
        "empty": sum(1 for f in formulas if not f),
        "seconds": seconds,
        "pages": pages[1] - pages[0] + 1,
        "md": md,
    }


def _merge(name: str, parts: list[dict]) -> dict:
    ok = [p for p in parts if "error" not in p]
    if not ok:
        return {"name": name, "error": parts[0]["error"] if parts else "nothing converted"}
    return {
        "name": name,
        "formulas": [f for p in ok for f in p["formulas"]],
        "broken": [f for p in ok for f in p["broken"]],
        "empty": sum(p["empty"] for p in ok),
        "seconds": sum(p["seconds"] for p in ok),
        "pages": sum(p["pages"] for p in ok),
        "md": [p["md"] for p in ok],
        "failed": len(parts) - len(ok),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="PDFs and/or folders of PDFs")
    ap.add_argument("--pages", help="PDF page range, e.g. 160-190 (1-based, inclusive); default: every page")
    ap.add_argument("--setups", default=DEFAULT_SETUPS, help="comma-separated: current and/or docling VLM presets")
    ap.add_argument("--show", type=int, default=8, help="equations to print side by side")
    a = ap.parse_args()

    pdfs = find_pdfs(a.paths)
    if not pdfs:
        sys.exit("no PDFs found")
    jobs = []
    for pdf in pdfs:
        n = page_count(pdf)
        first, last = (int(x) for x in a.pages.split("-")) if a.pages else (1, n)
        first, last = max(1, first), min(last, n)
        if first > last:
            print(f"skipping {pdf.name}: only {n} pages")
            continue
        jobs.append((pdf, (first, last)))
    total_pages = sum(p[1] - p[0] + 1 for _, p in jobs)
    print(f"{len(jobs)} PDF(s), {total_pages} pages")

    setups = [s.strip() for s in a.setups.split(",") if s.strip()]
    results = []
    for name in setups:
        label = f"current (margin {config.FORMULA_MARGIN:.2f})" if name == "current" else name
        print(f"\n{label}:", flush=True)
        parts = []
        for pdf, pages in jobs:
            print(f"  {pdf.name} pages {pages[0]}-{pages[1]}...", end=" ", flush=True)
            r = run(name, pdf, pages)
            if "error" in r:
                print(f"skipped: {r['error'][:160]}", flush=True)
                if not parts:  # first file failed: the setup itself is broken, don't retry per file
                    parts.append(r)
                    break
            else:
                print(f"{len(r['formulas'])} equations, {r['seconds']:.0f}s", flush=True)
            parts.append(r)
        if name == "current":
            _converter.cache_clear()  # free its models before the next setup loads
        results.append(_merge(name, parts))

    ok = [r for r in results if "error" not in r]
    print(f"\n{'setup':<26} {'equations':>10} {'broken':>7} {'empty':>6} {'time':>7} {'s/page':>7}")
    for r in ok:
        failed = f"  ({r['failed']} file(s) failed)" if r["failed"] else ""
        print(f"{r['name']:<26} {len(r['formulas']):>10} {len(r['broken']):>7} {r['empty']:>6} "
              f"{r['seconds']:>6.0f}s {r['seconds'] / r['pages']:>7.1f}{failed}")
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
        print(f"\nMarkdown for each file and setup is in {OUT}/<file name>/")


if __name__ == "__main__":
    main()
