#!/usr/bin/env python3
"""Show where a textbook PDF's front matter ends and its back matter begins, so you
can trim the keyword-dense parts (contents, lists of figures, index) before ingest.

    python inspect_textbook_v1.py raw_store/library/power/Power_Systems_Analysis_7e.pdf
    python inspect_textbook_v1.py <pdf> --front 80 --back 200    # look further in

Front: the first pages (default 60), one line each.
Back:  the last pages (default 15% of the book), one line each, with `refs`, the
       number of page-number references. Index pages have dozens; body pages ~0.
Look for: "Table of Contents", "List of Figures", "Preface", "Chapter 1" at the
front, and "Answers", "Index", "Bibliography" at the back. Then trim with
trim_pdf_v1.py.
"""
import re
import sys

import pypdfium2 as pdfium

HEADINGS = re.compile(
    r"^(table of )?contents|^list of (figures|tables)|^preface|^chapter 1\b|^1\s+introduction"
    r"|^glossary|^answers|^solutions|^index\b|^bibliography|^references|^appendix",
    re.I,
)


def line(pdf, i: int) -> tuple[str, int]:
    t = re.sub(r"\s+", " ", pdf[i].get_textpage().get_text_range()).strip()
    return t, len(re.findall(r"\b\d{1,4}n?[,–-]", t))


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    path = args[0]
    front = int(args[args.index("--front") + 1]) if "--front" in args else 60
    pdf = pdfium.PdfDocument(path)
    n = len(pdf)
    back = int(args[args.index("--back") + 1]) if "--back" in args else max(40, n * 15 // 100)

    print(f"{path}: {n} pages\n\nFRONT (pages 1-{min(front, n)})")
    for i in range(min(front, n)):
        t, _ = line(pdf, i)
        mark = "  <--" if HEADINGS.search(t) else ""
        print(f"p.{i + 1:5d}  {t[:85]}{mark}")

    start = max(front, n - back)
    print(f"\nBACK (pages {start + 1}-{n})   refs = page-number references (index pages: 20+)")
    for i in range(start, n):
        t, refs = line(pdf, i)
        mark = "  <--" if HEADINGS.search(t) else ""
        print(f"p.{i + 1:5d} refs {refs:3d}  {t[:75]}{mark}")


if __name__ == "__main__":
    main()
