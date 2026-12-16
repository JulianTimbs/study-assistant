#!/usr/bin/env python3
"""Compare Phonon 2.5 with the current Whisper setup on a lecture recording,
before switching anything.

    # a 10-minute stretch of one lecture (fastest way to compare)
    python transcribe_test_v1.py "raw_store/EGB342/week_04/lecture_transcripts/Week 4 Lecture 2-audio.mp3" --clip 20-30
    # the whole lecture
    python transcribe_test_v1.py "raw_store/EGB342/week_04/lecture_transcripts/Week 4 Lecture 2-audio.mp3"
    # with your own typed transcript of the clip, for a real word error rate
    python transcribe_test_v1.py "...mp3" --clip 20-22 --ref my_typed_20-22.txt

Both models get exactly the same audio. Whisper runs as `study transcribe` does
(same model, vocab prompt and settings); Phonon runs through the `fermion` command.
The report shows, per model:
  time / speed     seconds taken and how many times faster than real time
  vocab terms      how often your vocab.txt terms (QUT, unit jargon) come out spelled
                   right. Whisper gets the vocab as a prompt; Phonon has no prompt,
                   so this is where it's most likely to lose
  fixes needed     how many of your corrections.txt mistakes (wrong => right) appear
                   before correction: fewer = fewer known errors
  WER              only with --ref: word error rate against your typed transcript
and then the places where the two disagree, side by side, so you can listen to a
few and judge which is right. Everything is saved in transcribe_test_out/<recording>/.

Needs: ffmpeg, mlx-whisper (already installed), and
    pip install fermion-research mlx mlx-audio mlx-lm soundfile scipy zstandard
Run with Qwen unloaded (curl http://localhost:8080/unload). Phonon's first run
downloads the model.

If your fermion version uses different options, override the command; {audio} and
{model} are filled in:
    --phonon-cmd "fermion transcribe {model} {audio} --json"
"""
import argparse
import difflib
import json
import re
import shlex
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from sa import config
from sa.parse import apply_corrections, load_corrections
from sa.transcribe import _clean, _whisper, vocab_prompt

OUT = Path("transcribe_test_out")
DEFAULT_CMD = "fermion transcribe {audio} --model {model} --json"


# ---- audio ---------------------------------------------------------------------
def prepare_audio(audio: Path, clip: str | None, tmp: Path) -> tuple[Path, float]:
    """16 kHz mono WAV of the whole recording or the clip, so both models get the same input."""
    wav = tmp / "input.wav"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    if clip:
        start, end = (float(x) for x in clip.split("-"))
        cmd += ["-ss", str(start * 60), "-t", str((end - start) * 60)]
    cmd += ["-i", str(audio), "-ac", "1", "-ar", "16000", str(wav)]
    subprocess.run(cmd, check=True)
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(wav)],
        capture_output=True, text=True, check=True)
    return wav, float(probe.stdout.strip())


# ---- the two models ------------------------------------------------------------
def run_whisper(wav: Path, prompt: str | None) -> dict:
    t0 = time.time()
    result = _whisper(wav, prompt)
    segments = _clean(result.get("segments", []))
    return {"text": " ".join(s["text"] for s in segments), "segments": segments, "seconds": time.time() - t0}


def _phonon_text(out: str) -> tuple[str, list[dict]]:
    """Text and segments from fermion's output, whatever its JSON looks like;
    plain text if it isn't JSON."""
    try:
        data = json.loads(out)
    except json.JSONDecodeError:
        return out.strip(), []
    if isinstance(data, list):
        data = {"segments": data}
    segments = []
    for s in data.get("segments") or data.get("chunks") or []:
        if isinstance(s, dict) and s.get("text", "").strip():
            ts = s.get("timestamp") or [s.get("start", 0), s.get("end", 0)]
            segments.append({"start": round(float(ts[0] or 0), 2), "end": round(float(ts[1] or 0), 2),
                             "text": s["text"].strip()})
    text = data.get("text") or " ".join(s["text"] for s in segments)
    if not text and data.get("words"):
        text = " ".join(str(w.get("word") or w.get("text") or "").strip() for w in data["words"])
    return str(text).strip(), segments


def run_phonon(wav: Path, model: str, cmd_template: str) -> dict:
    cmd = [part.format(audio=str(wav), model=model) for part in shlex.split(cmd_template)]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
    except FileNotFoundError:
        sys.exit(f"`{cmd[0]}` not found: pip install fermion-research (see the top of this file)")
    seconds = time.time() - t0
    if r.returncode != 0:
        sys.exit(f"Phonon failed ({' '.join(cmd)}):\n{r.stderr.strip()[-1500:]}\n"
                 f"Try `fermion transcribe --help` and pass the right form with --phonon-cmd.")
    text, segments = _phonon_text(r.stdout)
    if not text:
        sys.exit(f"Phonon printed no transcript. stderr:\n{r.stderr.strip()[-800:]}")
    return {"text": text, "segments": segments, "seconds": seconds}


# ---- scoring -------------------------------------------------------------------
def words(text: str) -> list[str]:
    """Lowercase words without punctuation, keeping apostrophes and decimals."""
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text.lower())
    return re.findall(r"[a-z0-9]+(?:['.][a-z0-9]+)*", text)


def wer(ref: list[str], hyp: list[str]) -> float:
    prev = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        cur = [i] + [0] * len(hyp)
        for j, h in enumerate(hyp, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (r != h))
        prev = cur
    return prev[-1] / max(1, len(ref))


def term_counts(text: str, terms: list[str]) -> dict[str, int]:
    return {t: len(re.findall(rf"(?<!\w){re.escape(t)}(?!\w)", text, re.I)) for t in terms}


def fixes_needed(text: str, fixes: list[tuple[str, str]]) -> dict[str, int]:
    found = {}
    for wrong, _ in fixes:
        n = len(re.findall(rf"(?<!\w){re.escape(wrong)}(?!\w)", text))
        if n:
            found[wrong] = n
    return found


def disagreements(a: str, b: str, limit: int) -> list[tuple[str, str, str]]:
    """(context before, whisper says, phonon says) where the transcripts differ,
    ignoring case and punctuation."""
    wa, wb = words(a), words(b)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        before = " ".join(wa[max(0, i1 - 6):i1])
        out.append((before, " ".join(wa[i1:i2]) or "∅", " ".join(wb[j1:j2]) or "∅"))
    # longest disagreements first: single-word spelling variants matter less
    out.sort(key=lambda d: -(len(d[1].split()) + len(d[2].split())))
    return out[:limit]


# ---- main ----------------------------------------------------------------------
def unit_dir_for(audio: Path, unit: str | None) -> Path:
    if unit:
        return config.RAW_STORE / unit
    parts = audio.resolve().parts
    if "raw_store" in parts and parts.index("raw_store") + 1 < len(parts) - 1:
        i = parts.index("raw_store")
        return Path(*parts[: i + 2])
    sys.exit("can't tell the unit from the path: pass --unit EGB342")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audio")
    ap.add_argument("--clip", help="minutes START-END, e.g. 20-30 (default: the whole recording)")
    ap.add_argument("--ref", help="your own typed transcript of the same audio, for a real WER")
    ap.add_argument("--unit", help="unit code for vocab/corrections (default: from the path)")
    ap.add_argument("--phonon-model", default="phonon-2.5")
    ap.add_argument("--phonon-cmd", default=DEFAULT_CMD, help=f"command template (default: {DEFAULT_CMD!r})")
    ap.add_argument("--show", type=int, default=25, help="disagreements to print")
    a = ap.parse_args()

    audio = Path(a.audio)
    if not audio.exists():
        sys.exit(f"not found: {audio}")
    udir = unit_dir_for(audio, a.unit)
    prompt, _ = vocab_prompt(udir)
    terms = [t.strip() for t in (prompt or "").split(",") if t.strip()]
    fixes = load_corrections(udir)

    with tempfile.TemporaryDirectory() as tmp:
        wav, duration = prepare_audio(audio, a.clip, Path(tmp))
        span = f"minutes {a.clip}" if a.clip else "whole recording"
        print(f"{audio.name}, {span}: {duration / 60:.1f} min of audio; {len(terms)} vocab terms, "
              f"{len(fixes)} corrections ({udir.name})")
        print(f"whisper ({config.WHISPER_MODEL}, vocab prompt)...", flush=True)
        whisper = run_whisper(wav, prompt)
        print(f"  {whisper['seconds']:.0f}s")
        print(f"{a.phonon_model} (no prompt)...", flush=True)
        phonon = run_phonon(wav, a.phonon_model, a.phonon_cmd)
        print(f"  {phonon['seconds']:.0f}s")

    results = {"whisper": whisper, a.phonon_model: phonon}
    ref = words(Path(a.ref).read_text()) if a.ref else None
    if ref and not a.clip:
        print("note: --ref without --clip compares against the whole recording; WER may take a minute")

    out = OUT / audio.stem / (a.clip or "full")
    out.mkdir(parents=True, exist_ok=True)
    for name, r in results.items():
        (out / f"{name}.txt").write_text(r["text"] + "\n", encoding="utf-8")
        (out / f"{name}.corrected.txt").write_text(apply_corrections(r["text"], fixes) + "\n", encoding="utf-8")
        if r["segments"]:
            (out / f"{name}.transcript.json").write_text(json.dumps(
                {"audio": audio.name, "model": name, "duration": duration, "segments": r["segments"]},
                ensure_ascii=False, indent=1), encoding="utf-8")

    counts = {n: term_counts(r["text"], terms) for n, r in results.items()}
    needed = {n: fixes_needed(r["text"], fixes) for n, r in results.items()}

    print(f"\n{'model':<16} {'time':>6} {'speed':>8} {'words':>7} {'vocab hits':>11} {'fixes needed':>13}"
          + (f" {'WER':>6} {'WER fixed':>9}" if ref else ""))
    for n, r in results.items():
        line = (f"{n:<16} {r['seconds']:>5.0f}s {duration / max(r['seconds'], 0.01):>7.0f}x "
                f"{len(words(r['text'])):>7} {sum(counts[n].values()):>11} {sum(needed[n].values()):>13}")
        if ref:
            line += (f" {wer(ref, words(r['text'])):>6.1%}"
                     f" {wer(ref, words(apply_corrections(r['text'], fixes))):>9.1%}")
        print(line)
    if ref:
        print("WER fixed = after your corrections.txt, i.e. what ingest would index")

    diff_terms = [t for t in terms if counts["whisper"][t] != counts[a.phonon_model][t]]
    if diff_terms:
        print(f"\nvocab terms found a different number of times (whisper / {a.phonon_model}):")
        for t in diff_terms:
            print(f"  {t:<28} {counts['whisper'][t]:>4} / {counts[a.phonon_model][t]}")

    for n, found in needed.items():
        if found:
            print(f"\nknown mistakes in {n} (from corrections.txt): "
                  + ", ".join(f"{w} x{c}" for w, c in sorted(found.items(), key=lambda kv: -kv[1])[:12]))

    agree = 1 - wer(words(whisper["text"]), words(phonon["text"])) if len(words(whisper["text"])) < 20000 else None
    if agree is not None:
        print(f"\nthe two transcripts agree on about {max(agree, 0):.0%} of words (ignoring case and punctuation)")
    diffs = disagreements(whisper["text"], phonon["text"], a.show)
    if diffs:
        print(f"biggest disagreements (…context | whisper | {a.phonon_model}); search the .txt files to find them:")
        for before, w, p in diffs:
            print(f"  …{before[-50:]:>50} | {w[:60]} | {p[:60]}")
    print(f"\nTranscripts (raw and corrected) in {out}/")


if __name__ == "__main__":
    main()
