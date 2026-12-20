#!/usr/bin/env python3
"""nim_worker.py — think-first, RPM-aware mini-worker for the director + 2-session workflow (NVIDIA NIM).

Profiles:
  think (default) nvidia/nemotron-3.5-lightning-30b-a3b with thinking ENABLED
                  reasons before answering; better quality on real tasks at the cost of a
                  few seconds and reasoning tokens. Use this for all normal work.
  deep            alias of `think` (same thinking-enabled Lightning model)
  fast            nvidia/nemotron-3.5-bolt-e4b, no reasoning trace
                  ~0.7s trivial calls; ONLY for tiny mechanical tasks where thinking adds no value

Every prompt is told to THINK FIRST (inspect the task + context, plan, verify) and is
injected with the live shared RPM budget from `nim_ratelimit.budget_line()` so the
worker does not spit out guesses or waste scarce RPM.

Safety / RPM policy:
  * ONE worker stream per OpenCode session, MAX TWO sessions total.
  * Pin session 1 to `--slot 1` (NVIDIA_API_KEY) and session 2 to `--slot 2`
    (NVIDIA_API_KEY_2). For multiple agents/subagents in one session, export
    `NIM_WORKER_SLOT=1` or `2` once — `--slot` omitted now inherits it automatically,
    so every subagent shares the session's pinned slot and limiter stream.
  * Shared limiter (`nim_ratelimit.py`) caps worker traffic at 8 RPM per key / 16 RPM
    total and shares a 28 RPM hard per-key window with Qwen (25 RPM role cap).
  * 429/WAITLISTED responses back off and record a shared cooldown, never tight-retry.
  * Workers are text/code helpers, NOT vision reviewers. Qwen remains the final
    vision + code fail-closed gate before render.
  * Default max_tokens is 4096 for thinking Lightning and 1024 for fast Bolt; override
    with `--max-tokens` if a task needs more/less.
  * Keys come from environment or gitignored `.env`; key values are never printed or
    written to state/report files.

Usage:
  python3 scripts/nim_worker.py --slot 1 --task "Review shots 07-08 framing..."
  python3 scripts/nim_worker.py --slot 1 --context projects/<slug>/anim/build_autokey.py --task "..."
  python3 scripts/nim_worker.py --slot 2 --profile think --json --task "..."
  python3 scripts/nim_worker.py --slot 2 --profile fast --task "trivial checklist only"
  python3 scripts/nim_worker.py --dry-run --task "..."
"""
from __future__ import annotations

import argparse
import inspect
import json
import os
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
DEFAULT_PROFILE = "think"
SESSION_SLOT_ENV = "NIM_WORKER_SLOT"
PROFILE_MODELS = {"think": DEEP_MODEL, "deep": DEEP_MODEL, "fast": FAST_MODEL}
DEFAULT_MAX_TOKENS_THINKING = 4096
DEFAULT_MAX_TOKENS_FAST = 1024
DEFAULT_SYSTEM = (
    "You are a precise mini-worker supporting a film director. "
    "THINK FIRST: identify the real question, inspect all supplied context, verify every claim against it, "
    "and plan the minimal correct answer before you write anything. Never rush or guess — a careless reply "
    "wastes the shared NIM RPM budget. "
    "Do exactly the scoped task you are given. Be concrete and concise in the final answer (no filler). "
    "For code changes, return minimal exact replacements or a unified diff with file paths. "
    "Never invent project files, tool results, or visual frames you were not shown. "
    "If something is uncertain, say so explicitly and state what evidence is missing."
)
MAX_FILE_CHARS = 30000
MAX_PLAN_CHARS = 8000
MAX_CONTEXT_CHARS = 80000
WORKER_MAX_WAIT_S = 15.0


class WorkerError(RuntimeError):
    pass


class WorkerOfflineError(WorkerError):
    """Worker unavailable (no key, slot unconfigured, 429 cooldown, 5xx/network outage) — exit 4 so agents proceed directly."""
    pass


def model_for_profile(profile: str) -> str:
    try:
        return PROFILE_MODELS[profile]
    except KeyError:
        raise WorkerError(f"unknown profile {profile!r}")


def slot_from_env(env: dict[str, str] | None = None) -> int:
    """Return the session-pinned key slot from NIM_WORKER_SLOT (0 = unset/auto)."""
    source = os.environ if env is None else env
    raw = str(source.get(SESSION_SLOT_ENV) or "").strip()
    if not raw:
        return 0
    try:
        value = int(raw)
    except ValueError:
        raise WorkerError(f"{SESSION_SLOT_ENV} must be 1 or 2 (got {raw!r})")
    if value not in (1, 2):
        raise WorkerError(f"{SESSION_SLOT_ENV} must be 1 or 2 (got {value})")
    return value


def thinking_enabled(model: str) -> bool:
    """Lightning is the thinking-first default; Bolt is the no-reasoning fast option."""
    return "lightning" in model.lower()


def default_max_tokens(model: str) -> int:
    return DEFAULT_MAX_TOKENS_THINKING if thinking_enabled(model) else DEFAULT_MAX_TOKENS_FAST


def build_request_payload(model: str, messages: list[dict], *, max_tokens: int | None = None,
                          temperature: float = 0.1) -> dict:
    resolved_max = default_max_tokens(model) if max_tokens is None else int(max_tokens)
    # Thinking is ENABLED by default for Lightning (no enable_thinking=false override):
    # the worker must reason before answering instead of guessing and wasting RPM.
    return {
        "model": model,
        "messages": messages,
        "temperature": float(temperature),
        "max_tokens": resolved_max,
        "stream": False,
    }


def thinking_disabled_retry_payload(payload: dict) -> dict:
    """Same request with thinking disabled, for recovery after an empty/truncated reply.

    The primary call keeps the think-first policy; if Lightning spends the whole completion
    budget reasoning and returns no final content (or finish_reason=length), a single retry
    with thinking disabled lets the worker still return an answer for that call.
    """
    retry = json.loads(json.dumps(payload))
    retry["chat_template_kwargs"] = {"enable_thinking": False, "thinking": False}
    return retry


def _is_thinking_truncation_error(message: str) -> bool:
    low = (message or "").lower()
    return "truncated" in low or "empty final content" in low or "empty content" in low


def with_budget_note(messages: list[dict], slot: int | None = None) -> list[dict]:
    """Append the live, secret-free shared RPM budget + think-first note to the system prompt."""
    note = nrl.budget_line("worker", slot)
    out = [dict(m) for m in messages]
    if not out:
        out = [{"role": "system", "content": DEFAULT_SYSTEM}]
    out[0]["content"] = str(out[0].get("content") or "").rstrip() + "\n\n" + note
    return out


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


def build_messages(task: str, *, system: str = "", plan_file: str | None = None,
                   context_files: list[str] | None = None,
                   max_context_chars: int = MAX_CONTEXT_CHARS) -> list[dict]:
    if not task.strip():
        raise WorkerError("empty task; pass --task or --task-file")
    sections = []
    remaining = max(0, int(max_context_chars))
    if plan_file:
        pp = Path(plan_file)
        if not pp.is_absolute():
            pp = ROOT / pp
        if not pp.is_file():
            raise WorkerError(f"plan file not found: {pp}")
        plan_cap = min(MAX_PLAN_CHARS, remaining)
        ptxt, pused = _read_context(pp, plan_cap)
        remaining = max(0, remaining - pused)
        try:
            plabel = str(pp.relative_to(ROOT))
        except Exception:
            plabel = str(pp)
        sections.append(f"===== PROJECT PLAN: {plabel} =====\n{ptxt}")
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


def _acquire_worker_slot(slot: int, max_wait_s: float = WORKER_MAX_WAIT_S) -> float:
    """Acquire a worker RPM slot with bounded wait (stays compatible with 2-arg mocks)."""
    try:
        params = inspect.signature(nrl.acquire).parameters
        accepts_max_wait = "max_wait_s" in params or any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values()
        )
    except (TypeError, ValueError):
        accepts_max_wait = False
    if accepts_max_wait:
        return nrl.acquire("worker", slot, max_wait_s=max_wait_s)
    return nrl.acquire("worker", slot)


def call_worker(api_key: str, slot: int, payload: dict, *, timeout: float = 90.0,
                max_attempts: int = 4, max_wait_s: float = WORKER_MAX_WAIT_S) -> dict:
    last_err = "unknown error"
    saw_offline = False
    consecutive_5xx = 0
    consecutive_429 = 0
    for attempt in range(max_attempts):
        try:
            _acquire_worker_slot(slot, max_wait_s)
        except TimeoutError as exc:
            raise WorkerOfflineError(
                f"NIM worker rate-limit wait timed out on slot {slot}: {exc}"
            ) from exc
        try:
            return request_once(api_key, payload, timeout)
        except urllib.error.HTTPError as exc:
            code = exc.code
            detail = _http_error_detail(exc)
            last_err = detail
            if code == 429 or "waitlist" in detail.lower():
                saw_offline = True
                consecutive_5xx = 0
                consecutive_429 += 1
                retry_after = 0.0
                try:
                    retry_after = float(exc.headers.get("Retry-After") or 0)
                except Exception:
                    retry_after = 0.0
                delay = min(60.0, max(retry_after, min(45.0, 2.5 * (2 ** attempt))))
                nrl.penalize(slot, delay)
                if retry_after > 15.0 or consecutive_429 >= 2:
                    break
                if attempt < max_attempts - 1:
                    print(f"nim worker: 429/WAITLISTED on slot {slot}, backing off {delay:.1f}s "
                          f"(attempt {attempt + 1}/{max_attempts})", file=sys.stderr, flush=True)
                    time.sleep(delay)
                    continue
                break
            if code in (401, 403):
                raise WorkerError(
                    f"NIM auth failed on slot {slot}: {detail} "
                    f"(do this task yourself for now and tell the owner the key returned HTTP {code})"
                )
            if 500 <= code < 600:
                saw_offline = True
                consecutive_429 = 0
                consecutive_5xx += 1
                if consecutive_5xx >= 2:
                    break
                delay = min(25.0, 2.5 * (2 ** attempt))
                if attempt < max_attempts - 1:
                    print(f"nim worker: HTTP {code}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                    time.sleep(delay)
                    continue
                break
            raise WorkerError(f"NIM API error: {detail}")
        except (TimeoutError, urllib.error.URLError, OSError) as exc:
            saw_offline = True
            consecutive_5xx += 1
            last_err = f"network/timeout: {type(exc).__name__}"
            if consecutive_5xx >= 2:
                break
            if attempt < max_attempts - 1:
                delay = min(20.0, 2.0 * (2 ** attempt))
                print(f"nim worker: {last_err}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                time.sleep(delay)
                continue
            break
        except json.JSONDecodeError as exc:
            raise WorkerError(f"invalid JSON from NIM API envelope: {exc}")
    if saw_offline:
        raise WorkerOfflineError(f"NIM worker unavailable after retries: {last_err}")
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
            raise WorkerError(
                "NIM returned reasoning_content but empty final content; raise --max-tokens, "
                "shorten the task, or use --profile fast for trivial mechanical tasks"
            )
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


def resolve_slot(keys: list[str], requested: int, *, max_wait_cooldown_s: float = 15.0) -> tuple[int, str]:
    """Return (1-based slot, key) without ever logging key material.

    Auto-selection skips cooling-down and RPM-capped slots so one rate-limited key
    never blocks a healthy key. Fails fast with WorkerOfflineError if the pinned slot
    (or every configured slot in auto mode) has an active cooldown > max_wait_cooldown_s.
    """
    if not keys:
        raise WorkerOfflineError("no NVIDIA key configured (set NVIDIA_API_KEY / NVIDIA_API_KEY_2 / NVIDIA_API_KEY_3 or gitignored .env)")
    st = nrl.status(keys_configured=len(keys))
    cooldowns = st["cooldowns"]
    slot_w_rem = st["slot_worker_remaining"]
    slot_counts = st["slot_counts"]
    slot_roles = st["slot_role_counts"]
    if requested:
        if requested < 1 or requested > len(keys):
            raise WorkerOfflineError(
                f"key slot {requested} is not configured; available slot(s): 1..{len(keys)} "
                "(slot 1 = NVIDIA_API_KEY, slot 2 = NVIDIA_API_KEY_2, slot 3 = NVIDIA_API_KEY_3)"
            )
        cd = float(cooldowns.get(requested) or 0.0)
        if cd > max_wait_cooldown_s:
            raise WorkerOfflineError(f"key slot {requested} is cooling down for ~{cd:.1f}s")
        return requested, keys[requested - 1]
    if len(keys) == 1:
        cd = float(cooldowns.get(1) or 0.0)
        if cd > max_wait_cooldown_s:
            raise WorkerOfflineError(f"key slot 1 is cooling down for ~{cd:.1f}s")
        return 1, keys[0]
    candidates = list(range(1, len(keys) + 1))
    best = min(
        candidates,
        key=lambda s: (
            1 if s in cooldowns else 0,
            float(cooldowns.get(s) or 0.0),
            0 if slot_w_rem.get(s, 1) > 0 else 1,
            int(slot_roles.get(s, {}).get("worker", 0)),
            int(slot_counts.get(s, 0)),
            s,
        ),
    )
    cd = float(cooldowns.get(best) or 0.0)
    if cd > max_wait_cooldown_s:
        raise WorkerOfflineError(f"all configured key slots are cooling down (soonest slot {best}: ~{cd:.1f}s)")
    return best, keys[best - 1]


def _log_worker_usage(*, slot: int, profile: str, model: str, ok: bool,
                      elapsed_s: float, reasoning_tokens: int | None) -> None:
    """Append secret-free worker telemetry so skipped worker usage is auditable."""
    try:
        log_path = ROOT / "out" / "nim-limits" / "worker-usage.jsonl"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        entry = {
            "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "slot": slot,
            "profile": profile,
            "model": model,
            "ok": ok,
            "elapsed_s": elapsed_s,
            "reasoning_tokens": reasoning_tokens,
        }
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, sort_keys=True) + "\n")
    except OSError:
        pass


def main() -> int:
    ap = argparse.ArgumentParser(description="Think-first, RPM-aware NVIDIA NIM mini-worker for the director + 2-session workflow.")
    ap.add_argument("--task", default="", help="Scoped task prompt; use '-' to read stdin")
    ap.add_argument("--task-file", default="", help="Read the scoped task prompt from a file")
    ap.add_argument("--plan", default="", help="Attach a compact project PLAN.md before context files (keeps prompts lean & avoids re-explaining)")
    ap.add_argument("--context", action="append", default=[], metavar="PATH", help="Attach a text file as context (repeatable)")
    ap.add_argument("--system", default="", help="Optional system prompt override")
    ap.add_argument("--profile", choices=["think", "deep", "fast"], default=DEFAULT_PROFILE,
                    help="think/deep = thinking-enabled Lightning (default); fast = Bolt for trivial tasks only")
    ap.add_argument("--model", default="", help="Explicit NIM model id (overrides --profile)")
    ap.add_argument("--slot", type=int, default=0, choices=[0, 1, 2, 3],
                    help="Pin to NIM key slot 1, 2, or 3 (0 = inherit NIM_WORKER_SLOT env, else auto)")
    ap.add_argument("--max-tokens", type=int, default=0,
                    help="Completion token cap (0 = auto: 4096 thinking Lightning, 1024 fast Bolt)")
    ap.add_argument("--temperature", type=float, default=0.1)
    ap.add_argument("--timeout", type=float, default=120.0)
    ap.add_argument("--max-context-chars", type=int, default=MAX_CONTEXT_CHARS)
    ap.add_argument("--json", action="store_true", dest="expect_json", help="Require the worker output to parse as JSON")
    ap.add_argument("--status", action="store_true", help="Print secret-free worker availability + RPM budget (0 API calls) and exit 0 (ready) or 4 (offline/cooling)")
    ap.add_argument("--dry-run", action="store_true", help="Validate/build request locally without calling NIM")
    ap.add_argument("--report", action="store_true", help="Print a JSON metadata envelope to stderr")
    args = ap.parse_args()

    keys = nrl.api_keys()
    if args.status:
        try:
            requested_slot = args.slot or slot_from_env()
        except WorkerError as exc:
            print(f"NIM_WORKER_ERROR: {exc}", file=sys.stderr)
            return 1
        st = nrl.status(keys_configured=len(keys))
        slot_ok = bool(keys) and (requested_slot == 0 or 1 <= requested_slot <= len(keys))
        if not slot_ok:
            state = "OFFLINE"
            eff_worker_rem = 0
        elif requested_slot:
            cd_active = requested_slot in st["cooldowns"]
            slot_rem = int(st["slot_worker_remaining"].get(requested_slot, 0))
            eff_worker_rem = 0 if cd_active else min(int(st["worker_total_remaining"]), slot_rem)
            state = "READY" if (not cd_active and eff_worker_rem > 0) else "COOLING_DOWN"
        else:
            usable_slots = [
                s for s in range(1, len(keys) + 1)
                if s not in st["cooldowns"] and int(st["slot_worker_remaining"].get(s, 0)) > 0
            ]
            eff_worker_rem = int(st["effective_worker_remaining"]) if usable_slots else 0
            state = "READY" if (usable_slots and eff_worker_rem > 0) else "COOLING_DOWN"
        slot_w_view = {s: int(st["slot_worker_remaining"].get(s, 0)) for s in range(1, len(keys) + 1)}
        print(
            f"WORKER_STATUS: {state} slot={requested_slot or 'auto'} keys_configured={len(keys)} "
            f"worker_remaining={eff_worker_rem} slot_worker_remaining={slot_w_view} "
            f"qwen_remaining={st['qwen_total_remaining']} "
            f"slot_counts={st['slot_counts']} cooldowns={st['cooldowns']}"
        )
        return 0 if state == "READY" else 4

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
        max_tokens = args.max_tokens if args.max_tokens > 0 else default_max_tokens(model)
        requested_slot = args.slot or slot_from_env()
        messages = build_messages(task, system=args.system, plan_file=args.plan or None,
                                  context_files=args.context,
                                  max_context_chars=args.max_context_chars)
    except WorkerError as exc:
        print(f"NIM_WORKER_ERROR: {exc}", file=sys.stderr)
        return 1

    if args.dry_run:
        messages = with_budget_note(messages, requested_slot or None)
        available = [i + 1 for i in range(len(keys))]
        print(f"DRY_RUN: profile={args.profile} model={model} slot={requested_slot or 'auto'} "
              f"keys_available={available} prompt_chars={len(messages[-1]['content'])} "
              f"max_tokens={max_tokens} thinking_enabled={thinking_enabled(model)} "
              f"budget_aware={requested_slot or 'auto'} plan={args.plan or 'none'}")
        return 0

    resolved_slot = requested_slot
    try:
        slot, key = resolve_slot(keys, requested_slot)
        resolved_slot = slot
        messages = with_budget_note(messages, slot)
        payload = build_request_payload(model, messages, max_tokens=max_tokens,
                                        temperature=args.temperature)
        t0 = time.time()
        data = call_worker(key, slot, payload, timeout=args.timeout)
        retried_without_thinking = False
        try:
            text, reasoning, usage = parse_worker_response(data, expect_json=args.expect_json)
        except WorkerError as exc:
            if not _is_thinking_truncation_error(str(exc)):
                raise
            print(f"nim worker: {_safe_error(str(exc))}; retrying once with thinking disabled",
                  file=sys.stderr, flush=True)
            retried_without_thinking = True
            data = call_worker(key, slot, thinking_disabled_retry_payload(payload), timeout=args.timeout)
            text, reasoning, usage = parse_worker_response(data, expect_json=args.expect_json)
    except WorkerOfflineError as exc:
        _log_worker_usage(slot=resolved_slot, profile=args.profile, model=model, ok=False, elapsed_s=0.0, reasoning_tokens=None)
        print(f"NIM_WORKER_OFFLINE: {_safe_error(str(exc))} — skip the worker for now and do this task yourself.", file=sys.stderr)
        return 4
    except WorkerError as exc:
        _log_worker_usage(slot=resolved_slot, profile=args.profile, model=model, ok=False, elapsed_s=0.0, reasoning_tokens=None)
        print(f"NIM_WORKER_ERROR: {_safe_error(str(exc))}", file=sys.stderr)
        return 1
    elapsed = round(time.time() - t0, 2)
    usage_details = usage.get("completion_tokens_details") if isinstance(usage, dict) else None
    reasoning_tokens = usage_details.get("reasoning_tokens") if isinstance(usage_details, dict) else None
    _log_worker_usage(slot=slot, profile=args.profile, model=model, ok=True, elapsed_s=elapsed, reasoning_tokens=reasoning_tokens)
    meta = {
        "profile": args.profile,
        "model": model,
        "slot": slot,
        "elapsed_s": elapsed,
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "thinking_enabled": thinking_enabled(model),
        "retried_without_thinking": retried_without_thinking,
        "reasoning_chars": len(reasoning),
        "reasoning_tokens": reasoning_tokens,
    }
    if args.report:
        print(json.dumps(meta, sort_keys=True), file=sys.stderr)
    else:
        print(
            f"NIM_WORKER model={model} slot={slot} elapsed={elapsed:.2f}s "
            f"tokens={usage.get('completion_tokens', '?')} reasoning_tokens={reasoning_tokens if reasoning_tokens is not None else 0}",
            file=sys.stderr,
        )
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
