#!/usr/bin/env python3
"""Keep only pages FIRST..LAST (1-based, inclusive) of a PDF, in place, after
saving a copy of the original to ~/textbook_originals/ (never overwritten).

    python trim_pdf_v1.py raw_store/library/control/Control_Systems_Engineering_8e.pdf 54 1629
"""
import shutil
import sys
from pathlib import Path

import pypdfium2 as pdfium


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    path, first, last = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    src = pdfium.PdfDocument(str(path))
    n = len(src)
    if not 1 <= first <= last <= n:
        sys.exit(f"{path.name} has {n} pages; asked for {first}-{last}.")

    backup_dir = Path.home() / "textbook_originals"
    backup_dir.mkdir(exist_ok=True)
    backup = backup_dir / path.name
    if not backup.exists():  # keep the very first original, not an already-trimmed copy
        shutil.copy2(path, backup)
        print(f"original saved: {backup}")

    out = pdfium.PdfDocument.new()
    out.import_pages(src, pages=list(range(first - 1, last)))
    src.close()
    tmp = path.with_suffix(".trim.tmp")
    out.save(str(tmp))
    out.close()
    tmp.replace(path)
    print(f"{path.name}: kept pages {first}-{last} of {n} -> {last - first + 1} pages")


if __name__ == "__main__":
    main()
