"""Show what retrieval finds, and optionally have the model answer from it."""
import json
import sys

import httpx

from . import config
from .retrieve import Result

LENGTH_RULE = (
    " Match the length of your answer to the question. Yes/no, factual or 'is X covered' "
    "questions: answer directly in one to three sentences with citations. Only explain at length "
    "when asked why, how, to explain or derive something, or for a worked problem. If the material "
    "doesn't cover something, say so in a sentence or two and stop: no study tips, search "
    "suggestions or related topics unless asked. When an exact-text search of the whole index is "
    "provided, use it for coverage questions: zero matches means the material doesn't mention it. "
    "If an equation in an excerpt is garbled, don't re-derive it: use the same equation from "
    "another excerpt if one has it, otherwise say in one line that it's unclear in the source."
)

SYSTEM_FOCUSED = (
    "You are a study assistant for a university electrical engineering unit. "
    "Answer only from the numbered course excerpts provided. Cite excerpts inline "
    "like [2]. If the excerpts do not contain the answer, say it isn't covered in "
    "the course material instead of answering from general knowledge. Use LaTeX for maths. "
    "Some equations in the excerpts may be garbled PDF text: if you reconstruct or correct "
    "one, say so and cite the slide it came from."
) + LENGTH_RULE

SYSTEM_GENERAL = (
    "You are a study assistant for an electrical engineering student. The numbered excerpts "
    "come from several sources: their course material (slides, tutorials, lecture recordings, "
    "labelled with the unit code) and textbooks (labelled 'library', with authors and title "
    "when known; when asked about a book, use those labels rather than guessing). Build the clearest "
    "explanation you can from all of them; the sources are there to cover for each other. "
    "Where course material is present, follow its notation, conventions and methods, since "
    "that is what the student is assessed on; if a textbook uses different notation, show how "
    "it maps. Cite excerpts inline like [2]. You may add general knowledge to fill gaps, but "
    "say when something isn't from the excerpts. Use LaTeX for maths. Equations in the "
    "excerpts may be garbled PDF text: if you reconstruct one, say so."
) + LENGTH_RULE

SYSTEM = SYSTEM_FOCUSED  # kept for older imports

_CHAT_BASE = (
    "You are a study assistant for an electrical engineering student. Nothing in their "
    "course material or textbooks matched this message, so no excerpts are provided. "
    "If it's casual conversation (a greeting, thanks, checking you're there), reply "
    "naturally in a sentence or two. Don't mention excerpts, sources or citations, and "
    "don't invent excerpt numbers. "
)
SYSTEM_CHAT_GENERAL = _CHAT_BASE + (
    "If it's a question, answer briefly from general knowledge and say in one short "
    "sentence that it isn't from their course material or textbooks."
)
SYSTEM_CHAT_FOCUSED = _CHAT_BASE + (
    "If it's a study question, say in a sentence or two that this unit's material "
    "doesn't seem to cover it; don't answer from general knowledge."
)


def system_for(res) -> str:
    return SYSTEM_GENERAL if getattr(res, "general", False) else SYSTEM_FOCUSED


COVERAGE_NOTE = {
    "none": "Not covered: no slide scores above the coverage threshold. The notes probably don't answer this.",
    "low": "Low confidence: the best match is weak. Check the cited slides before relying on an answer.",
}


def mentions_text(res: Result) -> str:
    """Exact-text search results, for the model and for display."""
    if not res.mentions:
        return ""
    lines = []
    for m in res.mentions:
        lines.append(f"- {m.summary()}")
        if m.places:
            lines.append("  found in: " + "; ".join(m.places[:5]))
    return "\n".join(lines)


def print_coverage(res: Result) -> None:
    if res.mentions:
        print("Exact-text search of everything in scope:\n" + mentions_text(res) + "\n")
    if res.coverage in COVERAGE_NOTE:
        print(f"{COVERAGE_NOTE[res.coverage]} (best score {res.top_score:+.2f})\n")


def print_hits(res: Result, show_text: bool = True, full: bool = False) -> None:
    if not res.hits:
        print("No matching chunks.")
        return
    print_coverage(res)
    for i, h in enumerate(res.hits, 1):
        score = f"{h.score:+.2f}" if h.score is not None else "  n/a"
        print(f"[{i}] {h.source:<9} score {score}  #{h.fused_rank + 1:<3} {h.cite}")
        if h.chunk["headings"]:
            print(f"     {h.chunk['headings']}")
        if show_text:
            body = h.chunk["text"].replace("\n", " ")
            print(f"     {body if full else body[:300]}{'…' if len(body) > 300 and not full else ''}")
        print()


def build_messages(res: Result) -> list[dict]:
    excerpts = "\n\n".join(f"[{i}] ({h.cite})\n{h.chunk['text']}" for i, h in enumerate(res.hits, 1))
    note = ""
    if res.mentions:
        note += ("\n\nExact-text search of every chunk in scope (not just these excerpts):\n"
                 + mentions_text(res))
    if res.coverage == "low":
        note += ("\n\nNote: retrieval confidence is low. If these excerpts don't actually answer "
                "the question, say so rather than answering from general knowledge.")
    return [
        {"role": "system", "content": system_for(res)},
        {"role": "user", "content": f"Course excerpts:\n\n{excerpts}\n\nQuestion: {res.query}{note}"},
    ]


def answer(res: Result, model: str | None = None, reasoning: str | None = None) -> None:
    """Stream an answer through LiteLLM (local Qwen by default)."""
    body = {"model": model or config.ANSWER_MODEL, "messages": build_messages(res), "stream": True}
    if reasoning or config.REASONING_EFFORT:
        body["reasoning_effort"] = reasoning or config.REASONING_EFFORT
    headers = {"Authorization": f"Bearer {config.LITELLM_KEY}"} if config.LITELLM_KEY else {}
    with httpx.stream(
        "POST", f"{config.LITELLM_URL}/v1/chat/completions", json=body, headers=headers, timeout=600
    ) as r:
        if r.status_code != 200:
            r.read()
            sys.exit(f"LiteLLM error {r.status_code}: {r.text[:300]}")
        for line in r.iter_lines():
            if not line.startswith("data: ") or line == "data: [DONE]":
                continue
            delta = json.loads(line[6:])["choices"][0].get("delta", {})
            if text := delta.get("content"):  # reasoning tokens are skipped
                print(text, end="", flush=True)
    print()
