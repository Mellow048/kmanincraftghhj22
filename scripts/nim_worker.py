#!/usr/bin/env python3
"""nim_worker.py — fast mini-worker for the director + 2-session workflow (NVIDIA NIM).

Profiles:
  fast (default)  nvidia/nemotron-3.5-bolt-e4b
                  fastest response, no reasoning trace; good for scoped edits/reviews/checklists
  deep            nvidia/nemotron-3.5-lightning-30b-a3b with thinking disabled
                  escalation for harder reasoning/code review (still fast, richer output)

Safety / RPM policy:
  * ONE worker per OpenCode session, MAX TWO sessions total.
  * Pin session 1 to `--slot 1` (NVIDIA_API_KEY) and session 2 to `--slot 2`
    (NVIDIA_API_KEY_2); omit `--slot` only for one-off calls.
  * Shared limiter (`nim_ratelimit.py`) caps worker traffic at 8 RPM per key / 16 RPM
    total and shares a 28 RPM hard per-key window with Qwen (25 RPM role cap).
  * 429/WAITLISTED responses back off and record a shared cooldown, never tight-retry.
  * Workers are text/code helpers, NOT vision reviewers. Qwen remains the final
    vision + code fail-closed gate before render.
  * Keys come from environment or gitignored `.env`; key values are never printed or
    written to state/report files.

Usage:
  python3 scripts/nim_worker.py --slot 1 --task "Review shots 07-08 framing..."
  python3 scripts/nim_worker.py --slot 1 --context projects/<slug>/anim/build_autokey.py --task "..."
  python3 scripts/nim_worker.py --slot 2 --profile deep --json --task "..."
  python3 scripts/nim_worker.py --dry-run --task "..."
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import nim_ratelimit as nrl  # noqa: E402

NIM_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
FAST_MODEL = "nvidia/nemotron-3.5-bolt-e4b"
DEEP_MODEL = "nvidia/nemotron-3.5-lightning-30b-a3b"
PROFILE_MODELS = {"fast": FAST_MODEL, "deep": DEEP_MODEL}
DEFAULT_SYSTEM = (
    "You are a fast, precise mini-worker supporting a film director. "
    "Do exactly the scoped task you are given. Be concrete and concise. "
    "For code changes, return minimal exact replacements or a unified diff with file paths. "
    "Never invent project files, tool results, or visual frames you were not shown. "
    "If something is uncertain, say so explicitly and state what evidence is missing."
)
MAX_FILE_CHARS = 30000
MAX_CONTEXT_CHARS = 80000


class WorkerError(RuntimeError):
    pass


def model_for_profile(profile: str) -> str:
    try:
        return PROFILE_MODELS[profile]
    except KeyError:
        raise WorkerError(f"unknown profile {profile!r}")


def thinking_disabled(model: str) -> bool:
    return "lightning" in model.lower()


def build_request_payload(model: str, messages: list[dict], *, max_tokens: int = 1024,
                          temperature: float = 0.1) -> dict:
    payload = {
        "model": model,
        "messages": messages,
        "temperature": float(temperature),
        "max_tokens": int(max_tokens),
        "stream": False,
    }
    if thinking_disabled(model):
        # Lightning defaults to emitting reasoning_content and can burn the token budget
        # before producing final content. Disable thinking for worker latency/reliability.
        payload["chat_template_kwargs"] = {"enable_thinking": False, "thinking": False}
    return payload


def _read_context(path: Path, remaining: int) -> tuple[str, int]:
    try:
        txt = path.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        raise WorkerError(f"could not read context file {path}: {exc}")
    if len(txt) > MAX_FILE_CHARS:
        txt = txt[:MAX_FILE_CHARS] + f"\n... [truncated {len(txt) - MAX_FILE_CHARS} chars]"
    if len(txt) > remaining:
        txt = txt[:remaining] + f"\n... [context budget truncated {len(txt) - remaining} chars]"
    return txt, len(txt)


def build_messages(task: str, *, system: str = "", context_files: list[str] | None = None,
                   max_context_chars: int = MAX_CONTEXT_CHARS) -> list[dict]:
    if not task.strip():
        raise WorkerError("empty task; pass --task or --task-file")
    sections = []
    remaining = max(0, int(max_context_chars))
    for raw_path in context_files or []:
        p = Path(raw_path)
        if not p.is_absolute():
            p = ROOT / p
        if remaining <= 0:
            break
        txt, used = _read_context(p, remaining)
        remaining -= used
        try:
            label = str(p.relative_to(ROOT))
        except Exception:
            label = str(p)
        sections.append(f"===== CONTEXT: {label} =====\n{txt}")
    user = task.strip()
    if sections:
        user += "\n\n" + "\n\n".join(sections)
    return [
        {"role": "system", "content": system.strip() or DEFAULT_SYSTEM},
        {"role": "user", "content": user},
    ]


def _safe_error(raw: str) -> str:
    raw = re.sub(r"nvapi-[A-Za-z0-9_\-]+", "[redacted]", raw or "")
    raw = re.sub(r"Bearer\s+[A-Za-z0-9._\-]+", "Bearer [redacted]", raw)
    return re.sub(r"\s+", " ", raw).strip()


def _http_error_detail(exc: urllib.error.HTTPError) -> str:
    try:
        raw = exc.read().decode("utf-8", errors="replace")
    except Exception:
        raw = ""
    detail = _safe_error(raw)
    return f"HTTP {exc.code}" + (f": {detail[:400]}" if detail else "")


def request_once(api_key: str, payload: dict, timeout: float) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        NIM_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "kmanincraft-nim-worker",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def call_worker(api_key: str, slot: int, payload: dict, *, timeout: float = 90.0,
                max_attempts: int = 4) -> dict:
    last_err = "unknown error"
    for attempt in range(max_attempts):
        nrl.acquire("worker", slot)
        try:
            return request_once(api_key, payload, timeout)
        except urllib.error.HTTPError as exc:
            code = exc.code
            detail = _http_error_detail(exc)
            last_err = detail
            if code == 429 or "waitlist" in detail.lower():
                retry_after = 0.0
                try:
                    retry_after = float(exc.headers.get("Retry-After") or 0)
                except Exception:
                    retry_after = 0.0
                delay = max(retry_after, min(45.0, 2.5 * (2 ** attempt)))
                nrl.penalize(slot, delay)
                if attempt < max_attempts - 1:
                    print(f"nim worker: 429/WAITLISTED on slot {slot}, backing off {delay:.1f}s "
                          f"(attempt {attempt + 1}/{max_attempts})", file=sys.stderr, flush=True)
                    time.sleep(delay)
                    continue
                break
            if code in (401, 403):
                raise WorkerError(f"NIM auth failed on slot {slot}: {detail}")
            if 500 <= code < 600:
                delay = min(25.0, 2.5 * (2 ** attempt))
                if attempt < max_attempts - 1:
                    print(f"nim worker: HTTP {code}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                    time.sleep(delay)
                    continue
                break
            raise WorkerError(f"NIM API error: {detail}")
        except (TimeoutError, urllib.error.URLError, OSError) as exc:
            last_err = f"network/timeout: {type(exc).__name__}"
            if attempt < max_attempts - 1:
                delay = min(20.0, 2.0 * (2 ** attempt))
                print(f"nim worker: {last_err}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                time.sleep(delay)
                continue
            break
        except json.JSONDecodeError as exc:
            raise WorkerError(f"invalid JSON from NIM API envelope: {exc}")
    raise WorkerError(f"NIM worker request failed after retries: {last_err}")


def parse_worker_response(data: dict, *, expect_json: bool = False) -> tuple[str, str, dict]:
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        err = data.get("error") if isinstance(data, dict) else None
        if err:
            raise WorkerError(f"NIM API error envelope: {_safe_error(str(err))[:400]}")
        raise WorkerError("NIM response has no choices")
    ch = choices[0] or {}
    msg = ch.get("message") or {}
    content = msg.get("content")
    reasoning = msg.get("reasoning_content") or ""
    finish = str(ch.get("finish_reason") or "")
    if not isinstance(content, str) or not content.strip():
        if reasoning:
            raise WorkerError("NIM returned reasoning_content but empty final content; use fast profile or verify thinking-disabled params")
        raise WorkerError(f"NIM returned empty content (finish_reason={finish or 'unknown'})")
    text = content.strip()
    if finish == "length":
        raise WorkerError("NIM worker output was truncated (finish_reason=length); lower the task or raise --max-tokens")
    if expect_json:
        candidate = text
        if candidate.startswith("```"):
            candidate = re.sub(r"^```(?:json)?\s*", "", candidate)
            candidate = re.sub(r"\s*```$", "", candidate)
        try:
            json.loads(candidate)
        except Exception as exc:
            raise WorkerError(f"output is not valid JSON ({exc}); retry or remove --json")
    usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
    return text, reasoning if isinstance(reasoning, str) else "", usage


def resolve_slot(keys: list[str], requested: int) -> tuple[int, str]:
    """Return (1-based slot, key) without ever logging key material."""
    if not keys:
        raise WorkerError("no NVIDIA key configured (set NVIDIA_API_KEY / NVIDIA_API_KEY_2 or gitignored .env)")
    if requested:
        if requested < 1 or requested > len(keys):
            raise WorkerError(
                f"key slot {requested} is not configured; available slot(s): 1..{len(keys)} "
                "(slot 1 = NVIDIA_API_KEY, slot 2 = NVIDIA_API_KEY_2)"
            )
        return requested, keys[requested - 1]
    if len(keys) == 1:
        return 1, keys[0]
    counts = nrl.recent_counts()
    best = min(range(1, len(keys) + 1), key=lambda s: (counts.get(s, 0), s))
    return best, keys[best - 1]


def main() -> int:
    ap = argparse.ArgumentParser(description="Fast NVIDIA NIM mini-worker for the director + 2-session workflow.")
    ap.add_argument("--task", default="", help="Scoped task prompt; use '-' to read stdin")
    ap.add_argument("--task-file", default="", help="Read the scoped task prompt from a file")
    ap.add_argument("--context", action="append", default=[], metavar="PATH", help="Attach a text file as context (repeatable)")
    ap.add_argument("--system", default="", help="Optional system prompt override")
    ap.add_argument("--profile", choices=["fast", "deep"], default="fast")
    ap.add_argument("--model", default="", help="Explicit NIM model id (overrides --profile)")
    ap.add_argument("--slot", type=int, default=0, choices=[0, 1, 2],
                    help="Pin to NIM key slot 1 or 2 (0 = auto for one-off calls)")
    ap.add_argument("--max-tokens", type=int, default=1024)
    ap.add_argument("--temperature", type=float, default=0.1)
    ap.add_argument("--timeout", type=float, default=90.0)
    ap.add_argument("--max-context-chars", type=int, default=MAX_CONTEXT_CHARS)
    ap.add_argument("--json", action="store_true", dest="expect_json", help="Require the worker output to parse as JSON")
    ap.add_argument("--dry-run", action="store_true", help="Validate/build request locally without calling NIM")
    ap.add_argument("--report", action="store_true", help="Print a JSON metadata envelope to stderr")
    args = ap.parse_args()

    task = args.task
    if args.task_file:
        try:
            task = (ROOT / args.task_file).read_text(encoding="utf-8") if not Path(args.task_file).is_absolute() else Path(args.task_file).read_text(encoding="utf-8")
        except Exception as exc:
            print(f"NIM_WORKER_ERROR: could not read task file: {exc}", file=sys.stderr)
            return 1
    elif task == "-":
        task = sys.stdin.read()
    try:
        model = args.model.strip() or model_for_profile(args.profile)
        messages = build_messages(task, system=args.system, context_files=args.context,
                                  max_context_chars=args.max_context_chars)
        payload = build_request_payload(model, messages, max_tokens=args.max_tokens,
                                        temperature=args.temperature)
    except WorkerError as exc:
        print(f"NIM_WORKER_ERROR: {exc}", file=sys.stderr)
        return 1

    keys = nrl.api_keys()
    if args.dry_run:
        available = [i + 1 for i in range(len(keys))]
        print(f"DRY_RUN: profile={args.profile} model={model} slot={args.slot or 'auto'} "
              f"keys_available={available} prompt_chars={len(messages[-1]['content'])} "
              f"max_tokens={args.max_tokens} thinking_disabled={thinking_disabled(model)}")
        return 0

    try:
        slot, key = resolve_slot(keys, args.slot)
    except WorkerError as exc:
        print(f"NIM_WORKER_ERROR: {exc}", file=sys.stderr)
        return 1

    t0 = time.time()
    try:
        data = call_worker(key, slot, payload, timeout=args.timeout)
        text, reasoning, usage = parse_worker_response(data, expect_json=args.expect_json)
    except WorkerError as exc:
        print(f"NIM_WORKER_ERROR: {_safe_error(str(exc))}", file=sys.stderr)
        return 1
    elapsed = round(time.time() - t0, 2)
    meta = {
        "profile": args.profile,
        "model": model,
        "slot": slot,
        "elapsed_s": elapsed,
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "thinking_disabled": thinking_disabled(model),
        "reasoning_chars": len(reasoning),
    }
    if args.report:
        print(json.dumps(meta, sort_keys=True), file=sys.stderr)
    else:
        print(
            f"NIM_WORKER model={model} slot={slot} elapsed={elapsed:.2f}s "
            f"tokens={usage.get('completion_tokens', '?')}",
            file=sys.stderr,
        )
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
