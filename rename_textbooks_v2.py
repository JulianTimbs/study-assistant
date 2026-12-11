#!/usr/bin/env python3
"""Rename textbook PDFs in raw_store/library/ to one format and sort them into
subject folders:

    raw_store/library/<subject>/<Title_Words>_<edition>e.pdf
    e.g. raw_store/library/control/Control_Systems_Engineering_8e.pdf

Run from the project folder. It only prints the plan unless you add --apply:

    python rename_textbooks_v2.py            # show what would change
    python rename_textbooks_v2.py --apply    # do it

Known books are matched by keywords in the current file name; anything else gets a
cleaned-up version of its own name and stays in its folder. Add rows to BOOKS for
new books. Rename BEFORE `study ingest library`: renaming an already-indexed book
makes ingest parse it again under the new name.
"""
import json
import re
import sys
from pathlib import Path

LIBRARY = Path("raw_store/library")

# (keywords that must all appear in the file name, title, default edition, subject folder)
BOOKS = [
    (["art", "electronics"], "Art_of_Electronics", 3, "electronics"),
    (["control", "system", "engineering"], "Control_Systems_Engineering", 8, "control"),
    (["power", "system", "analysis"], "Power_Systems_Analysis", 7, "power"),
    (["fundamentals", "communication"], "Fundamentals_of_Communication_Systems", 2, "communications"),
]

# download-site noise to strip from unknown names
JUNK = r"(z-?lib(\.org)?|libgen(\.\w+)?|pdfdrive(\.com)?|ebook|e-book|pdf|\(\d+\)|\[[^\]]*\])"


def words(name: str) -> str:
    """Lower-case, punctuation to spaces: 'Nise - Control_Systems(8th)' -> 'nise control systems 8th'."""
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def edition(name: str) -> int | None:
    w = words(name)
    m = (re.search(r"\b(\d{1,2})(?:st|nd|rd|th)\b", w)
         or re.search(r"\b(\d{1,2})\s*(?:e|ed|edn|edition)\b", w)
         or re.search(r"\bedition\s*(\d{1,2})\b", w))
    return int(m.group(1)) if m else None


def plan_for(pdf: Path) -> tuple[Path, str]:
    stem, w = pdf.stem, words(pdf.stem)
    for keys, title, default_ed, subject in BOOKS:
        if all(re.search(rf"\b{k}", w) for k in keys):
            ed = edition(stem) or default_ed
            return LIBRARY / subject / f"{title}_{ed}e.pdf", "known book"
    # unknown: clean the existing name, keep its folder
    ed = edition(stem)
    clean = re.sub(JUNK, " ", stem.replace("_", " "), flags=re.I)  # "_" counts as a word char in \b
    clean = re.sub(r"[-_ ]\d$", "", clean.strip())                   # trailing "-2" copy suffixes
    clean = re.sub(r"\b\d{1,2}(st|nd|rd|th)?\s*(e|ed|edn|edition)\b|\b\d{1,2}(st|nd|rd|th)\b", " ", clean, flags=re.I)
    parts = [p for p in re.split(r"[^A-Za-z0-9]+", clean) if p]
    small = {"of", "and", "the", "for", "in", "to", "a", "an", "on"}
    title = "_".join(p if p.isupper() else (p.lower() if i and p.lower() in small else p.capitalize())
                     for i, p in enumerate(parts)) or stem
    return pdf.with_name(f"{title}{f'_{ed}e' if ed else ''}.pdf"), "cleaned name"


def indexed_sources() -> set[str]:
    manifest = Path("index_store/library/manifest.json")
    return set(json.loads(manifest.read_text())) if manifest.exists() else set()


def main() -> None:
    apply = "--apply" in sys.argv
    if not LIBRARY.is_dir():
        sys.exit(f"No {LIBRARY}/ here. Run this from the study-assistant project folder.")
    pdfs = sorted(p for p in LIBRARY.rglob("*.pdf") if not p.name.startswith("."))
    if not pdfs:
        sys.exit(f"No PDFs under {LIBRARY}/.")

    indexed = indexed_sources()
    targets: dict[Path, Path] = {}
    for pdf in pdfs:
        new, why = plan_for(pdf)
        if new == pdf:
            print(f"  ok        {pdf.relative_to(LIBRARY)}")
            continue
        if new in targets.values() or (new.exists() and new != pdf):
            print(f"  CLASH     {pdf.relative_to(LIBRARY)} -> {new.relative_to(LIBRARY)} (already taken, skipped)")
            continue
        targets[pdf] = new
        note = "  [already indexed: will be re-parsed]" if pdf.relative_to(LIBRARY).as_posix() in indexed else ""
        print(f"  rename    {pdf.relative_to(LIBRARY)}\n         -> {new.relative_to(LIBRARY)}   ({why}){note}")

    if not targets:
        print("Nothing to rename.")
        return
    if not apply:
        print(f"\n{len(targets)} file(s) would change. Re-run with --apply to rename them.")
        return
    for old, new in targets.items():
        new.parent.mkdir(parents=True, exist_ok=True)
        old.rename(new)
    for d in sorted({p.parent for p in targets}, key=lambda p: -len(p.parts)):  # tidy emptied folders
        if d != LIBRARY and d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    print(f"\nRenamed {len(targets)} file(s).")


if __name__ == "__main__":
    main()
