"""OpenAI-compatible server so Open WebUI (via LiteLLM) can use the study assistant.

    study serve                      # http://0.0.0.0:8100/v1

Each indexed unit appears as a model: study-EGB342 answers with ANSWER_MODEL (local
Qwen), and study-EGB342-frontier with FRONTIER_MODEL if that's set. A request runs
retrieval on the latest question, sends the excerpts plus recent chat history to
the answer model through LiteLLM, streams the reply back, and appends the sources.
"""
import json
import re
import time
import uuid

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse, StreamingResponse

from . import config
from .ask import SYSTEM_CHAT_FOCUSED, SYSTEM_CHAT_GENERAL, build_messages, system_for
from .retrieve import Result, retrieve
from .store import indexed_units

PREFIX = "study-"
app = FastAPI(title="study-assistant")


# ---- models ------------------------------------------------------------------
def _model_ids() -> list[str]:
    """`study` searches everything (general); `study-<UNIT>` is focused on one unit."""
    units = indexed_units()
    if not units:
        return []
    bases = ["study"] + [f"{PREFIX}{u}" for u in units if u != config.LIBRARY]
    ids = []
    for b in bases:
        ids.append(b)
        if config.FRONTIER_MODEL:
            ids.append(f"{b}-frontier")
    return ids


def _resolve(model_id: str) -> tuple[str, str]:
    """study -> ("all", ANSWER_MODEL); study-EGB342-frontier -> ("EGB342", FRONTIER_MODEL)."""
    if model_id not in _model_ids():
        raise HTTPException(404, f"unknown model {model_id!r}; available: {', '.join(_model_ids()) or 'none'}")
    answer = config.ANSWER_MODEL
    if config.FRONTIER_MODEL and model_id.endswith("-frontier"):
        model_id, answer = model_id[: -len("-frontier")], config.FRONTIER_MODEL
    scope = "all" if model_id == "study" else model_id[len(PREFIX):]
    return scope, answer


def _check_key(request: Request) -> None:
    if config.SERVE_KEY and request.headers.get("authorization", "") != f"Bearer {config.SERVE_KEY}":
        raise HTTPException(401, "bad or missing API key")


@app.get("/v1/models")
async def models(request: Request):
    _check_key(request)
    now = int(time.time())
    return {"object": "list",
            "data": [{"id": m, "object": "model", "created": now, "owned_by": "study-assistant"} for m in _model_ids()]}


# ---- helpers -----------------------------------------------------------------
def _text(content) -> str:
    """Message content can be a string or a list of parts (text, images)."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "text")
    return ""


def _retrieval_query(messages: list[dict]) -> str:
    """The latest question; short follow-ups ("why?", "explain that more") get the
    previous question attached so retrieval has something to search for."""
    users = [_text(m.get("content")) for m in messages if m.get("role") == "user"]
    if not users:
        return ""
    q = users[-1].strip()
    if len(q.split()) < 8 and len(users) > 1:
        q = f"{users[-2].strip()} {q}"
    return q


def _is_task(messages: list[dict]) -> bool:
    """Open WebUI's background jobs (chat titles, tags, follow-up suggestions) start
    with '### Task:'. They need no retrieval: pass them straight to the model."""
    last = next((m for m in reversed(messages) if m.get("role") == "user"), None)
    return bool(last) and _text(last.get("content")).lstrip().startswith("### Task:")


# Words that make up small talk. A message made only of these ("hi", "thanks mate",
# "wake up", "are you there?") skips retrieval: there's nothing to look up.
SMALL_TALK_WORDS = set("""
hi hey hello hiya yo gday g'day morning afternoon evening night good
thanks thank you ta cheers appreciate it legend mate ok okay k kk cool nice great
sweet awesome perfect lovely bye goodbye see ya later wake up are you there awake still
alive test testing ping lol haha hahaha claude qwen bot
""".split())


def _is_small_talk(messages: list[dict]) -> bool:
    users = [_text(m.get("content")) for m in messages if m.get("role") == "user"]
    if not users:
        return False
    words = re.findall(r"[a-z']+", users[-1].lower())
    if not words or len(words) > 6:
        return not words and bool(users[-1].strip())  # emoji-only ("👍") is small talk too
    return all(w in SMALL_TALK_WORDS for w in words)


def _chat_messages(messages: list[dict], general: bool) -> list[dict]:
    """Messages for small talk / off-topic: recent history, no excerpts."""
    convo = [
        {"role": m["role"], "content": _text(m.get("content"))}
        for m in messages
        if m.get("role") in ("user", "assistant")
    ][-(config.SERVE_HISTORY + 1):]
    client_system = "\n\n".join(_text(m.get("content")) for m in messages if m.get("role") == "system").strip()
    system = (SYSTEM_CHAT_GENERAL if general else SYSTEM_CHAT_FOCUSED) + (
        f"\n\nAdditional instructions from the user's settings:\n{client_system}" if client_system else "")
    return [{"role": "system", "content": system}, *convo]


def _header(res: Result) -> str:
    if res.mentions:  # "is X covered?": show the exact counts, which settle it
        lines = "  \n".join(f"🔎 {m.summary()}" for m in res.mentions)
        return f"> {lines}\n\n"
    if res.coverage in ("none", "low"):
        return ("> ⚠️ **Low confidence:** the course material may not cover this "
                f"(best match score {res.top_score:+.1f}). Check the sources below.\n\n")
    return ""


def _sources(res: Result) -> str:
    lines = [f"[{i}] {h.cite}" for i, h in enumerate(res.hits, 1)]
    return "\n\n---\n**Sources**\n" + "  \n".join(lines) if lines else ""


def _upstream_messages(messages: list[dict], res: Result) -> list[dict]:
    history = [
        {"role": m["role"], "content": _text(m.get("content"))}
        for m in messages[:-1]
        if m.get("role") in ("user", "assistant")
    ][-config.SERVE_HISTORY:]
    final = build_messages(res)[1]  # excerpts + the question (+ low-confidence note)
    # keep any system prompt Open WebUI sends (e.g. a preset with your locale and
    # style preferences), after the study-assistant rules
    client_system = "\n\n".join(_text(m.get("content")) for m in messages if m.get("role") == "system").strip()
    system = system_for(res) + (f"\n\nAdditional instructions from the user's settings:\n{client_system}" if client_system else "")
    return [{"role": "system", "content": system}, *history, final]


def _chunk(cid: str, model: str, text: str, finish: str | None = None) -> str:
    payload = {"id": cid, "object": "chat.completion.chunk", "created": int(time.time()), "model": model,
               "choices": [{"index": 0, "delta": {"content": text} if text else {}, "finish_reason": finish}]}
    return f"data: {json.dumps(payload)}\n\n"


def _headers() -> dict:
    return {"Authorization": f"Bearer {config.LITELLM_KEY}"} if config.LITELLM_KEY else {}


# ---- chat --------------------------------------------------------------------
def _log(model_id: str, kind: str, effort, retrieval: float | None, first: float | None, total: float,
         score: float | None = None) -> None:
    """One line per request in the study serve window, to see where time goes."""
    parts = [time.strftime("%H:%M:%S"), f"{model_id:<22}", f"{kind:<8}", f"reasoning={effort or 'default'}"]
    if retrieval is not None:
        parts.append(f"retrieval {retrieval:.1f}s")
    if score is not None:
        parts.append(f"score {score:+.1f}")
    if first is not None:
        parts.append(f"first token {first:.1f}s")
    parts.append(f"total {total:.1f}s")
    print("  ".join(parts), flush=True)


@app.post("/v1/chat/completions")
async def chat(request: Request):
    _check_key(request)
    t_start = time.time()
    body = await request.json()
    model_id = body.get("model", "")
    unit, answer_model = _resolve(model_id)
    messages = body.get("messages", [])
    stream = bool(body.get("stream", False))
    passthrough = {k: v for k, v in body.items()
                   if k in ("temperature", "top_p", "max_tokens", "stop", "reasoning_effort", "chat_template_kwargs")}

    if _is_task(messages):
        if config.TASK_REASONING_EFFORT and "reasoning_effort" not in passthrough:
            passthrough["reasoning_effort"] = config.TASK_REASONING_EFFORT  # titles/tags don't need thinking
        upstream = {**passthrough, "model": answer_model, "messages": messages, "stream": stream}
        return await _forward(upstream, model_id, stream, header="", footer="",
                              log=(t_start, "task", None, None))

    general = unit == "all"
    if _is_small_talk(messages):
        # "hi", "thanks", "wake up": no retrieval, no sources, and no deep thinking
        if config.TASK_REASONING_EFFORT:
            passthrough["reasoning_effort"] = config.TASK_REASONING_EFFORT
        upstream = {**passthrough, "model": answer_model, "messages": _chat_messages(messages, general), "stream": stream}
        return await _forward(upstream, model_id, stream, header="", footer="",
                              log=(t_start, "chat", None, None))

    if config.REASONING_EFFORT and "reasoning_effort" not in passthrough:
        passthrough["reasoning_effort"] = config.REASONING_EFFORT
    query = _retrieval_query(messages)
    if not query:
        raise HTTPException(400, "no user message")
    res = await run_in_threadpool(retrieve, unit, query)
    score = res.top_score
    if score is not None and score < config.OFFTOPIC_BELOW and not res.mentions:
        # nothing in the material is even close: answer without excerpts or sources
        upstream = {**passthrough, "model": answer_model, "messages": _chat_messages(messages, general), "stream": stream}
        return await _forward(upstream, model_id, stream, header="", footer="",
                              log=(t_start, "offtopic", res.seconds, score))
    upstream = {**passthrough, "model": answer_model, "messages": _upstream_messages(messages, res), "stream": stream}
    footer = _sources(res)
    if res.mentions and all(m.total == 0 for m in res.mentions):
        footer = ""  # "is X covered?" with zero matches: the retrieved chunks are unrelated
    return await _forward(upstream, model_id, stream, header=_header(res), footer=footer,
                          log=(t_start, "question", res.seconds, score))


async def _forward(upstream: dict, model_id: str, stream: bool, header: str, footer: str, log=None):
    url = f"{config.LITELLM_URL}/v1/chat/completions"
    t_start, kind, retrieval, score = log or (time.time(), "?", None, None)
    effort = upstream.get("reasoning_effort")
    if not stream:
        async with httpx.AsyncClient(timeout=600) as client:
            r = await client.post(url, json=upstream, headers=_headers())
        if r.status_code != 200:
            raise HTTPException(502, f"LiteLLM error {r.status_code}: {r.text[:300]}")
        data = r.json()
        data["model"] = model_id
        msg = data["choices"][0]["message"]
        msg["content"] = header + (msg.get("content") or "") + footer
        _log(model_id, kind, effort, retrieval, None, time.time() - t_start, score)
        return JSONResponse(data)

    async def events():
        cid = f"chatcmpl-{uuid.uuid4().hex[:24]}"
        if header:
            yield _chunk(cid, model_id, header)
        footer_sent = False
        first_token = None
        async with httpx.AsyncClient(timeout=600) as client:
            async with client.stream("POST", url, json=upstream, headers=_headers()) as r:
                if r.status_code != 200:
                    await r.aread()
                    yield _chunk(cid, model_id, f"\n\n**Error from LiteLLM ({r.status_code}):** {r.text[:300]}", "stop")
                    yield "data: [DONE]\n\n"
                    return
                async for line in r.aiter_lines():
                    if not line.startswith("data: "):
                        continue
                    if line.strip() == "data: [DONE]":
                        break
                    try:
                        payload = json.loads(line[6:])
                    except json.JSONDecodeError:
                        continue
                    payload["model"] = model_id
                    choice = (payload.get("choices") or [{}])[0]
                    delta = choice.get("delta") or {}
                    if first_token is None and (delta.get("content") or delta.get("reasoning_content")):
                        first_token = time.time() - t_start  # thinking counts as the first token
                    if choice.get("finish_reason") and footer and not footer_sent:
                        # sources go in before the chunk that ends the message
                        yield _chunk(cid, model_id, footer)
                        footer_sent = True
                    yield f"data: {json.dumps(payload)}\n\n"
        if footer and not footer_sent:
            yield _chunk(cid, model_id, footer)
        yield "data: [DONE]\n\n"
        _log(model_id, kind, effort, retrieval, first_token, time.time() - t_start, score)

    return StreamingResponse(events(), media_type="text/event-stream")


def run(host: str, port: int) -> None:
    import uvicorn

    print(f"study-assistant serving {', '.join(_model_ids()) or '(no units indexed yet)'} on http://{host}:{port}/v1")
    uvicorn.run(app, host=host, port=port, log_level="warning")
