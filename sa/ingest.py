"""Parse new or changed files, embed on the N100, write to Chroma + JSONL."""
import sys
import time

from . import parse, services
from .store import UnitStore, unit_dir


def ingest(unit: str, force: bool = False, ocr: bool = False, only: str | None = None,
           formulas: bool = False, parser: str | None = None, preset: str | None = None) -> None:
    udir = unit_dir(unit)
    if not udir.is_dir():
        sys.exit(f"No folder at {udir}. Put the unit's files there first.")

    store = UnitStore(unit)
    manifest = store.load_manifest()
    chunks = {c["id"]: c for c in store.load_chunks()}
    files = parse.course_files(udir)
    if only:
        files = [f for f in files if only.lower() in f.as_posix().lower()]

    on_disk = {parse.path_metadata(udir, f)["source"] for f in parse.course_files(udir)}
    removed = [s for s in manifest if s not in on_disk]
    for source in removed:
        store.delete_source(source)
        chunks = {k: v for k, v in chunks.items() if v["source"] != source}
        del manifest[source]
        print(f"  removed  {source}")

    done = skipped = failed = 0
    for path in files:
        source = parse.path_metadata(udir, path)["source"]
        digest = parse.source_digest(udir, path)
        if not force and manifest.get(source) == digest:
            skipped += 1
            continue
        t0 = time.time()
        try:
            records = parse.parse_file(unit, udir, path, ocr=ocr, formulas=formulas, parser=parser, preset=preset)
        except Exception as e:  # keep going; one broken PDF shouldn't stop the run
            print(f"  FAILED   {source}: {e}")
            failed += 1
            continue
        t_parse = time.time() - t0
        vectors = services.embed([r["text"] for r in records]) if records else []
        store.delete_source(source)
        if records:
            store.upsert(records, vectors)
        chunks = {k: v for k, v in chunks.items() if v["source"] != source}
        chunks.update({r["id"]: r for r in records})
        manifest[source] = digest
        # save after every file so an interrupted run keeps its progress
        store.save_chunks(list(chunks.values()))
        store.save_manifest(manifest)
        done += 1
        how = "transcript" if path.name.endswith(".transcript.json") else parse.choose_parser(path, parser, preset)
        print(f"  indexed  {source}: {len(records)} chunks [{how}] "
              f"(parse {t_parse:.0f}s, embed {time.time() - t0 - t_parse:.0f}s)")

    if removed and not done:
        store.save_chunks(list(chunks.values()))
        store.save_manifest(manifest)
    print(f"{unit}: {done} indexed, {skipped} unchanged, {failed} failed, {len(chunks)} chunks total")


def reindex(unit: str) -> None:
    """Re-embed everything from the JSONL cache (e.g. after changing embedding model)."""
    store = UnitStore(unit)
    chunks = store.load_chunks()
    if not chunks:
        sys.exit(f"No cached chunks for {unit}. Run `study ingest {unit}` first.")
    store.reset_collection()
    vectors = services.embed([c["text"] for c in chunks])
    store.upsert(chunks, vectors)
    print(f"{unit}: re-embedded {len(chunks)} chunks")
