"""Settings, read from .env / environment once at import."""
import os
from pathlib import Path

from dotenv import find_dotenv, load_dotenv

# .env in the directory you run `study` from (or a parent of it)
load_dotenv(find_dotenv(usecwd=True))


def _int(name: str, default: int) -> int:
    return int(os.environ.get(name, default))


EMBED_URL = os.environ.get("EMBED_URL", "http://n100:8081").rstrip("/")
RERANK_URL = os.environ.get("RERANK_URL", "http://n100:8082").rstrip("/")
CHROMA_HOST = os.environ.get("CHROMA_HOST", "n100")
CHROMA_PORT = _int("CHROMA_PORT", 8000)

LITELLM_URL = os.environ.get("LITELLM_URL", "http://n100:4000").rstrip("/")
LITELLM_KEY = os.environ.get("LITELLM_KEY", "")
ANSWER_MODEL = os.environ.get("ANSWER_MODEL", "qwen4-local")
# `study serve`: optional second answer model per unit (e.g. claude-sonnet), offered
# as study-<UNIT>-frontier; an optional key Open WebUI/LiteLLM must send; and how
# many earlier messages of the chat to pass along.
FRONTIER_MODEL = os.environ.get("FRONTIER_MODEL", "")
SERVE_KEY = os.environ.get("SERVE_KEY", "")
SERVE_HISTORY = _int("SERVE_HISTORY", 6)
# Qwen4 thinking level: xhigh, high (the model's default), low, off. Empty = leave
# it to the model / whatever Open WebUI sends. TASK_ is for Open WebUI's background
# jobs (chat titles, tags), which never need thinking.
REASONING_EFFORT = os.environ.get("REASONING_EFFORT", "")
TASK_REASONING_EFFORT = os.environ.get("TASK_REASONING_EFFORT", "off")

RAW_STORE = Path(os.environ.get("RAW_STORE", "./raw_store"))
INDEX_STORE = Path(os.environ.get("INDEX_STORE", "./index_store"))

CANDIDATES = _int("CANDIDATES", 30)  # per source, per retriever, before fusion

# Shared textbook library: raw_store/library/<folder>/<book>.pdf, indexed once
# (`study ingest library`) and searched alongside every unit in general mode.
LIBRARY = "library"


def _places(spec: str) -> dict[str, int]:
    out = {}
    for part in spec.split(","):
        if ":" in part:
            name, n = part.split(":", 1)
            if int(n) > 0:
                out[name.strip()] = int(n)
    return out


# How many results each source gets. Sources: course (slides, tutes, pracs, any
# unit folder except lectures), lectures (lecture_transcripts), textbooks (library).
#   general (`study` / `study ask all`): every unit + the library
#   focused (`study-EGB342` / `study ask EGB342`): one unit, for revision
PLACES_GENERAL = _places(os.environ.get("PLACES_GENERAL", "course:2,lectures:1,textbooks:2"))
PLACES_FOCUSED = _places(os.environ.get("PLACES_FOCUSED", "course:3,lectures:2"))

# How the reranker (bge-m3 on the N100) is used:
#   gate - keep the hybrid-search order; score only the top GATE_TOP results to
#          decide whether the notes cover the question (fast, default)
#   full - score RERANK_POOL results and reorder by score (slow on the N100)
#   off  - no reranker, no coverage check
RERANK_MODE = os.environ.get("RERANK_MODE", "gate").lower()
GATE_TOP = _int("GATE_TOP", 3)
# Coverage thresholds on the best reranker score (calibrated for bge-reranker-v2-m3
# on the EGB342 eval: answerable min -1.23, unanswerable max -1.45).
GATE_REFUSE = float(os.environ.get("GATE_REFUSE", "-1.5"))  # below: not covered
GATE_LOW = float(os.environ.get("GATE_LOW", "0.0"))         # below: low confidence
RERANK_POOL = _int("RERANK_POOL", 20)
# study serve: when even the best excerpt scores below this, the message is treated
# as unrelated to the material (small talk, off-topic): no excerpts, no Sources.
# Real but poorly covered course questions score around -1.5 to -6; keep this well
# below them. Set to -99 to turn it off. Needs RERANK_MODE gate or full.
OFFTOPIC_BELOW = float(os.environ.get("OFFTOPIC_BELOW", "-8.0"))
TOP_K = _int("TOP_K", 5)
CONTEXT_TOKENS = _int("CONTEXT_TOKENS", 2500)
CHUNK_TOKENS = _int("CHUNK_TOKENS", 400)

# Tokenizer used to size chunks. Matching the embedding model keeps chunk
# sizes honest against the server's -ub limit.
CHUNK_TOKENIZER = os.environ.get("CHUNK_TOKENIZER", "Qwen/Qwen3-Embedding-0.6B")

# Qwen3-Embedding is trained with an instruction on the query side only.
QUERY_INSTRUCTION = os.environ.get(
    "QUERY_INSTRUCTION",
    "Given a student's question about engineering course material, "
    "retrieve passages from lecture slides, tutorials and notes that answer it",
)

# Folder types where one page = one idea. Chunks from these are grouped by page
# (slide) before reranking, so a slide split into heading / equation chunks is
# scored and sent to the model as one piece.
PAGE_UNIT_TYPES = {
    t.strip().lower() for t in os.environ.get("PAGE_UNIT_TYPES", "slides").split(",") if t.strip()
}

# docling preset for `--formulas`. granite_docling has an MLX build (fast on
# Apple Silicon with mlx-vlm installed); codeformulav2 is docling's default.
FORMULA_PRESET = os.environ.get("FORMULA_PRESET", "granite_docling")
# Margin around each equation when it's cropped for the formula model, as a fraction
# of its size. docling's default (0.18) can take in the equation number or a
# neighbouring line, which makes the model read the number or loop. Test values
# with formula_test_v1.py before changing it.
FORMULA_MARGIN = float(os.environ.get("FORMULA_MARGIN", "0.10"))  # 0.10 tested best on Proakis

# How PDFs (and images) are parsed at ingest:
#   vlm      - Granite Docling V2 reads each whole page (text, tables, equations and
#              inline maths as LaTeX, in reading order). Default since v17.
#   standard - docling's layout pipeline (the v16 behaviour); `--formulas` adds the
#              Granite-Docling 258M formula model.
# .pptx, .docx, .md and .html always use the standard pipeline: the VLM reads page images.
PARSER = os.environ.get("PARSER", "vlm").lower()
VLM_PRESET = os.environ.get("VLM_PRESET", "granite_docling_v2_500m")
# Files under a folder with one of these names (anywhere in the path) use the bigger
# model, which reads handwriting much better: raw_store/EGB342/week_03/handwritten/...
VLM_PRESET_HANDWRITTEN = os.environ.get("VLM_PRESET_HANDWRITTEN", "granite_docling_v2_2b")
HANDWRITTEN_FOLDERS = {
    f.strip().lower() for f in os.environ.get("HANDWRITTEN_FOLDERS", "handwritten").split(",") if f.strip()
}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg"}  # scans/photos of notes; VLM only

SUPPORTED_SUFFIXES = {".pdf", ".pptx", ".docx", ".md", ".html"} | IMAGE_SUFFIXES

# Lecture recordings: `study transcribe` writes <recording>.transcript.json next
# to each one, and `study ingest` indexes those in time windows.
AUDIO_SUFFIXES = {".mp3", ".m4a", ".wav", ".aac", ".flac", ".mp4"}
WHISPER_MODEL = os.environ.get("WHISPER_MODEL", "mlx-community/whisper-large-v3-turbo")
TRANSCRIPT_WINDOW = _int("TRANSCRIPT_WINDOW", 75)    # seconds of speech per chunk
TRANSCRIPT_OVERLAP = _int("TRANSCRIPT_OVERLAP", 15)  # seconds shared with the next chunk
