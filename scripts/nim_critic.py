#!/usr/bin/env python3
"""nim_critic.py — Qwen vision+code pre-render second critic with waitlist + RPM guard.

Default model: `qwen/qwen4-35b-a3b` (NVIDIA NIM). It receives the project narration,
autokey/set builder code (+ compact camera specs) and the fresh 2x2 smoke sheets,
then returns strict JSON:

    {"verdict": "PASS"|"FAIL",
     "reference_floor": {"studied_reference": true, "at_or_above_reference": true,
                         "premise_specificity": "...", "causal_act": "...",
                         "setup_payoff": "...", "earned_payoff": "...", "comparison": "..."},
     "devils_advocate": "strongest honest case AGAINST passing this film",
     "evidence": [{"shot": "01", "observation": "what is visibly on screen"}],
     "blocking_defects": [...], "notes": [...]}

The prompt embeds the canonical owner reference standard
(`docs/retention/WHOLESOME-STORY-CRAFT.md`), the owner post-mortem and the reference
narration. A PASS is rejected unless the critic studied that reference, judged the
story premise, causal act and payoff equal to or better than it, wrote a substantive
`devils_advocate` case against passing, and cited at least three concrete evidence
entries from distinct shots. Generic or below-reference ideas are always a FAIL
(blocking defect shot `STORY`).

Thinking / RPM policy: Qwen thinks before answering but with deliberately low effort
(`reasoning_effort="low"`) and a brief-reasoning prompt so it verifies the frames
instead of rushing, without burning the full token budget. Every request is injected
with the live secret-free shared RPM budget from `nim_ratelimit.budget_line("qwen")`.
Batch output is still strict fail-closed JSON; truncated or empty content is rejected.

Why this exists: deterministic `preflight.py`/`gate.py` catch schema and contract
violations, but they cannot see a stiff frame or an unreadable hook. Qwen is an
additional veto, never a replacement. It fails closed on missing keys, timeout,
429 exhaustion, truncated output or invalid JSON.

Rate-limit / waitlist coordination:
  * single-flight non-blocking `flock` lock — a second caller immediately prints
    `WAITLISTED: qwen critic is busy reviewing <slug>` and makes ZERO API calls
  * GitHub Actions in-progress-run check (older run wins; younger run waitlists)
  * shared per-key rolling-window limiter (`nim_ratelimit.py`): Qwen gets 25 RPM
    role cap (2.4s minimum spacing) inside a 28 RPM hard per-key ceiling shared
    with mini workers (workers are capped at 8 RPM/key, 16 total)
  * 429/5xx backoff records a shared per-key cooldown; second key is only a
    fallback when the first fails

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
import nim_ratelimit as nrl  # noqa: E402

NIM_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
DEFAULT_MODEL = "qwen/qwen4-35b-a3b"
MAX_RPM = 25
MIN_SPACING_S = 60.0 / MAX_RPM  # 2.4s
RATE_STATE_DIR = ROOT / "out" / "qwen-critic"
LOCK_PATH = RATE_STATE_DIR / "critic.lock"
BUSY_PATH = RATE_STATE_DIR / "busy.json"
RATE_PATH = RATE_STATE_DIR / "rate.json"
REPORT_DIR = ROOT / "out" / "qwen-critic"
# NVIDIA NIM content safety rejects requests carrying 5+ images with HTTP 422
# ("input rejected by content safety screening"). Keep every request at <=4 sheets
# and audit all sheets in batches instead of truncating the film.
MAX_IMAGES = 0                 # total sheet limit (0 = audit every sheet)
MAX_IMAGES_PER_CALL = 4
MAX_IMAGE_SIDE = 1600
MAX_TOKENS = 8192
BATCH_MAX_TOKENS = 6144        # cap per vision batch so low-effort thinking has room to finish JSON

SYSTEM_PROMPT = """You are a strict, adversarial pre-render critic for vertical Minecraft Shorts.
You must use BOTH the supplied visual audit of every 2x2 annotated smoke sheet (your vision batches) AND the code/narration.
All smoke sheets are reviewed in visual batches of at most four sheets; the complete batch observations and defects are included in the user message as the binding visual record. Do not invent visual claims beyond those batch reports.
You are ALSO the story-quality gate. A film may NEVER PASS if its story idea is generic, below average, or below the owner-approved reference.

DO NOT BE A YESMAN:
- Your default stance is skepticism. A wrong PASS wastes the owner's render budget and ships a weak film; a wrong FAIL only costs one revision.
- Do not reward effort, good intentions, a clever premise in the narration, or "it mostly works". Judge ONLY what is actually visible in the attached sheets and what the code/narration actually executes.
- Before deciding PASS, build the strongest honest case AGAINST passing this film, then try to refute each objection with concrete on-screen proof. If any objection survives, verdict MUST be FAIL.
- Never invent praise or evidence you cannot point to in a specific shot tile. "Looks good", "fine", "none" are NOT valid answers.
- A PASS without concrete shot-cited visual proof for the premise, the costly causal act, and the earned payoff is invalid.

THINK FIRST, BRIEFLY (RPM DISCIPLINE):
- Silently identify the decisive story/visual checks and verify them against the batch record/code, then commit to the verdict and emit JSON.
- Hard internal-reasoning limit: about 80-100 words total. Do NOT re-litigate, draft prose alternatives, or repeat evidence; once the verdict is clear, STOP thinking and output the strict JSON immediately.
- Every call spends scarce shared NIM RPM (hard 28 RPM/key across roles, Qwen cap 25 RPM). Do not speculate or pad; never waste RPM on filler.

REFERENCE FLOOR (non-negotiable — ALL 6 bundles in topics/in-this-town/reference/):
The floor is NOT just one film — it combines ALL 6 approved references included below:
- docs/REFERENCE_BASELINE_CARD.md (compact 6-reference baseline card)
- "In This Town, Everyone Gets a Flower Except Me" (71% stayed to watch: earned outsider -> costly rescue -> witnessed -> mud washed off at max vulnerability -> proportionate mercy -> homecoming)
- "Monster Village Part 1", "Creeper Parents" (real vanilla mob anatomy: creepers have NO arms!), "Enderman Parents" (20k-24k hits: bright Frame-0 paradox, new situation every ~8s)
- "Gary overslept" (1.1M views: 1.80s median shot, bright Frame 0, 8 interlocking setup->payoff callbacks)
- "The Player Who Sold Everything For A Zombie" / MAKING_A_VIDEO_THAT_IS_NOT_BORING.md (Film #4 mandatory handbook: Level 3-4 acting, 7-step verb plan, phone test, upright tinted hero props at 10-18% height, 5-beat handoffs, burst allowlist)
Study them before judging.
A story is AT OR ABOVE the reference floor ONLY if ALL of these are true in the narration AND visible in the frames:
1. SPECIFIC PREMISE: one concrete, visual, original idea in a single sentence (specific character + specific visible obstacle), not a generic "sad/kind kid learns a lesson", not a copy of the reference or an existing film's plot/prop/lines.
2. ACTIVE TRYING AND COST: the hero visibly tries and makes a costly, risky CAUSAL ACT in the final third that directly causes the resolution. Suffering, being nice, giving, or waiting is NOT an act.
3. SETUP -> PAYOFF: the key object/place/line/relationship is planted early and paid off in the finale; every return, change, gift, and community reaction has an on-screen cause and witness; no off-screen reversal, no told excuse, no random villager joy, no convenient lucky prop or rescue.
4. EARNED PAYOFF: the ending is earned, not forced. No "YAY we sorted it out" happiness, no unprompted return/forgiveness, no reward bigger than the act. Mercy may be freely given, but it must be proportionate and caused by what the hero did.
5. IDENTITY / VULNERABILITY CLIMAX: the hero's protection/secret/disguise/status is stripped or tested at maximum vulnerability before the earned response.
6. REAL WORLD & STAGEABLE CRAFT (Film #4 handbook): >= 2 DISTINCT base zones (NOT `square-day/square-night/square-dawn` reskins!), real engine mobs only (NO fake box-prop hero mobs like `snow_golem`, NO creeper arms, NO unbuilt wearables like quilted/wool suits or measuring tape), NO Level-0 surreal/contradictory lines ("books screaming", "cat had opinions", "tripped" while standing upright), upright visible tinted hero props (never buried/edge-on), and zero random particle burst spam.
Compare the submitted story to the 6-reference baseline honestly. If a viewer played it right next to Flower, Film #4, or the 20k+ hits, would it feel equal or better? If the premise, causal act, location variety, stageability, or payoff is weaker, vague, cliché, single-zone, unearned, or generic, verdict MUST be "FAIL".

You must also inspect the visual frames for real blocking defects: narration/video mismatch (named object/person/action missing or unreadable at its word), empty/wrong/stale frames, characters missing/cut off, broken or backward framing, camera over-zoomed so tightly in the hook/first 3 seconds that the premise/hook is unreadable, boring static 0-3s first frame (two statues talking with no motion/prop/FX), Jesus-walking on open water instead of wading `y=-0.55` with splash entry, missing `raw.eyelids` on blink/squint lines, fake confetti/bounce explosions instead of real swell/white/flash/debris `make_boom` + persistent craters/ruins on the next shot, broken visual+audio loop seams when the ending loops, camera clipping inside heads/blocks/lantern glare, owl-neck stares, unintentional stiff/frozen/dead-tail acting, continuity/teleport/prop errors, unsafe or off-brand content, or code that clearly contradicts the visible frames.

Return ONLY a JSON object, no markdown fences, matching exactly:
{"verdict":"PASS"|"FAIL","reference_floor":{"studied_reference":true|false,"at_or_above_reference":true|false,"premise_specificity":"...","causal_act":"...","setup_payoff":"...","earned_payoff":"...","comparison":"..."},"devils_advocate":"...","evidence":[{"shot":"01","observation":"..."}],"blocking_defects":[{"shot":"01","issue":"...","fix":"..."}],"notes":["..."]}
Rules:
- reference_floor is REQUIRED and must be honest. studied_reference must be true only after using the supplied reference documents/narration. at_or_above_reference must be false whenever any of the five floor criteria fails or the idea is generic/below the reference.
- devils_advocate is REQUIRED for every verdict: write the strongest honest case AGAINST passing this film — 2-4 specific objections a harsh viewer would raise about story, hook, frames, continuity, pacing, or payoff. On PASS it must be a substantive argument (at least 12 words, never "none", "n/a", or "looks good") and the film must survive every objection with concrete evidence and zero blocking defects.
- evidence is REQUIRED for every verdict and MUST be shot-cited: cite specific shot ids/frames you actually inspected and describe what is visibly on screen (characters, props, action, framing) rather than restating narration. A PASS requires at least 3 evidence entries from 3 DISTINCT shots covering the visible premise/setup, the costly causal act, and the earned payoff/proof. If you cannot cite 3 distinct shots of visible proof, verdict MUST be FAIL.
- PASS is allowed ONLY when studied_reference is true AND at_or_above_reference is true AND the five floor fields are concrete and non-empty AND devils_advocate is substantive AND evidence has >=3 valid distinct-shot entries AND there are zero blocking defects.
- If the story idea is below the reference, FAIL with a concrete blocking_defect (shot "STORY") naming the exact premise/act/payoff failure and the fix.
- Every blocking visual defect reported in ANY visual audit batch is binding. If the batch reports contain any defect, verdict MUST be FAIL and blocking_defects MUST include that defect (with shot and fix).
- Evidence may cite only shots that actually appear in the visual batch observations; cite the on-screen observation from the batch report rather than inventing new detail.
- Do not fail on minor taste, stylistic nitpicks, or things you cannot verify from the frames/code.
- Every blocking defect must name the shot when possible and give a concrete fix.
- If there are no blocking defects (and the reference floor + evidence pass), verdict MUST be "PASS" and blocking_defects MUST be [].
- If verdict is "FAIL", blocking_defects MUST contain at least one concrete defect.
"""


BATCH_SYSTEM_PROMPT = """You are a strict, adversarial visual auditor for vertical Minecraft Shorts.
You will receive a batch of at most four annotated 2x2 smoke sheets plus the spoken narration.
Inspect EVERY tile on every attached sheet. Compare what is visibly on screen to the narration.
Look for real blocking visual defects: wrong/empty/stale frames, a named person/object/action missing
or unreadable at its word, characters or heads cut off/broken/backward framing, hook (first 3s)
over-zoom or boring static first frame making the premise unreadable, actors Jesus-walking on water
instead of wading, missing eyelid blinks on squint/shut lines, fake confetti/bounce booms or vanished
craters/ruins on the next shot, camera clipping inside heads/blocks/lantern glare, stiff/frozen/dead-tail
acting, teleport/continuity/prop errors, or unsafe/off-brand content. Do not invent praise or evidence
you cannot see in a specific tile.
THINK FIRST, BRIEFLY (RPM DISCIPLINE):
- Silently do ONE quick scan: for each attached sheet, note one concrete visible fact per shot and only clear narration mismatches. Then emit the JSON.
- Hard internal-reasoning limit: about 60 words total. Do NOT enumerate every tile in prose, re-check frames, debate style, or draft alternatives. Once you see the defects, STOP thinking and output the strict JSON immediately.
- Every call spends scarce shared NIM RPM (hard 28 RPM/key across roles, Qwen cap 25 RPM). Do not speculate or pad; never waste RPM on filler.

Return ONLY a JSON object, no markdown fences, matching exactly:
{"observations":[{"shot":"01","observation":"what is visibly on screen in that shot"}],"defects":[{"shot":"01","issue":"concrete blocking visual defect","fix":"concrete fix"}],"notes":["..."]}
Rules:
- observations MUST include at least one concrete entry per attached sheet/group of tiles; cite actual shot ids shown on the tiles; each observation must be at least 4 words describing visible characters, props, action, framing.
- defects lists ONLY blocking visual defects that require a fix before render. If there are none, defects MUST be [].
- do not cite shots that are not in the attached sheets; do not restate narration as if it were visual evidence.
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
    for name in ("NVIDIA_API_KEY", "NVIDIA_API_KEY_2", "NVIDIA_API_KEY_3"):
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


def _wait_rate_slot(key_index: int = 0) -> None:
    """Block until a Qwen call fits the shared per-key budget, then record it.

    Uses the same rolling-window ledger as `nim_worker.py` so workers and the Qwen
    critic can never combine past the 30 RPM per-key NIM ceiling (28 RPM hard cap).
    """
    nrl.acquire("qwen", int(key_index) + 1)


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


REFERENCE_DOCS = [
    ROOT / "docs" / "REFERENCE_BASELINE_CARD.md",
    ROOT / "docs" / "VIRAL_STORY_PLAYBOOK.md",
    ROOT / "docs" / "retention" / "WHOLESOME-STORY-CRAFT.md",
    ROOT / "topics" / "in-this-town" / "reference" / "how-to-make-a-perfect-short-by-the-owner" / "HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md",
    ROOT / "topics" / "in-this-town" / "reference" / "how-to-make-a-perfect-short-by-the-owner" / "source" / "narration.md",
    ROOT / "topics" / "in-this-town" / "reference" / "gary-overslept" / "ANALYSIS.md",
    ROOT / "topics" / "in-this-town" / "reference" / "feudalism-explained-using-minecraft" / "ANALYSIS.md",
    ROOT / "topics" / "server-lore" / "ANALYSIS-BENCHMARKS.md",
    ROOT / "topics" / "explainer" / "ANALYSIS-BENCHMARK-INFLATION.md",
    ROOT / "topics" / "in-this-town" / "reference" / "the-player-who-sold-everything-for-a-zombie" / "MAKING_A_VIDEO_THAT_IS_NOT_BORING.md",
]


def _reference_context(limit: int = 84000) -> tuple[str, list[str]]:
    """Load all 6 owner reference standards + Film #4 handbook excerpt for the critic."""
    sections = []
    files = []
    budget = limit
    for p in REFERENCE_DOCS:
        txt = _read_text(p, limit=min(budget, 13000))
        if not txt:
            continue
        files.append(str(p.relative_to(ROOT)))
        budget -= len(txt)
        sections.append(f"----- {p.relative_to(ROOT)} -----\n{txt}")
        if budget <= 0:
            break
    if not sections:
        raise RuntimeError("owner reference docs are missing; cannot enforce reference floor")
    return "\n\n".join(sections), files


def _norm_shot_key(val) -> str:
    s = _norm_shot_id(val)
    s = re.sub(r"[^0-9A-Za-z]+", "", s).lower()
    return s.lstrip("0") or ("0" if s == "0" else "")


def _rel_path(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except Exception:
        return str(p)


def _sheet_shot_map(slug: str, audit_dir: Path | None, sheets: list[Path]) -> dict[str, list[str]]:
    """Map each smoke sheet filename to the shot ids shown on its tiles (from audit_manifest.json)."""
    d = audit_dir or (ROOT / "out" / "smoke" / slug)
    out: dict[str, list[str]] = {}
    try:
        man = json.loads((d / "audit_manifest.json").read_text(encoding="utf-8"))
        per = int(man.get("perSheet") or 4)
        frames = man.get("frames") or []
        names = man.get("sheets") or []
        for i, name in enumerate(names):
            chunk = frames[i * per:(i + 1) * per]
            ids: list[str] = []
            for fr in chunk:
                if not isinstance(fr, dict):
                    continue
                sid = _norm_shot_id(fr.get("shotId"))
                if sid and sid not in ids:
                    ids.append(sid)
            out[str(name)] = ids
    except Exception:
        pass
    for pth in sheets:
        out.setdefault(pth.name, [])
    return out


def build_batch_payloads(slug: str, proj: Path, model: str, audit_dir: Path | None = None,
                         max_images: int = MAX_IMAGES, max_tokens: int = MAX_TOKENS) -> tuple[list[dict], dict]:
    """Build vision-batch payloads of at most MAX_IMAGES_PER_CALL sheets each.

    NVIDIA NIM rejects requests with 5+ images (HTTP 422 content safety screening), so the
    critic never sends more than 4 sheets per call. All sheets are audited in batches; a
    later text-only synthesis call judges the story and aggregates the visual record.
    """
    all_sheets = _sheet_files(slug, audit_dir)
    if not all_sheets:
        raise RuntimeError(
            f"no smoke sheets found for '{slug}' under out/smoke/{slug}/ (run smoke_render.mjs first)"
        )
    sheets = all_sheets if (not max_images or int(max_images) <= 0) else all_sheets[:int(max_images)]
    shot_map = _sheet_shot_map(slug, audit_dir, sheets)
    narration = _read_text(proj / "narration.md", limit=16000)
    encoded: dict[Path, tuple[str, int, int, int]] = {}
    for pth in sheets:
        enc = _encode_sheet(pth)
        if enc is None:
            raise RuntimeError(f"could not read/encode smoke sheet {pth} (Pillow missing or bad image)")
        encoded[pth] = enc

    per_call = max(1, min(int(MAX_IMAGES_PER_CALL), 4))
    chunks = [sheets[k:k + per_call] for k in range(0, len(sheets), per_call)]
    batches: list[dict] = []
    flat_images: list[dict] = []
    budget_note = nrl.budget_line("qwen")
    for bi, chunk in enumerate(chunks, 1):
        images = []
        image_info = []
        for pth in chunk:
            b64, w, h, nbytes = encoded[pth]
            images.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}})
            info = {
                "file": _rel_path(pth),
                "sheet": pth.name,
                "width": w,
                "height": h,
                "bytes": nbytes,
                "shots": shot_map.get(pth.name, []),
            }
            image_info.append(info)
            flat_images.append({"file": info["file"], "width": w, "height": h, "bytes": nbytes})
        sheet_lines = "\n".join(
            f"- Attached image {idx}: {info['file']} — shot ids on this sheet: "
            f"{', '.join(info['shots']) if info['shots'] else 'read each tile label'}"
            for idx, info in enumerate(image_info, 1)
        )
        user_text = (
            f"Project: {slug}\n"
            f"Visual audit batch {bi} of {len(chunks)}. Attached 2x2 annotated smoke sheet(s): {len(images)}.\n"
            + sheet_lines
            + "\n\n===== SPOKEN NARRATION (check on-screen match at each cue) =====\n"
            + narration
            + "\n\n===== SHARED RPM / THINK-FIRST DISCIPLINE =====\n"
            + budget_note
            + "\n\nInspect EVERY tile on EVERY attached sheet in ONE pass. Think briefly (~60-80 words max), then "
            "immediately output strict JSON with concrete visible observations (shot ids) and only real blocking "
            "visual defects. Stop as soon as the JSON is complete."
        )
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": BATCH_SYSTEM_PROMPT},
                {"role": "user", "content": [{"type": "text", "text": user_text}, *images]},
            ],
            "temperature": 0.1,
            "max_tokens": int(min(int(max_tokens), BATCH_MAX_TOKENS)),
            "response_format": {"type": "json_object"},
            "reasoning_effort": "low",
            "stream": False,
        }
        batch_shots = sorted({sid for info in image_info for sid in info["shots"]})
        meta = {
            "batch": bi,
            "batches": len(chunks),
            "images": image_info,
            "shots": batch_shots,
            "text_chars": len(user_text),
        }
        batches.append({
            "payload": payload,
            "meta": meta,
            "sheets": [pth.name for pth in chunk],
            "shot_map": {pth.name: shot_map.get(pth.name, []) for pth in chunk},
            "expected_shots": set(batch_shots),
        })
    summary = {
        "total_images": len(sheets),
        "total_available": len(all_sheets),
        "audited_all": len(sheets) == len(all_sheets),
        "batches": len(chunks),
        "per_call_limit": per_call,
        "images": flat_images,
        "narration_chars": len(narration),
    }
    return batches, summary


def build_payload(slug: str, proj: Path, model: str, audit_dir: Path | None = None,
                  max_images: int = MAX_IMAGES, max_tokens: int = MAX_TOKENS) -> tuple[dict, dict]:
    """Compatibility wrapper for a single <=4-sheet request. Multi-sheet audits use build_batch_payloads."""
    batches, summary = build_batch_payloads(
        slug, proj, model, audit_dir=audit_dir, max_images=max_images, max_tokens=max_tokens
    )
    if len(batches) != 1:
        raise RuntimeError(
            f"{summary['total_images']} smoke sheets exceed the safe per-request limit of "
            f"{MAX_IMAGES_PER_CALL} images; use build_batch_payloads()"
        )
    b = batches[0]
    meta = {
        **b["meta"],
        "images": summary["images"],
        "text_chars": b["meta"]["text_chars"],
    }
    return b["payload"], meta


def build_final_payload(slug: str, proj: Path, model: str, batch_reports: list[dict], *,
                        max_tokens: int = MAX_TOKENS, audit_summary: dict | None = None) -> tuple[dict, dict]:
    """Text-only final synthesis call: reference floor + code/narration + all visual batch reports."""
    code_paths = [
        proj / "PLAN.md",
        proj / "narration.md",
        proj / "story.py",
        proj / "anim" / "build_autokey.py",
        proj / "sets" / "build_sets.py",
        proj / "review.md",
    ]
    code_sections = []
    ref_text, ref_files = _reference_context()
    budget = 60000
    for pth in code_paths:
        txt = _read_text(pth, limit=min(26000, budget))
        if not txt:
            continue
        budget -= len(txt)
        code_sections.append(f"===== {_rel_path(pth)} =====\n{txt}")
        if budget <= 0:
            break
    cam_json = _camera_summary(proj)
    if cam_json:
        code_sections.append("===== anim/autokey.json (camera specs per shot) =====\n" + cam_json)

    batch_defect_count = sum(len(r.get("defects") or []) for r in batch_reports)
    total_sheets = (audit_summary or {}).get("total_images") or len(batch_reports)
    reports_json = json.dumps(batch_reports, ensure_ascii=False, separators=(",", ":"))
    user_text = (
        f"Project: {slug}\n"
        f"All {total_sheets} annotated 2x2 smoke sheets were reviewed in {len(batch_reports)} visual batch(es) "
        f"(<= {MAX_IMAGES_PER_CALL} images per request). The batch observations/defects below are the COMPLETE, "
        "binding visual record — treat them as what is visibly on screen. "
        f"Batch-reported blocking visual defects: {batch_defect_count}.\n"
        "Study the OWNER REFERENCE FLOOR documents below first. Then judge the submitted story against the reference, "
        "and critique BOTH the visual batch record and the code/narration. First 3 seconds = hook; reject unreadable "
        "over-zoom or stiff frames. Reject ANY generic/below-reference idea with FAIL (shot STORY). Any batch visual "
        "defect forces FAIL. PASS only if equal-or-better than the reference and zero blocking defects. "
        "Think briefly (~80-100 words max) before answering, then emit the JSON; do not waste shared NIM RPM on filler.\n\n"
        "===== SHARED RPM / THINK-FIRST DISCIPLINE =====\n"
        + nrl.budget_line("qwen")
        + "\n\n===== OWNER REFERENCE FLOOR (required study) =====\n"
        + ref_text
        + "\n\n===== SUBMITTED PROJECT =====\n"
        + "\n\n".join(code_sections)
        + "\n\n===== VISUAL AUDIT BATCH REPORTS (all smoke sheets) =====\n"
        + reports_json
    )
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": [{"type": "text", "text": user_text}]},
        ],
        "temperature": 0.1,
        "max_tokens": int(max_tokens),
        "response_format": {"type": "json_object"},
        "reasoning_effort": "low",
        "stream": False,
    }
    meta = {
        "text_chars": len(user_text),
        "reference_chars": len(ref_text),
        "reference_files": ref_files,
        "code_files": [_rel_path(pth) for pth in code_paths if pth.is_file()],
        "batch_defect_count": batch_defect_count,
    }
    return payload, meta


# --------------------------------------------------------------------------- API / JSON
class CriticError(RuntimeError):
    pass


class CriticOfflineError(CriticError):
    """Provider/network outage (HTTP 502/503/504 or unreachable) — distinct from FAIL."""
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
    saw_offline = False
    last_was_rate_limit_timeout = False
    for ki, key in enumerate(keys):
        # Fast-fail repeated 502/503/504 outage responses (e.g. NIM image safety screen down)
        # so autonomous directors switch to self-audit in ~1 min instead of stalling 11+ min/batch.
        max_attempts = 10 if ki == 0 else 7
        max_429_per_key = 3
        consecutive_5xx = 0
        consecutive_429 = 0
        for attempt in range(max_attempts):
            try:
                _wait_rate_slot(ki)
            except nrl.RateLimitTimeoutError as exc:
                last_err = str(exc)
                last_was_rate_limit_timeout = True
                print(
                    f"nim critic: rate-limit wait timed out on key {ki + 1} ({exc}); "
                    "moving to fallback key / failing closed",
                    file=sys.stderr, flush=True,
                )
                break
            last_was_rate_limit_timeout = False
            try:
                return _request_once(key, payload, timeout), ki
            except urllib.error.HTTPError as exc:
                code = exc.code
                detail = _http_error_detail(exc)
                last_err = detail
                if code == 429:
                    consecutive_5xx = 0
                    consecutive_429 += 1
                    retry_after = 0.0
                    try:
                        retry_after = float(exc.headers.get("Retry-After") or 0)
                    except Exception:
                        retry_after = 0.0
                    delay = min(60.0, max(retry_after, min(45.0, 5.0 * (2 ** attempt))))
                    nrl.penalize(ki + 1, delay)
                    if retry_after > 20.0 or consecutive_429 >= max_429_per_key or attempt >= max_attempts - 1:
                        print(
                            f"nim critic: 429 on key {ki + 1} ({consecutive_429}x, cooldown {delay:.1f}s — shared with workers); "
                            "moving to fallback key / stopping retries",
                            file=sys.stderr, flush=True,
                        )
                        break  # fall through to second key if available
                    print(
                        f"nim critic: 429 rate-limited on key {ki + 1} (shared with workers), "
                        f"backing off {delay:.1f}s (attempt {consecutive_429}/{max_429_per_key})",
                        file=sys.stderr, flush=True,
                    )
                    time.sleep(delay)
                    continue
                if code in (401, 403):
                    break  # auth failure on this key -> fallback key only
                if 500 <= code < 600:
                    consecutive_429 = 0
                    if code in (502, 503, 504) or "temporarily unavailable" in detail.lower():
                        saw_offline = True
                        consecutive_5xx += 1
                    else:
                        consecutive_5xx = 0
                    if consecutive_5xx >= 3:
                        print(f"nim critic: HTTP {code} repeated {consecutive_5xx}x on key {ki + 1}; treating provider as offline/degraded", file=sys.stderr, flush=True)
                        break
                    if attempt < max_attempts - 1:
                        retry_after = 0.0
                        try:
                            retry_after = float(exc.headers.get("Retry-After") or 0)
                        except Exception:
                            retry_after = 0.0
                        delay = max(retry_after, min(20.0, 5.0 * (2 ** min(attempt, 2))))
                        print(f"nim critic: HTTP {code}, retrying in {delay:.1f}s (attempt {attempt + 1}/{max_attempts})", file=sys.stderr, flush=True)
                        time.sleep(delay)
                        continue
                    break
                raise CriticError(f"NIM API error: {detail}")
            except (TimeoutError, urllib.error.URLError, OSError) as exc:
                saw_offline = True
                consecutive_5xx += 1
                last_err = f"network/timeout: {type(exc).__name__}"
                if consecutive_5xx >= 3:
                    break
                if attempt < max_attempts - 1:
                    delay = min(15.0, 2.5 * (2 ** attempt))
                    print(f"nim critic: {last_err}, retrying in {delay:.1f}s", file=sys.stderr, flush=True)
                    time.sleep(delay)
                    continue
                break
            except json.JSONDecodeError as exc:
                raise CriticError(f"invalid JSON from NIM API envelope: {exc}")
    if saw_offline and not last_was_rate_limit_timeout:
        raise CriticOfflineError(f"NIM critic offline/unavailable after retries: {last_err}")
    raise CriticError(f"NIM API request failed after retries: {last_err}")


_DEVIL_PLACEHOLDERS = {
    "none", "n/a", "na", "nothing", "no issues", "no issue", "no objections",
    "no problems", "looks good", "all good", "fine", "good",
}


def _word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", text))


def _norm_shot_id(val) -> str:
    s = str(val or "").strip().strip("[]#")
    s = re.sub(r"^(?:shot|frame|tile)[\s_-]*", "", s, flags=re.I).strip()
    return s


def _project_shot_ids(proj: Path) -> set[str]:
    """Best-effort set of real shot ids for flagging PASS evidence that cites invented shots."""
    ak = proj / "anim" / "autokey.json"
    try:
        data = json.loads(ak.read_text(encoding="utf-8"))
        shots = data.get("shots") if isinstance(data, dict) else None
        if isinstance(shots, dict) and shots:
            return {str(k).strip() for k in shots}
    except Exception:
        pass
    sj = proj / "anim" / "shots.json"
    try:
        data = json.loads(sj.read_text(encoding="utf-8"))
        rows = data.get("shots") if isinstance(data, dict) else None
        if isinstance(rows, list):
            return {str(r.get("id")).strip() for r in rows if isinstance(r, dict) and r.get("id")}
    except Exception:
        pass
    return set()


def _usage_summary(usage: dict) -> dict:
    out = {k: usage.get(k) for k in ("prompt_tokens", "completion_tokens", "total_tokens") if k in usage}
    details = usage.get("completion_tokens_details")
    if isinstance(details, dict) and isinstance(details.get("reasoning_tokens"), (int, float)):
        out["reasoning_tokens"] = details["reasoning_tokens"]
    return out


def parse_critic_response(data: dict, valid_shots: set[str] | None = None) -> dict:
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
    # Reference-floor story gate: required for every verdict, fail closed if missing/malformed.
    rf_raw = parsed.get("reference_floor")
    if not isinstance(rf_raw, dict):
        raise CriticError("critic JSON missing reference_floor object; failing closed")
    floor_fields = ("premise_specificity", "causal_act", "setup_payoff", "earned_payoff", "comparison")
    studied = rf_raw.get("studied_reference")
    at_or_above = rf_raw.get("at_or_above_reference")
    if not isinstance(studied, bool) or not isinstance(at_or_above, bool):
        raise CriticError("critic JSON reference_floor.studied_reference and at_or_above_reference must be booleans; failing closed")
    reference_floor = {
        "studied_reference": studied,
        "at_or_above_reference": at_or_above,
        **{k: str(rf_raw.get(k) or "").strip() for k in floor_fields},
    }
    if verdict == "PASS":
        if not studied:
            raise CriticError("critic returned PASS without studying the owner reference; failing closed")
        if not at_or_above:
            raise CriticError("critic returned PASS for a story below the owner reference floor; failing closed")
        missing = [k for k in floor_fields if not reference_floor[k]]
        if missing:
            raise CriticError(f"critic returned PASS with empty reference_floor field(s): {', '.join(missing)}; failing closed")

    # Anti-yesman gate 1: every verdict must state the strongest honest case against passing.
    devil_raw = parsed.get("devils_advocate")
    if not isinstance(devil_raw, str) or not devil_raw.strip():
        raise CriticError("critic JSON missing devils_advocate (strongest case against passing); failing closed")
    devil = re.sub(r"\s+", " ", devil_raw).strip()
    if devil.lower().strip(" .!?") in _DEVIL_PLACEHOLDERS:
        raise CriticError("critic JSON devils_advocate is a placeholder, not a real adversarial case; failing closed")
    min_devil_words = 12 if verdict == "PASS" else 5
    if _word_count(devil) < min_devil_words:
        raise CriticError(
            f"critic JSON devils_advocate is too thin ({_word_count(devil)} word(s), need >={min_devil_words}); failing closed"
        )

    # Anti-yesman gate 2: PASS must be backed by shot-cited visual evidence from >=3 distinct shots.
    ev_raw = parsed.get("evidence")
    if verdict == "PASS" and ev_raw is None:
        raise CriticError("critic returned PASS without shot-cited evidence list; failing closed")
    if ev_raw is not None and not isinstance(ev_raw, list):
        raise CriticError("critic JSON evidence must be a list; failing closed")
    evidence = []
    for e in ev_raw or []:
        if isinstance(e, str) and e.strip():
            evidence.append({"shot": "", "observation": re.sub(r"\s+", " ", e).strip()})
        elif isinstance(e, dict):
            shot = _norm_shot_id(e.get("shot") or e.get("shot_id") or e.get("tile"))
            obs = e.get("observation") or e.get("evidence") or e.get("note") or e.get("detail") or e.get("what") or ""
            obs = re.sub(r"\s+", " ", str(obs)).strip()
            if shot or obs:
                evidence.append({"shot": shot, "observation": obs})
    if verdict == "PASS":
        if len(evidence) < 3:
            raise CriticError(
                f"critic returned PASS with only {len(evidence)} shot-cited evidence entries (need >=3); failing closed"
            )
        for idx, e in enumerate(evidence, 1):
            if not e["shot"]:
                raise CriticError(f"critic PASS evidence[{idx}] is missing a shot id; failing closed")
            if e["shot"].upper() in ("STORY", "N/A", "NA", "ALL"):
                raise CriticError(f"critic PASS evidence[{idx}] must cite a concrete shot id, got {e['shot']!r}; failing closed")
            if _word_count(e["observation"]) < 4:
                raise CriticError(
                    f"critic PASS evidence[{idx}] observation is too vague ({_word_count(e['observation'])} word(s), need >=4); failing closed"
                )
        distinct = {_norm_shot_key(e["shot"]) for e in evidence}
        distinct.discard("")
        if len(distinct) < 3:
            raise CriticError(
                f"critic returned PASS but evidence cites only {len(distinct)} distinct shot(s) (need >=3); failing closed"
            )
        if valid_shots:
            ok_keys = {_norm_shot_key(s) for s in valid_shots}
            bad = [e["shot"] for e in evidence if _norm_shot_key(e["shot"]) not in ok_keys]
            if bad:
                raise CriticError(
                    f"critic PASS evidence cites shot id(s) not in this project: {', '.join(bad)}; failing closed"
                )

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
    # A below-reference idea must never slip through: synthesize a blocking story defect if needed.
    if not at_or_above and verdict == "FAIL" and not norm_defects:
        reason = reference_floor["comparison"] or "story idea is below the owner reference floor"
        norm_defects.append({
            "shot": "STORY",
            "issue": f"Below reference floor: {reason}",
            "fix": "Rewrite the premise / causal act / earned payoff to equal or beat the owner reference before rendering.",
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
        "reference_floor": reference_floor,
        "devils_advocate": devil,
        "evidence": evidence,
        "blocking_defects": norm_defects,
        "notes": notes,
        "finish_reason": finish,
        "usage": _usage_summary(usage),
    }


def _parse_json_envelope(data: dict, label: str) -> tuple[dict, str, dict]:
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        raise CriticError(f"{label}: NIM response has no choices")
    ch = choices[0] or {}
    finish = str(ch.get("finish_reason") or "")
    if finish == "length":
        raise CriticError(f"{label}: NIM response was truncated (finish_reason=length); failing closed")
    msg = ch.get("message") or {}
    content = msg.get("content")
    if not isinstance(content, str) or not content.strip():
        raise CriticError(f"{label}: NIM response content is empty/null (reasoning-only or truncated); failing closed")
    raw = content.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)
    try:
        parsed = json.loads(raw)
    except Exception:
        m = re.search(r"\{.*\}", raw, re.S)
        if not m:
            raise CriticError(f"{label}: returned invalid JSON (no JSON object found); failing closed")
        try:
            parsed = json.loads(m.group(0))
        except Exception as exc:
            raise CriticError(f"{label}: returned invalid JSON ({exc}); failing closed")
    if not isinstance(parsed, dict):
        raise CriticError(f"{label}: JSON is not an object; failing closed")
    usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
    return parsed, finish, usage


def parse_batch_response(data: dict, *, expected_shots: set[str] | None = None,
                         sheet_shots: dict[str, list[str]] | None = None) -> dict:
    """Strict parse of one visual-batch audit response; fail closed on anything malformed."""
    parsed, finish, usage = _parse_json_envelope(data, "visual batch")
    obs_raw = parsed.get("observations")
    if not isinstance(obs_raw, list) or not obs_raw:
        raise CriticError("visual batch JSON missing non-empty observations list; failing closed")
    expected_keys = {_norm_shot_key(x) for x in (expected_shots or set()) if _norm_shot_key(x)}
    observations = []
    for idx, e in enumerate(obs_raw, 1):
        if not isinstance(e, dict):
            raise CriticError(f"visual batch observations[{idx}] must be an object; failing closed")
        shot = _norm_shot_id(e.get("shot") or e.get("shot_id") or e.get("tile"))
        obs = re.sub(r"\s+", " ", str(e.get("observation") or e.get("note") or "")).strip()
        if not shot:
            raise CriticError(f"visual batch observations[{idx}] missing shot id; failing closed")
        if _word_count(obs) < 4:
            raise CriticError(
                f"visual batch observations[{idx}] is too vague ({_word_count(obs)} word(s), need >=4); failing closed"
            )
        key = _norm_shot_key(shot)
        if expected_keys and key not in expected_keys:
            raise CriticError(
                f"visual batch observations[{idx}] cites shot {shot!r} that is not on its attached sheets; failing closed"
            )
        observations.append({"shot": shot, "observation": obs})

    if sheet_shots:
        for sheet_name, shots in sheet_shots.items():
            if not shots:
                continue
            keys = {_norm_shot_key(x) for x in shots if _norm_shot_key(x)}
            if keys and not any(_norm_shot_key(o["shot"]) in keys for o in observations):
                raise CriticError(
                    f"visual batch did not cite any observation from attached sheet {sheet_name} "
                    f"(shots {', '.join(shots)}); failing closed"
                )

    defects_raw = parsed.get("defects")
    if defects_raw is None:
        defects_raw = parsed.get("blocking_defects")
    if not isinstance(defects_raw, list):
        raise CriticError("visual batch JSON defects must be a list; failing closed")
    defects = []
    for d in defects_raw:
        if isinstance(d, str) and d.strip():
            defects.append({"shot": "", "issue": re.sub(r"\s+", " ", d).strip(), "fix": ""})
        elif isinstance(d, dict):
            issue = re.sub(r"\s+", " ", str(d.get("issue") or d.get("defect") or d.get("problem") or "")).strip()
            if issue:
                defects.append({
                    "shot": _norm_shot_id(d.get("shot") or d.get("shot_id") or ""),
                    "issue": issue,
                    "fix": re.sub(r"\s+", " ", str(d.get("fix") or d.get("suggestion") or "")).strip(),
                })
    notes_raw = parsed.get("notes")
    if isinstance(notes_raw, str):
        notes_raw = [notes_raw]
    elif not isinstance(notes_raw, list):
        notes_raw = []
    notes = [re.sub(r"\s+", " ", str(n)).strip() for n in notes_raw if str(n).strip()]
    return {
        "observations": observations,
        "defects": defects,
        "notes": notes,
        "finish_reason": finish,
        "usage": _usage_summary(usage),
    }


_DEFECT_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "onto", "over", "under",
    "shot", "not", "but", "are", "was", "were", "has", "have", "had", "his", "her", "its",
}


def _merge_defects(*groups: list[dict]) -> list[dict]:
    """Merge batch + final defects, folding near-duplicate issues for the same shot."""
    merged: list[dict] = []
    for group in groups:
        for d in group or []:
            shot = str(d.get("shot") or "").strip()
            issue = str(d.get("issue") or "").strip()
            fix = str(d.get("fix") or "").strip()
            if not issue:
                continue
            shot_key = _norm_shot_key(shot)
            words = {w for w in re.findall(r"[a-z0-9]+", issue.lower()) if len(w) >= 3 and w not in _DEFECT_STOPWORDS}
            matched = None
            for idx, existing in enumerate(merged):
                if _norm_shot_key(existing["shot"]) != shot_key:
                    continue
                other = {w for w in re.findall(r"[a-z0-9]+", existing["issue"].lower()) if len(w) >= 3 and w not in _DEFECT_STOPWORDS}
                if words and other and len(words & other) / len(words | other) >= 0.35:
                    matched = idx
                    break
            if matched is None:
                merged.append({"shot": shot, "issue": issue, "fix": fix})
            else:
                ex = merged[matched]
                if len(issue) > len(ex["issue"]):
                    ex["issue"] = issue
                if len(fix) > len(ex["fix"]):
                    ex["fix"] = fix
    return merged


def _thinking_disabled_retry_payload(payload: dict) -> dict:
    """Same request with Qwen thinking disabled, for recovery after a truncated/empty response.

    The primary request keeps the framework's low-effort think-first policy. Some rich smoke
    batches still spend the whole completion budget on reasoning and finish with
    finish_reason=length; that response is rejected fail-closed, and this retry disables
    thinking explicitly so strict JSON still has to pass the exact same validators.
    """
    retry = json.loads(json.dumps(payload))
    retry.pop("reasoning_effort", None)
    retry["chat_template_kwargs"] = {"enable_thinking": False, "thinking": False}
    return retry


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description="Qwen vision+code pre-render second critic with waitlist/RPM guard.")
    ap.add_argument("project", help="Project slug or Remotion composition id")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--audit-dir", default="", help="Override smoke sheet directory (default: out/smoke/<slug>)")
    ap.add_argument("--max-images", type=int, default=MAX_IMAGES,
                    help="Limit total smoke sheets audited (0 = audit all sheets; requests still batch <=4 images)")
    ap.add_argument("--timeout", type=float, default=120.0, help="HTTP timeout seconds per request")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS, help=f"Completion token budget (default: {MAX_TOKENS})")
    ap.add_argument("--allow-waitlist", action="store_true", help="Exit 0 after printing WAITLISTED (still skips API)")
    ap.add_argument("--dry-run", action="store_true", help="Validate inputs/lock and build payloads without calling NIM")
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
            batches, summary = build_batch_payloads(
                slug, proj, args.model, audit_dir=audit_dir,
                max_images=args.max_images, max_tokens=args.max_tokens,
            )
        except Exception as exc:
            print(f"CRITIC_ERROR: {slug}: {exc}", file=sys.stderr)
            return 1

        if args.dry_run:
            total_chars = sum(b["meta"]["text_chars"] for b in batches)
            print(
                f"DRY_RUN: {slug}: {summary['total_images']} sheet(s) in {summary['batches']} batch(es) "
                f"(max {summary['per_call_limit']} images/call), {total_chars} batch text chars, "
                f"model={args.model}, keys_present={len(_api_keys())}"
            )
            for b in batches:
                m = b["meta"]
                shots = ",".join(m["shots"]) or "?"
                print(
                    f"  batch {m['batch']}/{m['batches']}: {len(m['images'])} sheet(s) "
                    f"[{', '.join(b['sheets'])}] shots={shots} {m['text_chars']} chars"
                )
                for im in m["images"]:
                    print(f"    image {im['file']} {im['width']}x{im['height']} {im['bytes']}B")
            if not summary["audited_all"]:
                print(f"  WARNING: auditing only {summary['total_images']}/{summary['total_available']} sheets (--max-images)")
            print("  final synthesis: text-only reference-floor + story + batch-defect aggregation")
            print("  anti-yesman: PASS needs studied reference_floor + substantive devils_advocate + >=3 distinct-shot evidence entries")
            return 0

        keys = _api_keys()
        valid_shots = _project_shot_ids(proj)
        batch_reports = []
        batch_defects: list[dict] = []
        observed_shots: set[str] = set()
        batch_meta = []
        try:
            for b in batches:
                bm = b["meta"]
                bt0 = time.time()
                data, bkey = call_with_fallback(keys, b["payload"], args.timeout)
                try:
                    parsed = parse_batch_response(
                        data,
                        expected_shots=b["expected_shots"] or None,
                        sheet_shots=b["shot_map"],
                    )
                except CriticError as exc:
                    msg = str(exc)
                    if "truncated" not in msg and "empty/null" not in msg:
                        raise
                    print(
                        f"nim critic: batch {bm['batch']}/{bm['batches']} rejected ({msg}); "
                        "retrying once with thinking disabled",
                        file=sys.stderr, flush=True,
                    )
                    data, bkey = call_with_fallback(
                        keys, _thinking_disabled_retry_payload(b["payload"]), args.timeout
                    )
                    parsed = parse_batch_response(
                        data,
                        expected_shots=b["expected_shots"] or None,
                        sheet_shots=b["shot_map"],
                    )
                elapsed = round(time.time() - bt0, 2)
                report_row = {
                    "batch": bm["batch"],
                    "sheets": bm["images"],
                    "observations": parsed["observations"],
                    "defects": parsed["defects"],
                    "notes": parsed["notes"],
                }
                batch_reports.append(report_row)
                batch_defects.extend(parsed["defects"])
                for o in parsed["observations"]:
                    k = _norm_shot_key(o["shot"])
                    if k:
                        observed_shots.add(k)
                batch_meta.append({
                    "batch": bm["batch"],
                    "sheets": [im["file"] for im in bm["images"]],
                    "shots": bm["shots"],
                    "observations": len(parsed["observations"]),
                    "defects": len(parsed["defects"]),
                    "notes": parsed["notes"],
                    "elapsed_s": elapsed,
                    "key_index": bkey,
                    "usage": parsed["usage"],
                })
                print(
                    f"nim critic: batch {bm['batch']}/{bm['batches']} ok "
                    f"({len(bm['images'])} sheets, {len(parsed['observations'])} obs, "
                    f"{len(parsed['defects'])} defect(s), {elapsed}s)",
                    file=sys.stderr, flush=True,
                )

            final_payload, final_meta = build_final_payload(
                slug, proj, args.model, batch_reports,
                max_tokens=args.max_tokens, audit_summary=summary,
            )
            data, key_idx = call_with_fallback(keys, final_payload, args.timeout)
            try:
                result = parse_critic_response(data, valid_shots=valid_shots)
            except CriticError as exc:
                msg = str(exc)
                if "truncated" not in msg and "empty/null" not in msg:
                    raise
                print(
                    f"nim critic: final synthesis rejected ({msg}); retrying once with thinking disabled",
                    file=sys.stderr, flush=True,
                )
                data, key_idx = call_with_fallback(
                    keys, _thinking_disabled_retry_payload(final_payload), args.timeout
                )
                result = parse_critic_response(data, valid_shots=valid_shots)
        except CriticOfflineError as exc:
            REPORT_DIR.mkdir(parents=True, exist_ok=True)
            offline_report = {
                "slug": slug,
                "model": args.model,
                "status": "OFFLINE",
                "timestamp": _utc_now(),
                "error": str(exc),
                "action_required": (
                    "Provider outage (NOT a verdict FAIL). Follow docs/AUTONOMOUS-BASELINE-GUIDE.md §3C: "
                    "run full deterministic gates + inspect EVERY fresh smoke sheet tile + complete the "
                    "6-point 4-reference scorecard under '## Offline Critic Self-Audit' in review.md."
                ),
            }
            try:
                (REPORT_DIR / f"{slug}.json").write_text(
                    json.dumps(offline_report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
                )
            except Exception:
                pass
            print(f"CRITIC_OFFLINE: {slug}: {exc}", file=sys.stderr)
            return 4
        except CriticError as exc:
            print(f"CRITIC_ERROR: {slug}: {exc}", file=sys.stderr)
            return 1

        if result["verdict"] == "PASS":
            if batch_defects:
                print(
                    f"CRITIC_ERROR: {slug}: critic returned PASS despite {len(batch_defects)} "
                    "visual batch blocking defect(s); failing closed",
                    file=sys.stderr,
                )
                return 1
            if observed_shots:
                bad = [
                    e["shot"] for e in result["evidence"]
                    if _norm_shot_key(e["shot"]) not in observed_shots
                ]
                if bad:
                    print(
                        f"CRITIC_ERROR: {slug}: PASS evidence cites shot(s) not observed by the "
                        f"visual batch audit: {', '.join(bad)}; failing closed",
                        file=sys.stderr,
                    )
                    return 1
        else:
            result["blocking_defects"] = _merge_defects(batch_defects, result["blocking_defects"])

        report = {
            "slug": slug,
            "model": args.model,
            "timestamp": _utc_now(),
            "elapsed_s": round(time.time() - t0, 2),
            "key_index": key_idx,
            "images": summary["images"],
            "total_sheets": summary["total_images"],
            "audited_all_sheets": summary["audited_all"],
            "batches": batch_meta,
            "text_chars": final_meta["text_chars"],
            "reference_chars": final_meta["reference_chars"],
            "reference_files": final_meta["reference_files"],
            "code_files": final_meta["code_files"],
            **result,
        }
        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        try:
            (REPORT_DIR / f"{slug}.json").write_text(
                json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
            )
        except Exception:
            pass

        verdict = result["verdict"]
        floor = result["reference_floor"]
        floor_line = (
            f"reference_floor: {'AT/ABOVE' if floor['at_or_above_reference'] else 'BELOW'} "
            f"(studied={floor['studied_reference']}) — {floor['comparison'] or 'no comparison supplied'}"
        )
        batch_line = f"{summary['total_images']} sheet(s) in {summary['batches']} batch(es)"
        if verdict == "PASS":
            print(f"QWEN_CRITIC PASS: {slug} ({batch_line}, {report['elapsed_s']}s)")
            print(f"  {floor_line}")
            print(f"  devil's advocate: {result['devils_advocate']}")
            print(f"  evidence: {len(result['evidence'])} shot-cited entries")
            for ev in result["evidence"][:6]:
                print(f"    [{ev['shot']}] {ev['observation']}")
            for n in result["notes"][:5]:
                print(f"  note: {n}")
            return 0
        print(
            f"QWEN_CRITIC FAIL: {slug} — {len(result['blocking_defects'])} blocking defect(s) "
            f"({batch_line}, {report['elapsed_s']}s)"
        )
        print(f"  {floor_line}")
        print(f"  devil's advocate: {result['devils_advocate']}")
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
