# study-assistant

Local RAG over your own course material. The Mac parses files (docling) and runs
the answer model (Qwen via LiteLLM). The N100 runs embeddings, reranking and Chroma.

```
raw_store/EGB242/...  --docling-->  chunks  --N100 embed-->  Chroma (N100)
                                       \--> index_store/EGB242/chunks.jsonl (BM25 + cache)

question --> vector top 30 + BM25 top 30 --> RRF fuse --> top 5 --> Qwen
                                                       \--> N100 bge-m3 scores top 3: covered?
```

## Setup (Mac)

```bash
cd study-assistant
uv venv && uv pip install -e .      # or: python -m venv .venv && pip install -e .
cp .env.example .env                # set the N100 address, LiteLLM key and model name
```

The first ingest downloads docling's layout models and the Qwen3-Embedding
tokenizer from Hugging Face, a few hundred MB in total.

## Put a unit in place

```
raw_store/EGB242/week_01/slides/Lecture 1.pdf
raw_store/EGB242/week_01/tutes/Tutorial 1.pdf
raw_store/EGB242/assessment/Assignment 1.pdf
```

- A folder containing `week_NN` sets the week (otherwise 0).
- The folder a file sits in sets its type (`slides`, `tutes`, `labs`...), which you can filter on.
- Handles PDF, PPTX, DOCX, Markdown and HTML, plus lecture recordings via `study transcribe`.

## Commands

```bash
study ingest EGB242                    # parse + index; re-run any time, unchanged files are skipped
study ingest EGB242 --only week_03     # just some files
study ingest EGB242 --ocr --only scan  # scanned PDFs (slow, off by default)
study stats EGB242                     # chunk counts by week and type

study ask EGB242 "what does a ZOH do?"          # show retrieved chunks + scores
study ask EGB242 "routh table" -w 9 -t tutes    # filter by week / type
study ask EGB242 "..." --upto 6                 # only weeks 1-6 (e.g. before the mid-sem)
study ask EGB242 "..." -a                       # also stream an answer from Qwen
study ask EGB242 "..." -a -m claude-sonnet      # ...or any other LiteLLM model

study eval eval/EGB242.yaml            # score retrieval (see below)
study reindex EGB242                   # re-embed from cache after changing embedding model
```

## "Is X covered?" questions and `study find`

Retrieval returns the few most similar chunks, so it can't tell you whether something
is mentioned *anywhere*. Questions like "Are Kalman filters covered in the course?"
also run an exact-text search over every chunk in scope; the counts go to the model
(so it can answer yes/no with confidence) and are shown above the answer:

> 🔎 "kalman filters": 0 chunk(s) (0 course, 0 lectures, 0 textbooks)

The same search from the terminal, with locations:

```bash
study find "kalman filter"          # every unit plus the library
study find "carson's rule" -u EGB342
```

Answers are also told to match their length to the question: a yes/no or factual
question gets one to three sentences with citations; only why/how/explain questions
get a full explanation.

## Thinking level (Qwen4 reasoning_effort)

Qwen4 accepts `reasoning_effort`: `xhigh`, `high` (its default), `low`, `off`.
- `REASONING_EFFORT` in `.env` sets a default for `study serve` and `study ask -a`
  (empty = the model's default). `study ask ... -a -r low` for one question.
- In Open WebUI, presets on top of `study` can set **Reasoning Effort** in Advanced
  Params (e.g. "Study (quick)" = low, "Study (deep)" = high); `study serve` passes it on.
- Open WebUI's background jobs (titles, tags) go out with `TASK_REASONING_EFFORT=off`.

## Textbook authors (books.yaml)

`raw_store/library/books.yaml` maps each textbook PDF to its title, authors, edition
and year. Citations and the labels the model sees then read
`library · Proakis & Salehi (2014), Fundamentals of Communication Systems, 2nd ed., p.161`
instead of a file path, so it can name the right book. Edits apply immediately.

## Request log (study serve)

Each request prints one line in the `study serve` window:

```
14:50:59  study   question  reasoning=low  retrieval 7.9s  first token 12.4s  total 61.0s
14:51:02  study   task      reasoning=off  total 3.1s
```

`reasoning=` is what actually arrived from Open WebUI (`default` = nothing was sent,
so Qwen used its own default), `first token` includes thinking, and `task` lines
are Open WebUI's background jobs (titles, tags).

## Overview slides

"What did we learn today?", "Outline", "At the end of this lecture you should be able
to…" and similar slides list topics without explaining them, so they match almost any
question. In the course results they're moved below real content, unless the question
asks for an overview ("what did we cover in week 4?", "give me an overview of…").

## Sources, places and modes

Results come from three sources, each searched separately so none can crowd out another:

| source | what | where |
|---|---|---|
| course | slides, tutes, pracs, assignments... | `raw_store/<UNIT>/week_NN/<folder>/` |
| lectures | lecture recordings (transcripts) | `raw_store/<UNIT>/week_NN/lecture_transcripts/` |
| textbooks | shared library, used by every unit | `raw_store/library/<folder>/<book>.pdf` |

Each source fills a fixed number of places and the results are interleaved (course #1,
lectures #1, textbooks #1, course #2, ...), so Qwen gets a mix:

- **General** (`study` in Open WebUI, `study ask all "..."`): every unit plus the library,
  `PLACES_GENERAL=course:2,lectures:1,textbooks:2`. Qwen is told to combine the sources,
  keep the course's notation, and say when it adds general knowledge.
- **Focused** (`study-EGB342`, `study ask EGB342 "..."`): one unit, for revision,
  `PLACES_FOCUSED=course:3,lectures:2`, answers only from the excerpts.

```bash
study ingest library                                  # after adding books to raw_store/library/
study ask all "why does FM need more bandwidth?"
study ask EGB342 "..." --places course:4,lectures:1   # one-off override
study ask EGB342 "..." --full                         # print whole chunks
study eval eval/EGB342_hard_v1.yaml --general         # course hits in general mode
```

The evals only score the expected *course* location, so in general mode they show
whether course material still gets through, not whether answers improved: judge that
by trying the same questions in `study` and `study-EGB342`.

## Open WebUI (study serve)

`study serve` is an OpenAI-compatible API on the Mac. Models: `study` (general: every
unit plus the library) and `study-<UNIT>` per unit (focused), each answering with
`ANSWER_MODEL` (local Qwen), plus `-frontier` variants if `FRONTIER_MODEL` is set. Each question runs retrieval, sends the
excerpts plus recent chat history through LiteLLM, streams the answer back with a
**Sources** list, and adds a warning line when coverage is low.

```bash
uv pip install -e ".[serve]"
study serve                # http://0.0.0.0:8100/v1, run it in a tmux window
```

`.env` on the Mac:
```
SERVE_KEY=sk-pick-something        # LiteLLM must send this
FRONTIER_MODEL=claude-sonnet       # optional: your LiteLLM name for a frontier model
ANSWER_MODEL=qwen4-local           # must match your LiteLLM name for Qwen
```

LiteLLM `config.yaml` on the N100 (one entry per model, then restart LiteLLM;
add `study` the same way, with `model: openai/study`):
```yaml
  - model_name: study-EGB342
    litellm_params:
      model: openai/study-EGB342
      api_base: http://<mac-ip>:8100/v1
      api_key: sk-pick-something
```

- Give the Mac a fixed IP (DHCP reservation on the router) so `api_base` doesn't break.
- New units appear in `/v1/models` after their first ingest; add a LiteLLM entry for each.
- A fresh `study ingest` is picked up without restarting the server.
- Open WebUI's background jobs (chat titles, tags, follow-ups) skip retrieval automatically.
- Your Open WebUI system prompt, if any, is kept after the study-assistant rules.
- Short follow-ups ("why?", "explain that more") are searched together with the
  previous question.

## Coverage check ("not in your notes")

The EGB342 eval showed hybrid search alone puts the right slide in the top 5 for
98% of questions, so by default (`RERANK_MODE=gate`) the reranker no longer reorders
anything. bge-m3 scores only the top 3 slides, and the best score decides:

| best score | `study ask` | `study ask -a` |
|---|---|---|
| below `GATE_REFUSE` (-1.5) | "Not covered" | doesn't answer (`--force` to override) |
| below `GATE_LOW` (0.0) | "Low confidence" | answers, told to say so if the slides don't cover it |
| above | normal | normal |

The thresholds were calibrated on the EGB342 eval with bge-reranker-v2-m3. A different
reranker has a different score scale, so re-run the eval before changing models.
Check the effect of any threshold change with `study eval`, which reports wrong
refusals and how many unanswerable questions were caught.

```bash
study ask EGB342 "..." --rerank-mode full    # old behaviour: rerank and reorder
study eval eval/EGB342_v2.yaml --rerank-mode gate
```

## Lecture recordings

Put recordings (MP3, M4A, WAV, MP4…) in the week's `lecture_transcripts/` folder.

**Vocabulary** (helps Whisper spell jargon), comma-separated terms:
- `raw_store/vocab.txt`: global, every unit
- `raw_store/<UNIT>/vocab.txt`: this unit, placed last in the prompt

Whisper only reads the last 223 tokens of its prompt, so the combined list must fit.
`study transcribe` prints the prompt it used and warns about any terms that didn't fit
(those are dropped from the start, so global terms go first).

**Corrections** (fix words Whisper still gets wrong), one `wrong => right` per line,
case-sensitive and whole-word:
- `raw_store/corrections.txt`: global
- `raw_store/<UNIT>/corrections.txt`: this unit (overrides global)

Corrections are applied at ingest, so editing them never needs a re-transcribe; the
next `study ingest` re-indexes the affected transcripts automatically.

```bash
brew install ffmpeg                       # once
uv pip install -e ".[transcribe]"         # once: adds mlx-whisper
study transcribe EGB342                   # Qwen unloaded; skips recordings already done
study ingest EGB342                        # indexes the new .transcript.json files
```

- Whisper large-v3-turbo runs on the Mac's GPU. The first run downloads it (~1.6 GB).
- Each recording gets `<name>.mp3.transcript.json` next to it. Delete it (or use
  `--force`) to redo one.
- Transcripts are indexed in 75 s windows overlapping by 15 s (`TRANSCRIPT_WINDOW`,
  `TRANSCRIPT_OVERLAP`). Citations look like `Lecture 6.mp3 @ 23:40`.
- `study ask EGB342 "..." -t slides` or `-t lecture_transcripts` to search just one.
- Re-run both evals after adding transcripts: chatty transcript chunks can push the
  defining slide out of the top 5.

## Slides are retrieved whole

docling sometimes splits one slide into several chunks (a heading it detects
mid-slide separates the text from its equation). Chunks from `slides/` folders are
grouped by slide at query time: the reranker scores the whole slide and the model
receives the whole slide. Other folders stay chunk-level, since a tutorial or
textbook page can hold several unrelated ideas. Change which folders are grouped
with `PAGE_UNIT_TYPES` in `.env`. No re-ingest needed.

## Equations

By default, display equations are indexed using the PDF's own text for them. Terms
and symbols are searchable, but the order can be jumbled (fractions and sums come
out flattened). `--formulas` runs a formula model to produce proper LaTeX, which the answer
model reads far better, but it adds a model pass per equation. On a Mac it needs
the MLX engine, or it falls back to PyTorch on the CPU and takes 10+ minutes per deck:

```bash
uv pip install -e ".[formulas]"     # adds mlx-vlm
```

The run prints `[docling] Selected MLX engine ...` when it's set up right. If it
says Transformers instead, mlx-vlm isn't installed (or doesn't support your Python
version; `uv venv --python 3.13` and reinstall). Time it on one maths-heavy deck
before running it over everything:

```bash
study ingest EGB342 --formulas --force --only Lecture_4
```

**Broken equations.** The formula model sometimes reads only the equation number
(`( 4 . 2 . 1 6 )`) or starts looping. Those are detected after conversion and
replaced with the PDF's own text for the equation (the ingest line says how many).
The cause is usually the crop margin: docling takes 18% extra around each equation,
which can include the equation number. Compare margins on a few pages first:

```bash
python formula_test_v1.py raw_store/library/communications/<book>.pdf \
    --pages 160-190 --margins 0.18,0.10,0.05 2>/dev/null
```

Then set `FORMULA_MARGIN` in `.env` to the one with the fewest loops/broken
equations whose equations still look complete, and re-ingest with `--force`.

`--force` is needed for files that are already indexed, since unchanged files are
otherwise skipped.

## Memory on the Mac

docling's layout models take 1-2 GB while parsing. With Qwen loaded that pushes
an 18 GB Mac into the red, so unload Qwen first (`curl http://localhost:<llama-swap port>/unload`)
and ingest while you're not using the model. Querying needs nothing extra on the Mac.

## Eval: do this before tuning anything

Copy `examples/eval_example.yaml` to `eval/<UNIT>.yaml` and edit that copy: 20-30 questions written the way you'd ask them, each with the file
(and optionally page/slide) holding the answer, plus 5-10 the notes don't cover (`expect: none`).

The output tells you:
- **candidate recall:** the right chunk was found at all. If this is low, fix chunking or retrieval.
- **hit@k before / after rerank:** whether the reranker is earning its place.
- **unanswerable scores:** whether a reranker-score threshold can make the assistant say "not covered".
  A clean split gives you that threshold.

Re-run it after every change (chunk size, candidate counts, models) and keep the numbers.

**Your files are never shipped:** update zips contain no `eval/`, `.env`, `raw_store/`
or `index_store/`, so unzipping a new version over the folder can't overwrite them.
Commit `eval/` to git anyway; it's the one thing here you can't regenerate.

## Tuning knobs (.env)

| Setting | Default | Effect |
|---|---|---|
| `CHUNK_TOKENS` | 400 | chunk size at ingest (`study ingest --force` after changing) |
| `CANDIDATES` | 30 | per-retriever candidates before fusion |
| `RERANK_MODE` | gate | gate / full / off (see Coverage check) |
| `GATE_TOP` | 3 | slides bge-m3 scores in gate mode |
| `RERANK_POOL` | 20 | candidates the reranker scores in full mode |
| `TOP_K` | 5 | chunks sent to the model |
| `CONTEXT_TOKENS` | 2500 | context budget; about 25-30 s of prefill on your Mac |

## Files

- `index_store/<UNIT>/chunks.jsonl`: every chunk's text and metadata (BM25 reads this; Chroma can be rebuilt from it)
- `index_store/<UNIT>/manifest.json`: file hashes, so unchanged files are skipped
- Keep `raw_store/`, `index_store/` and `.env` out of git.

## Not yet

- Answer gating on reranker score (once eval gives you a threshold)
- Vision pass for circuit diagrams
