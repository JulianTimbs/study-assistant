"""study: command-line entry point.

  study transcribe EGB242           lecture recordings -> .transcript.json (Mac)
  study ingest EGB242               parse + index new/changed files
  study ask EGB242 "question"       show retrieved chunks (focused on one unit)
  study ask all "question"          every unit plus the textbook library
  study ask EGB242 "question" -a    ...and stream an answer via LiteLLM
  study eval eval/EGB242.yaml       score retrieval
  study reindex EGB242              re-embed from cache (new embedding model)
  study stats EGB242                chunk counts by week/type
  study serve                       OpenAI-compatible API for Open WebUI (port 8100)
  study find "kalman filter"        every chunk mentioning a term, with counts by source
"""
import argparse
from collections import Counter
from pathlib import Path


def main() -> None:
    import sys

    sys.stdout.reconfigure(line_buffering=True)  # print as it goes, even through `| tee`
    p = argparse.ArgumentParser(prog="study", description="Local RAG study assistant")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("ingest", help="parse and index a unit")
    s.add_argument("unit")
    s.add_argument("--force", action="store_true", help="re-parse unchanged files too")
    s.add_argument("--ocr", action="store_true", help="OCR scanned PDFs (slow)")
    s.add_argument("--only", help="only files whose path contains this text")
    s.add_argument("--formulas", action="store_true",
                   help="standard parser only: convert equations to LaTeX with the formula model (slower)")
    s.add_argument("--parser", choices=["vlm", "standard"],
                   help="how PDFs are parsed this run (default PARSER in .env, normally vlm)")
    s.add_argument("--preset", help="docling VLM preset for every PDF this run, e.g. granite_docling_v2_2b")

    s = sub.add_parser("transcribe", help="transcribe lecture recordings with mlx-whisper (Mac)")
    s.add_argument("unit")
    s.add_argument("--force", action="store_true", help="redo recordings that already have a transcript")
    s.add_argument("--only", help="only recordings whose path contains this text")

    s = sub.add_parser("ask", help="retrieve (and optionally answer)")
    s.add_argument("unit", help="unit code for focused mode, or 'all' for every unit plus the library")
    s.add_argument("query")
    s.add_argument("-a", "--answer", action="store_true", help="stream an answer from the model")
    s.add_argument("-m", "--model", help="LiteLLM model name (default ANSWER_MODEL)")
    s.add_argument("-w", "--week", type=int, help="only this week")
    s.add_argument("--upto", type=int, help="only weeks up to this one")
    s.add_argument("-t", "--type", action="append", help="only this folder type (repeatable)")
    s.add_argument("--places", help="override places per source, e.g. course:3,lectures:1,textbooks:2")
    s.add_argument("--full", action="store_true", help="print whole chunks, not the first 300 characters")
    s.add_argument("-r", "--reasoning", choices=["xhigh", "high", "low", "off"],
                   help="Qwen4 thinking level for -a (default REASONING_EFFORT, else the model's default)")
    s.add_argument("--rerank-mode", choices=["gate", "full", "off"],
                   help="gate: coverage check on top results (default); full: rerank and reorder; off")
    s.add_argument("--no-rerank", action="store_true", help="same as --rerank-mode off")
    s.add_argument("--force", action="store_true", help="answer even if the coverage check says not covered")
    s.add_argument("-q", "--quiet", action="store_true", help="hide chunk text")

    s = sub.add_parser("eval", help="score retrieval on a question file")
    s.add_argument("file", type=Path)
    s.add_argument("--general", action="store_true",
                   help="search every unit plus the library (general mode) instead of just the file's unit")
    s.add_argument("-v", "--verbose", action="store_true", help="show every question, not just misses")
    s.add_argument("--rerank-mode", choices=["gate", "full", "off"], help="override RERANK_MODE")

    s = sub.add_parser("reindex", help="re-embed cached chunks")
    s.add_argument("unit")

    s = sub.add_parser("find", help="exact-text search for a term across every chunk")
    s.add_argument("term")
    s.add_argument("-u", "--unit", default="all", help="unit code, or 'all' (default: every unit plus the library)")
    s.add_argument("-n", "--limit", type=int, default=30, help="locations to list")

    s = sub.add_parser("serve", help="OpenAI-compatible server for LiteLLM / Open WebUI")
    s.add_argument("--host", default="0.0.0.0")
    s.add_argument("--port", type=int, default=8100)

    s = sub.add_parser("stats", help="what's indexed")
    s.add_argument("unit")

    a = p.parse_args()

    if a.cmd == "ingest":
        from .ingest import ingest

        ingest(a.unit, force=a.force, ocr=a.ocr, only=a.only, formulas=a.formulas, parser=a.parser, preset=a.preset)
    elif a.cmd == "transcribe":
        from .transcribe import transcribe

        transcribe(a.unit, force=a.force, only=a.only)
    elif a.cmd == "reindex":
        from .ingest import reindex

        reindex(a.unit)
    elif a.cmd == "ask":
        from .ask import answer, print_hits
        from .retrieve import retrieve

        mode = "off" if a.no_rerank else a.rerank_mode
        from . import config as cfg

        places = cfg._places(a.places) if a.places else None
        res = retrieve(a.unit, a.query, week=a.week, max_week=a.upto, types=a.type, mode=mode, places=places)
        print_hits(res, show_text=not a.quiet, full=a.full)
        if a.answer and res.hits:
            if res.coverage == "none" and not a.force:
                print("Not answering, since the notes don't seem to cover this. Use --force to answer anyway.")
            else:
                answer(res, a.model, a.reasoning)
    elif a.cmd == "eval":
        from .evaluate import run

        run(a.file, a.verbose, a.rerank_mode, a.general)
    elif a.cmd == "find":
        from .find import find

        hits = find(a.unit, a.term, a.limit)
        print(hits.summary())
        for place in hits.places:
            print(f"  {place}")
        if hits.total > len(hits.places):
            print(f"  ... ({hits.total} chunks in total; -n to list more)")
    elif a.cmd == "serve":
        from .serve import run as serve

        serve(a.host, a.port)
    elif a.cmd == "stats":
        from .store import UnitStore

        chunks = UnitStore(a.unit).load_chunks()
        print(f"{a.unit}: {len(chunks)} chunks from {len({c['source'] for c in chunks})} files")
        for (week, kind), n in sorted(Counter((c["week"], c["type"]) for c in chunks).items()):
            print(f"  week {week:>2}  {kind:<12} {n}")


if __name__ == "__main__":
    main()
