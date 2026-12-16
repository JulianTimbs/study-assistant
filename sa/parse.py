"""Turn course files into chunk records with docling.

Expected layout (week and type folders are optional but strongly encouraged):

    raw_store/<UNIT>/week_03/slides/Lecture 3 - Sampling.pdf
    raw_store/<UNIT>/week_03/tutes/Tutorial 3.pdf
    raw_store/<UNIT>/assessment/Assignment 1.pdf
"""
import hashlib
import re
from functools import lru_cache
from pathlib import Path

from . import config

WEEK_RE = re.compile(r"week[_\s-]?(\d{1,2})", re.I)


def path_metadata(unit_dir: Path, path: Path) -> dict:
    rel = path.relative_to(unit_dir)
    week = 0
    for part in rel.parts[:-1]:
        if m := WEEK_RE.search(part):
            week = int(m.group(1))
    folder_type = rel.parts[-2].lower() if len(rel.parts) > 1 else "misc"
    if WEEK_RE.fullmatch(folder_type):
        folder_type = "misc"
    return {"source": rel.as_posix(), "week": week, "type": folder_type}


@lru_cache(maxsize=4)
def _converter(ocr: bool, formulas: bool, margin: float | None = None):
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    opts = PdfPipelineOptions(do_ocr=ocr, do_table_structure=True, do_formula_enrichment=formulas)
    if formulas:
        import logging

        from docling.datamodel.pipeline_options import CodeFormulaVlmOptions

        # docling's default formula model (CodeFormulaV2) has no MLX build, so on a
        # Mac it runs through PyTorch and takes many minutes per deck. Granite-Docling
        # has an MLX build that docling picks automatically when mlx-vlm is installed.
        opts.code_formula_options = CodeFormulaVlmOptions.from_preset(config.FORMULA_PRESET)
        opts.code_formula_options.expansion_factor = config.FORMULA_MARGIN if margin is None else margin
        # show docling's "Selected ... engine" line so you can confirm it's using MLX
        log = logging.getLogger("docling.models.inference_engines")
        if not log.handlers:
            h = logging.StreamHandler()
            h.setFormatter(logging.Formatter("  [docling] %(message)s"))
            log.addHandler(h)
        log.setLevel(logging.INFO)
    return DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)})


@lru_cache(maxsize=2)
def _vlm_converter(preset: str):
    """Granite Docling V2 (or another docling VLM preset) reading whole pages.
    from_preset picks the MLX engine on Apple silicon when mlx-vlm is installed."""
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import VlmConvertOptions, VlmPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.pipeline.vlm_pipeline import VlmPipeline

    opts = VlmPipelineOptions(vlm_options=VlmConvertOptions.from_preset(preset))
    formats = {InputFormat.PDF: PdfFormatOption(pipeline_cls=VlmPipeline, pipeline_options=opts)}
    try:  # photos/scans of notes
        from docling.document_converter import ImageFormatOption

        formats[InputFormat.IMAGE] = ImageFormatOption(pipeline_cls=VlmPipeline, pipeline_options=opts)
    except ImportError:
        pass
    return DocumentConverter(format_options=formats)


def choose_parser(path: Path, parser: str | None = None, preset: str | None = None) -> str:
    """'standard', or the VLM preset this file is parsed with."""
    parser = (parser or config.PARSER).lower()
    suffix = path.suffix.lower()
    if suffix not in {".pdf"} | config.IMAGE_SUFFIXES:
        return "standard"
    if parser == "standard" and suffix == ".pdf":
        return "standard"
    if preset:
        return preset
    handwritten = any(part.lower() in config.HANDWRITTEN_FOLDERS for part in path.parts[:-1])
    return config.VLM_PRESET_HANDWRITTEN if handwritten else config.VLM_PRESET


def _fill_undecoded_formulas(doc) -> int:
    """docling only writes LaTeX for equations when formula enrichment is on.
    Otherwise it keeps the PDF's own text for the equation in `orig` and
    serialises a placeholder. Fall back to that text so the maths is at least
    searchable (symbols may be out of order, but terms like log2 or H(X) survive)."""
    from docling_core.types.doc import FormulaItem

    filled = 0
    for item, _ in doc.iterate_items():
        if isinstance(item, FormulaItem) and not item.text and item.orig:
            item.text = item.orig
            filled += 1
    return filled


# an equation label like (4.2.16), (2.31) or (A.3): a dotted number, digits may be spaced out
_EQ_NUMBER = re.compile(r"\(\s*[A-Z]?\s*\d[\d ]*(?:\.\s*\d[\d ]*)+[a-z]?\s*\)")
_LATEX_SPACING = re.compile(r"\\(quad|qquad|,|;|!|:)|\\text\s*\{[^}]*\}|[{}\s]")


def formula_looks_broken(latex: str) -> bool:
    """The formula model's two failure modes: reading only the equation number
    ('( 4 . 2 . 1 6 )'), and looping (the same piece repeated until it's cut off)."""
    core = _LATEX_SPACING.sub("", latex)
    if not core:
        return True
    if not _EQ_NUMBER.sub("", re.sub(r"\s+", " ", latex)).strip(" ,.\\quad"):
        return True  # nothing but equation number(s)
    if len(_EQ_NUMBER.findall(latex)) >= 2:
        return True  # same or several labels: it read the margin, not the maths
    if re.search(r"(.{3,}?)\1{4,}", core):
        return True  # the same piece 5+ times in a row
    return len(latex) > 1500


# \i is LaTeX's dotless i, which never appears in engineering maths: the formula model
# writes it for a misread \pi (e.g. "2 \i f _ { c } t").
_DOTLESS_I = re.compile(r"\\i(?![A-Za-z])")


def clean_latex(latex: str) -> str:
    return _DOTLESS_I.sub(r"\\pi", latex)


def _repair_formulas(doc) -> int:
    """Fix known misreads, then swap broken LaTeX for the PDF's own text of the
    equation, when there is some."""
    from docling_core.types.doc import FormulaItem

    repaired = 0
    for item, _ in doc.iterate_items():
        if isinstance(item, FormulaItem) and item.text:
            item.text = clean_latex(item.text)
        if isinstance(item, FormulaItem) and item.text and formula_looks_broken(item.text):
            orig = (item.orig or "").strip()
            if orig and orig != item.text and not formula_looks_broken(orig):
                item.text = orig
                repaired += 1
    return repaired


@lru_cache(maxsize=1)
def _chunker():
    from docling_core.transforms.chunker.hybrid_chunker import HybridChunker
    from docling_core.transforms.chunker.tokenizer.huggingface import HuggingFaceTokenizer

    tok = HuggingFaceTokenizer.from_pretrained(config.CHUNK_TOKENIZER, max_tokens=config.CHUNK_TOKENS)
    return HybridChunker(tokenizer=tok, merge_peers=True)


def _pages(chunk) -> list[int]:
    pages = {
        prov.page_no
        for item in chunk.meta.doc_items
        for prov in (getattr(item, "prov", None) or [])
        if getattr(prov, "page_no", None)
    }
    return sorted(pages)


def _mmss(t: float) -> str:
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def load_corrections(unit_dir: Path) -> list[tuple[str, str]]:
    """'wrong => right' lines from raw_store/corrections.txt then
    raw_store/<UNIT>/corrections.txt (a unit entry overrides a global one).
    Matching is case-sensitive and whole-word."""
    pairs: dict[str, str] = {}
    for f in (config.RAW_STORE / "corrections.txt", unit_dir / "corrections.txt"):
        if not f.exists():
            continue
        for line in f.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=>" not in line:
                continue
            wrong, right = (x.strip() for x in line.split("=>", 1))
            if wrong:
                pairs[wrong] = right
    # longest first, so "Q V T" is fixed before a shorter overlapping entry
    return sorted(pairs.items(), key=lambda kv: -len(kv[0]))


def apply_corrections(text: str, pairs: list[tuple[str, str]]) -> str:
    for wrong, right in pairs:
        text = re.sub(rf"(?<!\w){re.escape(wrong)}(?!\w)", right, text)
    return text


def parse_transcript(unit: str, unit_dir: Path, path: Path) -> list[dict]:
    """Overlapping time windows over a Whisper transcript. Each chunk keeps its
    start/end time so citations can point to a moment in the recording."""
    import json

    meta = path_metadata(unit_dir, path)
    segments = json.loads(path.read_text()).get("segments", [])
    if not segments:
        return []
    fixes = load_corrections(unit_dir)
    if fixes:
        segments = [{**s, "text": apply_corrections(s["text"], fixes)} for s in segments]
    window, step = config.TRANSCRIPT_WINDOW, max(1, config.TRANSCRIPT_WINDOW - config.TRANSCRIPT_OVERLAP)
    end_of_audio = segments[-1]["end"]
    records, t, i = [], 0.0, 0
    while t < end_of_audio:
        parts = [s for s in segments if s["end"] > t and s["start"] < t + window]
        if parts:
            text = " ".join(s["text"] for s in parts).strip()
            if len(text) >= 40:
                t0, t1 = parts[0]["start"], parts[-1]["end"]
                cid = hashlib.sha1(f"{unit}|{meta['source']}|{i}".encode()).hexdigest()[:16]
                records.append({
                    "id": cid, "unit": unit, **meta,
                    "page_start": 0, "page_end": 0,
                    "t_start": int(t0), "t_end": int(t1),
                    "headings": f"Lecture recording {_mmss(t0)}-{_mmss(t1)}",
                    "text": text,
                })
                i += 1
        t += step
    return records


def parse_file(unit: str, unit_dir: Path, path: Path, ocr: bool = False, formulas: bool = False,
               parser: str | None = None, preset: str | None = None) -> list[dict]:
    if path.name.endswith(".transcript.json"):
        return parse_transcript(unit, unit_dir, path)
    meta = path_metadata(unit_dir, path)
    used = choose_parser(path, parser, preset)
    if used == "standard":
        doc = _converter(ocr, formulas).convert(str(path)).document
    else:
        doc = _vlm_converter(used).convert(str(path)).document
        formulas = True  # the VLM writes LaTeX: clean it up like formula-model output
    _fill_undecoded_formulas(doc)
    if formulas:
        n = _repair_formulas(doc)
        if n:
            print(f"    repaired {n} broken equation(s) with the PDF's own text")
    chunker = _chunker()
    records = []
    for i, chunk in enumerate(chunker.chunk(dl_doc=doc)):
        text = chunker.contextualize(chunk=chunk).strip()
        if len(text) < 20:  # slide titles with nothing under them
            continue
        pages = _pages(chunk)
        cid = hashlib.sha1(f"{unit}|{meta['source']}|{i}".encode()).hexdigest()[:16]
        records.append(
            {
                "id": cid,
                "unit": unit,
                **meta,
                "page_start": pages[0] if pages else 0,
                "page_end": pages[-1] if pages else 0,
                "headings": " > ".join(chunk.meta.headings or []),
                "parser": used,
                "text": text,
            }
        )
    if records and used != "standard" and path.suffix.lower() == ".pdf" and not any(r["page_start"] for r in records):
        print(f"    warning: {used} gave no page numbers for {path.name}; citations won't show pages")
    return records


def source_digest(unit_dir: Path, path: Path) -> str:
    """What ingest compares to decide if a file changed. Transcripts also depend on
    the corrections files, so editing those re-ingests transcripts automatically."""
    digest = file_hash(path)
    if path.name.endswith(".transcript.json"):
        h = hashlib.sha256(digest.encode())
        for f in (config.RAW_STORE / "corrections.txt", unit_dir / "corrections.txt"):
            if f.exists():
                h.update(f.read_bytes())
        digest = h.hexdigest()
    return digest


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def course_files(unit_dir: Path) -> list[Path]:
    return sorted(
        p
        for p in unit_dir.rglob("*")
        if p.is_file()
        and not p.name.startswith(".")
        and (p.suffix.lower() in config.SUPPORTED_SUFFIXES or p.name.endswith(".transcript.json"))
    )
