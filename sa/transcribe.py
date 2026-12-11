"""Transcribe lecture recordings with mlx-whisper (Apple Silicon only).

    raw_store/<UNIT>/week_06/lecture_transcripts/Lecture 6.mp3
 -> raw_store/<UNIT>/week_06/lecture_transcripts/Lecture 6.mp3.transcript.json

`study ingest` then picks up the .transcript.json files like any other course file.
Recordings that already have a transcript are skipped unless --force.
"""
import json
import sys
import time
from pathlib import Path

from . import config
from .store import unit_dir

TRANSCRIPT_SUFFIX = ".transcript.json"


def audio_files(udir: Path) -> list[Path]:
    return sorted(
        p
        for p in udir.rglob("*")
        if p.is_file() and p.suffix.lower() in config.AUDIO_SUFFIXES and not p.name.startswith(".")
    )


def transcript_path(audio: Path) -> Path:
    return audio.with_name(audio.name + TRANSCRIPT_SUFFIX)


PROMPT_TOKENS = 223  # Whisper keeps only the LAST 223 prompt tokens and drops the start


def _terms(f: Path) -> list[str]:
    if not f.exists():
        return []
    text = " ".join(l.strip() for l in f.read_text().splitlines() if l.strip() and not l.lstrip().startswith("#"))
    return [t.strip() for t in text.split(",") if t.strip()]


def vocab_prompt(udir: Path) -> tuple[str | None, list[str]]:
    """Build Whisper's prompt from raw_store/vocab.txt (global) then
    raw_store/<UNIT>/vocab.txt (unit). The unit list goes last because Whisper
    keeps the end of an over-long prompt. Returns (prompt, terms that won't fit)."""
    terms = _terms(config.RAW_STORE / "vocab.txt") + _terms(udir / "vocab.txt")
    seen, unique = set(), []
    for t in terms:  # a term in both files keeps its later (unit) position
        if t.lower() in seen:
            unique = [u for u in unique if u.lower() != t.lower()]
        seen.add(t.lower())
        unique.append(t)
    if not unique:
        return None, []
    count = _token_counter()
    dropped = []
    while unique and count(", ".join(unique)) > PROMPT_TOKENS:
        dropped.append(unique.pop(0))  # drop from the start, as Whisper would
    return ", ".join(unique) or None, dropped


def _token_counter():
    try:
        from mlx_whisper.tokenizer import get_tokenizer

        tok = get_tokenizer(multilingual=True, num_languages=100, language="en", task="transcribe")
        return lambda text: len(tok.encode(" " + text.strip()))
    except Exception:  # not installed yet: rough estimate (jargon averages ~3.5 chars/token)
        return lambda text: int(len(text) / 3.5) + 1


def _clean(segments: list[dict]) -> list[dict]:
    """Drop empty segments and the repeated-line loops Whisper sometimes produces on silence."""
    out: list[dict] = []
    for s in segments:
        text = s["text"].strip()
        if not text:
            continue
        if out and text == out[-1]["text"]:
            continue
        out.append({"start": round(float(s["start"]), 2), "end": round(float(s["end"]), 2), "text": text})
    return out


def _whisper(audio: Path, prompt: str | None) -> dict:
    try:
        import mlx_whisper
    except ImportError:
        sys.exit('mlx-whisper isn\'t installed: run  uv pip install -e ".[transcribe]"  (and  brew install ffmpeg)')
    return mlx_whisper.transcribe(
        str(audio),
        path_or_hf_repo=config.WHISPER_MODEL,
        language="en",
        initial_prompt=prompt,
        # Don't feed earlier text back in: stops one mistake (or a silent stretch)
        # turning into a repeating loop for the rest of the lecture.
        condition_on_previous_text=False,
        # Skip text Whisper "hears" in long silences (needs word timestamps).
        word_timestamps=True,
        hallucination_silence_threshold=2.0,
    )


def transcribe(unit: str, force: bool = False, only: str | None = None) -> None:
    udir = unit_dir(unit)
    if not udir.is_dir():
        sys.exit(f"No folder at {udir}.")
    files = audio_files(udir)
    if only:
        files = [f for f in files if only.lower() in f.as_posix().lower()]
    if not files:
        sys.exit(f"No recordings ({', '.join(sorted(config.AUDIO_SUFFIXES))}) under {udir}.")

    prompt, dropped = vocab_prompt(udir)
    print(f"{len(files)} recording(s); model {config.WHISPER_MODEL}")
    if prompt:
        print(f"vocab prompt: {prompt}")
    else:
        print("no vocab.txt found (raw_store/vocab.txt or raw_store/<UNIT>/vocab.txt)")
    if dropped:
        print(f"WARNING: vocab too long for Whisper's {PROMPT_TOKENS}-token prompt; not used: {', '.join(dropped)}")
    done = skipped = 0
    for audio in files:
        out = transcript_path(audio)
        rel = audio.relative_to(udir).as_posix()
        if out.exists() and not force:
            skipped += 1
            continue
        t0 = time.time()
        result = _whisper(audio, prompt)
        segments = _clean(result.get("segments", []))
        duration = segments[-1]["end"] if segments else 0.0
        tmp = out.with_suffix(".tmp")
        tmp.write_text(json.dumps(
            {"audio": audio.name, "model": config.WHISPER_MODEL, "duration": duration, "segments": segments},
            ensure_ascii=False, indent=1,
        ))
        tmp.replace(out)  # only a finished transcript ever appears under the real name
        took = time.time() - t0
        speed = f", {duration / took:.0f}x realtime" if took > 0 and duration else ""
        print(f"  transcribed  {rel}: {duration / 60:.0f} min of audio in {took / 60:.1f} min{speed}")
        done += 1
    print(f"{unit}: {done} transcribed, {skipped} already done. Next: study ingest {unit}")
