#!/usr/bin/env python3
"""Measure Qwen's prefill (prompt reading) and decode (writing) speed on long prompts.

    python bench_speed_v1.py                          # 1k, 3k and 6k-token prompts, 2 runs each
    python bench_speed_v1.py --sizes 3000 --runs 3
    python bench_speed_v1.py --url http://localhost:8080 --model qwen4

Sends requests straight to llama-swap (no LiteLLM, no retrieval) with thinking off,
and reads llama.cpp's own timings from each response. Prompts are built from your
indexed chunks (real course/textbook text), with a random tag at the start of each
run so the prompt cache can't make later runs look faster. Ask one question first if
Qwen was unloaded, or the first run includes loading the model.
"""
import argparse
import json
import random
import statistics
import time
import urllib.request
from pathlib import Path


def corpus() -> list[str]:
    texts = []
    for f in sorted(Path("index_store").glob("*/chunks.jsonl")):
        with f.open() as fh:
            texts += [json.loads(line)["text"] for line in fh if line.strip()]
    if not texts:  # not run from the project folder: fall back to filler text
        texts = ["The superheterodyne receiver converts every station to a fixed intermediate "
                 "frequency so that most gain and selectivity come from fixed IF stages. " * 4] * 200
    return texts


def build_prompt(texts: list[str], tokens: int, rng: random.Random) -> str:
    target_chars = tokens * 4  # rough: ~4 characters per token for English
    parts, size = [f"[run {rng.getrandbits(48):012x}]"], 0
    while size < target_chars:
        t = rng.choice(texts)
        parts.append(t)
        size += len(t)
    body = "\n\n".join(parts)[:target_chars]
    return f"{body}\n\nIn two sentences, what is the main topic of the text above?"


def call(url: str, model: str, prompt: str, max_tokens: int) -> tuple[dict, float]:
    payload = {"model": model, "messages": [{"role": "user", "content": prompt}],
               "max_tokens": max_tokens, "reasoning_effort": "off", "stream": False}
    req = urllib.request.Request(f"{url}/v1/chat/completions", data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=900) as r:
        data = json.load(r)
    return data, time.time() - t0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default="http://localhost:8080", help="llama-swap address")
    ap.add_argument("--model", default="qwen4", help="model name in llama-swap's config")
    ap.add_argument("--sizes", default="1000,3000,6000", help="prompt sizes in tokens (approx.)")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--max-tokens", type=int, default=128, help="tokens to generate (for decode speed)")
    a = ap.parse_args()

    texts, rng = corpus(), random.Random()
    print(f"{'target':>7} {'prompt':>7} {'prefill tok/s':>14} {'decode tok/s':>13} {'MTP accepted':>13} {'wall':>7}")
    summary: dict[int, list[tuple[float, float]]] = {}
    for size in (int(s) for s in a.sizes.split(",")):
        for _ in range(a.runs):
            data, wall = call(a.url, a.model, build_prompt(texts, size, rng), a.max_tokens)
            t = data.get("timings") or {}
            if not t:
                print("No llama.cpp timings in the response: point --url at llama-swap, not LiteLLM.")
                return
            draft = f"{t.get('draft_n_accepted', 0)}/{t['draft_n']}" if t.get("draft_n") else "-"
            print(f"{size:>7} {t.get('prompt_n', 0):>7} {t.get('prompt_per_second', 0):>14.1f} "
                  f"{t.get('predicted_per_second', 0):>13.1f} {draft:>13} {wall:>6.1f}s", flush=True)
            summary.setdefault(size, []).append((t.get("prompt_per_second", 0), t.get("predicted_per_second", 0)))

    print("\nmedian per size:")
    for size, rows in summary.items():
        print(f"  ~{size:>5} tokens: prefill {statistics.median(r[0] for r in rows):6.1f} tok/s, "
              f"decode {statistics.median(r[1] for r in rows):5.1f} tok/s")


if __name__ == "__main__":
    main()
