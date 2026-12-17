#!/usr/bin/env python3
"""nim_critic.py — Qwen vision+code pre-render second critic with waitlist + RPM guard.

Default model: `qwen/qwen4-35b-a3b` (NVIDIA NIM). It receives the project narration,
autokey/set builder code (+ compact camera specs) and the fresh 2x2 smoke sheets,
then returns strict JSON:

    {"verdict": "PASS"|"FAIL", "blocking_defects": [...], "notes": [...]}

Why this exists: deterministic `preflight.py`/`gate.py` catch schema and contract
violations, but they cannot see a stiff frame or an unreadable hook. Qwen is an
additional veto, never a replacement. It fails closed on missing keys, timeout,
429 exhaustion, truncated output or invalid JSON.

Rate-limit / waitlist coordination:
  * single-flight non-blocking `flock` lock — a second caller immediately prints
    `WAITLISTED: qwen critic is busy reviewing <slug>` and makes ZERO API calls
  * GitHub Actions in-progress-run check (older run wins; younger run waitlists)
  * 25 RPM ceiling (2.4s minimum spacing + rolling 60s window cap)
  * 429/5xx backoff; the second key is only a fallback when the first fails

Exit codes:
  0 PASS (or WAITLISTED with --allow-waitlist)
  1 FAIL / fail-closed critic error (invalid JSON, timeout, auth/API failure)
  3 WAITLISTED (another review is already using the critic slot)

Secrets:
  Reads `NVIDIA_API_KEY` (+ optional `NVIDIA_API_KEY_2`) from the environment or
  the gitignored repo-local `.env`. Key values are NEVER printed or written to reports.
"""
from __future__ import annotations

import argparse
import base64
import datetime as _dt
import fcntl
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import ship_check  # noqa: E402

NIM_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
DEFAULT_MODEL = "qwen/qwen4-35b-a3b"
MAX_RPM = 25
MIN_SPACING_S = 60.0 / MAX_RPM  # 2.4s
RATE_STATE_DIR = ROOT / "out" / "qwen-critic"
LOCK_PATH = RATE_STATE_DIR / "critic.lock"
BUSY_PATH = RATE_STATE_DIR / "busy.json"
RATE_PATH = RATE_STATE_DIR / "rate.json"
REPORT_DIR = ROOT / "out" / "qwen-critic"
MAX_IMAGES = 6
MAX_IMAGE_SIDE = 1100
MAX_TOKENS = 8192

SYSTEM_PROMPT = """You are a strict pre-render critic for vertical Minecraft Shorts.
You must inspect BOTH the supplied 2x2 annotated smoke sheets (visual frames) AND the code/narration.
Return ONLY a JSON object, no markdown fences, matching exactly:
{"verdict":"PASS"|"FAIL","blocking_defects":[{"shot":"01","issue":"...","fix":"..."}],"notes":["..."]}
Rules:
- FAIL only for real blocking defects that would hurt the shipped short: narration/video mismatch (named object/person/action missing or unreadable at its word), empty/wrong/stale frames, characters missing/cut off, broken or backward framing, camera over-zoomed so tightly in the hook/first 3 seconds that the premise/hook is unreadable, unintentional stiff/frozen/statue acting, continuity/teleport/prop errors, unsafe or off-brand content, or code that clearly contradicts the visible frames.
- Pay special attention to the first 3 seconds (hook clarity) and excessive zoom/cropping. A readable medium/two-shot hook is preferred over an extreme closeup unless clearly intentional and readable.
- Do not fail on minor taste, stylistic nitpicks, or things you cannot verify from the frames/code.
- Every blocking defect must name the shot when possible and give a concrete fix.
- If there are no blocking defects, verdict MUST be "PASS" and blocking_defects MUST be [].
- If verdict is "FAIL", blocking_defects MUST contain at least one concrete defect.
"""


# --------------------------------------------------------------------------- secrets / env
def _load_dotenv() -> None:
    """Load repo-local gitignored .env without overriding real environment variables."""
    p = ROOT / ".env"
    if not p.is_file():
        return
    try:
        for raw in p.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v
    except Exception:
        # Never surface .env contents or parse errors that could echo a key.
        pass


def _api_keys() -> list[str]:
    _load_dotenv()
    keys = []
    for name in ("NVIDIA_API_KEY", "NVIDIA_API_KEY_2"):
        val = (os.environ.get(name) or "").strip()
        if val and val not in keys:
            keys.append(val)
    return keys


# --------------------------------------------------------------------------- waitlist / rate limit
def _utc_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _read_busy_slug() -> str:
    try:
        data = json.loads(BUSY_PATH.read_text(encoding="utf-8"))
        return str(data.get("slug") or "another short")
    except Exception:
        return "another short"


def _print_waitlisted(slug: str) -> None:
    print(f"WAITLISTED: qwen critic is busy reviewing {slug}")


def _api_get_json(url: str, headers: dict, timeout: float):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _run_critic_step_busy(repo: str, run_id: str, headers: dict, timeout: float) -> bool:
    """True only while this GitHub run is actually executing a Qwen critic step.

    A long render job that already passed its critic step must NOT make newer runs
    waitlist (and skip review), so inspect job steps rather than trusting workflow status.
    """
    url = f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/jobs?per_page=50"
    try:
        data = _api_get_json(url, headers, timeout)
    except Exception:
        return False  # best-effort; local single-flight lock still guards same-runner cases
    for job in data.get("jobs") or []:
        for step in job.get("steps") or []:
            name = str(step.get("name") or "").lower()
            if ("qwen" in name or "critic" in name) and str(step.get("status") or "").lower() == "in_progress":
                return True
    return False


def _github_older_critic_busy(slug: str, timeout: float = 10.0) -> str | None:
    """In GitHub Actions, if an older in-progress run is actively running its critic, waitlist without calling NIM."""
    if os.environ.get("GITHUB_ACTIONS", "").lower() != "true":
        return None
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    own_run = str(os.environ.get("GITHUB_RUN_ID") or "")
    if not token or not repo or not own_run:
        return None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "kmanincraft-qwen-critic",
    }
    for wf in ("qwen-critic.yml", "render-chunked-tts.yml", "render.yml"):
        url = f"https://api.github.com/repos/{repo}/actions/workflows/{urllib.parse.quote(wf)}/runs?status=in_progress&per_page=30"
        try:
            data = _api_get_json(url, headers, timeout)
        except Exception:
            continue  # best-effort coordination; never leak headers/token
        for run in data.get("workflow_runs") or []:
            rid = str(run.get("id") or "")
            if not rid or rid == own_run:
                continue
            try:
                older = int(rid) < int(own_run)
            except ValueError:
                older = str(run.get("created_at") or "") < str(run.get("updated_at") or "")
            if not older or not _run_critic_step_busy(repo, rid, headers, timeout):
                continue
            title = str(run.get("display_title") or run.get("name") or "another short")
            return title or slug
    return None


def _wait_rate_slot() -> None:
    """Block until a new NVIDIA API call fits the 25 RPM budget, then record it."""
    RATE_STATE_DIR.mkdir(parents=True, exist_ok=True)
    while True:
        now = time.time()
        stamps = []
        try:
            data = json.loads(RATE_PATH.read_text(encoding="utf-8"))
            if isinstance(data, list):
                stamps = [float(x) for x in data if isinstance(x, (int, float))]
        except Exception:
            stamps = []
        stamps = [t for t in stamps if now - t < 60.0]
        wait = 0.0
        if stamps:
            # 1) minimum spacing between calls
            wait = max(wait, MIN_SPACING_S - (now - max(stamps)))
            # 2) rolling 60s ceiling with 2-call safety margin
            if len(stamps) >= MAX_RPM - 2:
                wait = max(wait, 60.0 - (now - min(stamps)) + 0.15)
        if wait <= 0.01:
            stamps.append(now)
            try:
                RATE_PATH.write_text(json.dumps(stamps), encoding="utf-8")
            except Exception:
                pass
            return
        time.sleep(min(wait, 5.0))


# --------------------------------------------------------------------------- inputs
def _resolve_project(arg: str) -> tuple[str, Path]:
    slug, _comp = ship_check.resolve_slug(arg)
    return slug, ROOT / "projects" / slug


def _natural_key(p: Path):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def _sheet_files(slug: str, audit_dir: Path | None) -> list[Path]:
    d = audit_dir or (ROOT / "out" / "smoke" / slug)
    if not d.is_dir():
        return []
    files = sorted([p for p in d.glob("sheet*.png") if p.is_file()], key=_natural_key)
    # Also accept other 2x2 / contact sheet names, but avoid per-shot raw tiles.
    if not files:
        files = sorted([p for p in d.glob("*.png") if re.search(r"(sheet|contact)", p.name, re.I)], key=_natural_key)
    return files


def _encode_sheet(path: Path) -> tuple[str, int, int, int] | None:
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as im:
            im = im.convert("RGB")
            im.thumbnail((MAX_IMAGE_SIDE, MAX_IMAGE_SIDE))
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=78, optimize=True)
            raw = buf.getvalue()
            w, h = im.size
            return base64.b64encode(raw).decode("ascii"), w, h, len(raw)
    except Exception:
        return None


def _read_text(path: Path, limit: int = 24000) -> str:
    if not path.is_file():
        return ""
    try:
        txt = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""
    if len(txt) > limit:
        return txt[:limit] + f"\n... [truncated {len(txt) - limit} chars]"
    return txt


def _camera_summary(proj: Path) -> str:
    p = proj / "anim" / "autokey.json"
    if not p.is_file():
        return ""
    try:
        ak = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return ""
    out = {}
    for sid, s in (ak.get("shots") or {}).items():
        if isinstance(s, dict):
            cam = s.get("cam") or {}
            keys = {k: cam.get(k) for k in ("shot", "move", "subject", "size", "sizeTo", "fov", "fovTo", "azimuth", "azimuthTo", "elevation", "elevationTo", "headroom", "reveal", "allow_zoom", "shots") if k in cam}
            out[str(sid)] = keys
    try:
        return json.dumps(out, ensure_ascii=False, separators=(",", ":"))
    except Exception:
        return ""


def build_payload(slug: str, proj: Path, model: str, audit_dir: Path | None = None,
                  max_images: int = MAX_IMAGES, max_tokens: int = MAX_TOKENS) -> tuple[dict, dict]:
    sheets = _sheet_files(slug, audit_dir)[:max_images]
    if not sheets:
        raise RuntimeError(f"no smoke sheets found for '{slug}' under out/smoke/{slug}/ (run smoke_render.mjs first)")
    images = []
    image_info = []
    for p in sheets:
        enc = _encode_sheet(p)
        if enc is None:
            raise RuntimeError(f"could not read/encode smoke sheet {p} (Pillow missing or bad image)")
        b64, w, h, nbytes = enc
        images.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}})
        image_info.append({"file": str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p), "width": w, "height": h, "bytes": nbytes})

    code_paths = [
        proj / "narration.md",
        proj / "anim" / "build_autokey.py",
        proj / "sets" / "build_sets.py",
        proj / "review.md",
    ]
    code_sections = []
    budget = 70000
    for p in code_paths:
        txt = _read_text(p, limit=min(26000, budget))
        if not txt:
            continue
        budget -= len(txt)
        rel = str(p.relative_to(ROOT))
        code_sections.append(f"===== {rel} =====\n{txt}")
        if budget <= 0:
            break
    cam_json = _camera_summary(proj)
    if cam_json:
        code_sections.append("===== anim/autokey.json (camera specs per shot) =====\n" + cam_json)

    user_text = (
        f"Project: {slug}\n"
        f"Smoke sheets attached: {len(images)} JPEG(s), in order: "
        + ", ".join(i["file"] for i in image_info)
        + "\nEach sheet is an annotated 2x2 contact sheet with shot id, frame, spoken narration above tiles, and event anchors.\n"
        "Critique BOTH the visual frames and the code/narration below. Remember: first 3 seconds = hook; reject unreadable over-zoom or stiff frames, but PASS if no blocking defects.\n\n"
        + "\n\n".join(code_sections)
    )
    content = [{"type": "text", "text": user_text}, *images]
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": content},
        ],
        "temperature": 0.1,
        "max_tokens": int(max_tokens),
        "response_format": {"type": "json_object"},
        "stream": False,
    }
    meta = {"images": image_info, "text_chars": len(user_text), "code_files": [str(p.relative_to(ROOT)) for p in code_paths if p.is_file()]}
    return payload, meta


# --------------------------------------------------------------------------- API / JSON
class CriticError(RuntimeError):
    pass


def _request_once(api_key: str, payload: dict, timeout: float) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        NIM_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "kmanincraft-qwen-critic",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _http_error_detail(exc: urllib.error.HTTPError) -> str:
    """Return a short, safe error message (never headers or credentials)."""
    try:
        raw = exc.read().decode("utf-8", errors="replace")
    except Exception:
        raw = ""
    raw = re.sub(r"nvapi-[A-Za-z0-9_\-]+", "[redacted]", raw)
    raw = re.sub(r"\s+", " ", raw).strip()
    return f"HTTP {exc.code}" + (f": {raw[:400]}" if raw else "")


def call_with_fallback(keys: list[str], payload: dict, timeout: float) -> tuple[dict, int]:
    """Call NIM with 429/5xx backoff; second key only used if the primary exhausts/fails."""
    if not keys:
        raise CriticError("NVIDIA_API_KEY not configured (set GitHub secret or gitignored .env)")
    last_err = "unknown error"
    for ki, key in enumerate(keys):
        max_attempts = 4 if ki == 0 else 3
        for attempt in range(max_attempts):
            _wait_rate_slot()
            try:
                return _request_once(key, payload, timeout), ki
            except urllib.error.HTTPError as exc:
                code = exc.code
                detail = _http_error_detail(exc)
                last_err = detail
                if code == 429:
                    retry_after = 0.0
                    try:
                        retry_after = float(exc.headers.get("Retry-After") or 0)
                    except Exception:
                        retry_after = 0.0
                    if attempt < max_attempts - 1:
                        delay = max(retry_after, min(45.0, 5.0 * (2 ** attempt)))
                        print(f"nim critic: 429 rate-limited, backing off {delay:.1f}s (attempt {attempt + 1}/{max_attempts})", file=sys.stderr, flush=True)
                        time.sleep(delay)
                        continue
                    break  # fall through to second key if available
                if code in (401, 403):
                    break  # auth failure on this key -> fallback key only
                if 500 <= code < 600:
                    if attempt < max_attempts - 1:
                        delay = min(30.0, 3.0 * (2 ** attempt))
                        print(f"nim critic: HTTP {code}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                        time.sleep(delay)
                        continue
                    break
                raise CriticError(f"NIM API error: {detail}")
            except (TimeoutError, urllib.error.URLError, OSError) as exc:
                last_err = f"network/timeout: {type(exc).__name__}"
                if attempt < max_attempts - 1:
                    delay = min(20.0, 2.5 * (2 ** attempt))
                    print(f"nim critic: {last_err}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                    time.sleep(delay)
                    continue
                break
            except json.JSONDecodeError as exc:
                raise CriticError(f"invalid JSON from NIM API envelope: {exc}")
    raise CriticError(f"NIM API request failed after retries: {last_err}")


def parse_critic_response(data: dict) -> dict:
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        raise CriticError("NIM response has no choices")
    ch = choices[0] or {}
    finish = str(ch.get("finish_reason") or "")
    if finish == "length":
        raise CriticError("NIM response was truncated (finish_reason=length); failing closed")
    msg = ch.get("message") or {}
    content = msg.get("content")
    if not isinstance(content, str) or not content.strip():
        raise CriticError("NIM response content is empty/null (reasoning-only or truncated); failing closed")
    raw = content.strip()
    # Strict JSON; tolerate only surrounding code fences, never prose garbage.
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)
    try:
        parsed = json.loads(raw)
    except Exception:
        m = re.search(r"\{.*\}", raw, re.S)
        if not m:
            raise CriticError("critic returned invalid JSON (no JSON object found); failing closed")
        try:
            parsed = json.loads(m.group(0))
        except Exception as exc:
            raise CriticError(f"critic returned invalid JSON ({exc}); failing closed")
    if not isinstance(parsed, dict):
        raise CriticError("critic JSON is not an object; failing closed")
    verdict = str(parsed.get("verdict") or "").upper()
    if verdict not in ("PASS", "FAIL"):
        raise CriticError(f"critic JSON verdict must be PASS or FAIL, got {parsed.get('verdict')!r}; failing closed")
    defects = parsed.get("blocking_defects")
    if not isinstance(defects, list):
        raise CriticError("critic JSON blocking_defects must be a list; failing closed")
    norm_defects = []
    for d in defects:
        if isinstance(d, str) and d.strip():
            norm_defects.append({"shot": "", "issue": d.strip(), "fix": ""})
        elif isinstance(d, dict):
            issue = str(d.get("issue") or d.get("defect") or d.get("problem") or "").strip()
            if issue:
                norm_defects.append({
                    "shot": str(d.get("shot") or d.get("shot_id") or "").strip(),
                    "issue": issue,
                    "fix": str(d.get("fix") or d.get("suggestion") or "").strip(),
                })
    if verdict == "PASS" and norm_defects:
        raise CriticError("critic returned PASS with non-empty blocking_defects; failing closed")
    if verdict == "FAIL" and not norm_defects:
        raise CriticError("critic returned FAIL with no blocking_defects; failing closed")
    notes = parsed.get("notes")
    if isinstance(notes, str):
        notes = [notes]
    elif not isinstance(notes, list):
        notes = []
    notes = [str(n) for n in notes if str(n).strip()]
    usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
    return {
        "verdict": verdict,
        "blocking_defects": norm_defects,
        "notes": notes,
        "finish_reason": finish,
        "usage": {k: usage.get(k) for k in ("prompt_tokens", "completion_tokens", "total_tokens") if k in usage},
    }


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description="Qwen vision+code pre-render second critic with waitlist/RPM guard.")
    ap.add_argument("project", help="Project slug or Remotion composition id")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--audit-dir", default="", help="Override smoke sheet directory (default: out/smoke/<slug>)")
    ap.add_argument("--max-images", type=int, default=MAX_IMAGES)
    ap.add_argument("--timeout", type=float, default=120.0, help="HTTP timeout seconds per request")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS, help=f"Completion token budget (default: {MAX_TOKENS})")
    ap.add_argument("--allow-waitlist", action="store_true", help="Exit 0 after printing WAITLISTED (still skips API)")
    ap.add_argument("--dry-run", action="store_true", help="Validate inputs/lock and build payload without calling NIM")
    args = ap.parse_args()

    slug, proj = _resolve_project(args.project)
    audit_dir = Path(args.audit_dir) if args.audit_dir else None

    # Cross-session GitHub coordination before touching the local lock/API.
    busy = _github_older_critic_busy(slug)
    if busy:
        _print_waitlisted(busy)
        return 0 if args.allow_waitlist else 3

    RATE_STATE_DIR.mkdir(parents=True, exist_ok=True)
    lock_fd = open(LOCK_PATH, "a+")
    have_lock = False
    try:
        try:
            fcntl.flock(lock_fd.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            have_lock = True
        except BlockingIOError:
            _print_waitlisted(_read_busy_slug())
            return 0 if args.allow_waitlist else 3

        # We own the single-flight critic slot. Publish owner for waitlisted callers.
        try:
            BUSY_PATH.write_text(json.dumps({
                "slug": slug, "pid": os.getpid(), "started": _utc_now(),
            }), encoding="utf-8")
        except Exception:
            pass

        t0 = time.time()
        try:
            payload, meta = build_payload(slug, proj, args.model, audit_dir=audit_dir, max_images=args.max_images, max_tokens=args.max_tokens)
        except Exception as exc:
            print(f"CRITIC_ERROR: {slug}: {exc}", file=sys.stderr)
            return 1

        if args.dry_run:
            print(
                f"DRY_RUN: {slug}: {len(meta['images'])} image(s), {meta['text_chars']} text chars, "
                f"{len(meta['code_files'])} code file(s), model={args.model}, keys_present={len(_api_keys())}"
            )
            for im in meta["images"]:
                print(f"  image {im['file']} {im['width']}x{im['height']} {im['bytes']}B")
            return 0

        keys = _api_keys()
        try:
            data, key_idx = call_with_fallback(keys, payload, args.timeout)
            result = parse_critic_response(data)
        except CriticError as exc:
            print(f"CRITIC_ERROR: {slug}: {exc}", file=sys.stderr)
            return 1

        report = {
            "slug": slug,
            "model": args.model,
            "timestamp": _utc_now(),
            "elapsed_s": round(time.time() - t0, 2),
            "key_index": key_idx,
            "images": meta["images"],
            "code_files": meta["code_files"],
            **result,
        }
        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        try:
            (REPORT_DIR / f"{slug}.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        except Exception:
            pass

        verdict = result["verdict"]
        if verdict == "PASS":
            print(f"QWEN_CRITIC PASS: {slug} ({len(meta['images'])} sheet(s), {report['elapsed_s']}s)")
            for n in result["notes"][:5]:
                print(f"  note: {n}")
            return 0
        print(f"QWEN_CRITIC FAIL: {slug} — {len(result['blocking_defects'])} blocking defect(s) ({report['elapsed_s']}s)")
        for d in result["blocking_defects"]:
            shot = f"[{d['shot']}] " if d["shot"] else ""
            fix = f" (fix: {d['fix']})" if d["fix"] else ""
            print(f"  - {shot}{d['issue']}{fix}")
        return 1
    finally:
        try:
            if have_lock:
                fcntl.flock(lock_fd.fileno(), fcntl.LOCK_UN)
        except Exception:
            pass
        try:
            lock_fd.close()
        except Exception:
            pass
        try:
            if have_lock and BUSY_PATH.exists():
                BUSY_PATH.unlink()
        except Exception:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
