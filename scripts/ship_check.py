#!/usr/bin/env python3
"""
ship_check.py — One-command final audit before pushing to main and launching render.yml.

Verifies:
  1. sets.py <slug> (0 FAIL, staged worlds match .voxel.json)
  2. preflight.py <slug> (0 FAIL, schemas/FX/duration/sad-track non-loop)
  3. Freshness (vo.wav/words.json >= narration.md; mix.mp3 >= sound.json; direction.json >= autokey.json)
  4. npm run typecheck && npm run check
  5. Thumbnail thumbnails/thumb_<slug_with_underscores>.png exists (1080x1920)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def resolve_slug(arg: str) -> tuple[str, str]:
    projs = ROOT / "projects"
    if (projs / arg / "anim" / "project.json").is_file():
        cfg = json.loads((projs / arg / "anim" / "project.json").read_text(encoding="utf-8"))
        return arg, cfg.get("comp", arg)
    for pj in sorted(projs.glob("*/anim/project.json")):
        cfg = json.loads(pj.read_text(encoding="utf-8"))
        if arg in (cfg.get("comp"), cfg.get("comp60"), cfg.get("slug")):
            return pj.parent.parent.name, cfg.get("comp", arg)
    raise SystemExit(f"Unknown project/composition: {arg}")


_REVIEW_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "onto", "over", "under", "then",
    "than", "but", "not", "are", "was", "were", "has", "have", "had", "her", "his", "him", "she",
    "they", "them", "their", "our", "you", "your", "its", "it's", "a", "an", "is", "to", "of",
    "in", "on", "at", "by", "as", "or", "be", "we", "he", "i", "my", "me", "us", "so", "no",
    "yes", "do", "did", "does", "can", "could", "will", "would", "should", "there", "here",
}


def _substantive_words(text: str) -> list[str]:
    words = re.findall(r"[A-Za-z0-9']+", text)
    return [w for w in words if len(w) >= 3 and w.lower() not in _REVIEW_STOPWORDS]


def _per_shot_review_lines(review_txt: str) -> dict[str, list[str]]:
    """Extract only explicit per-shot review evidence lines.

    Accepted forms: `- [01] ...`, `[01] ...`, `01: ...`, `- 01: ...`.
    Range rows/tables such as `[01-05] ...` or `| 01–05 | ... |` deliberately do NOT match.
    """
    out: dict[str, list[str]] = {}
    for raw_line in review_txt.splitlines():
        line = raw_line.strip()
        m = re.match(r"^(?:[-*]\s+)?\[(\d{1,3}[a-z]?)\]\s*(?::\s*)?(.*)$", line, re.I)
        if not m:
            m = re.match(r"^(?:[-*]\s+)?(\d{1,3}[a-z]?)\s*[:.)]\s+(.*)$", line, re.I)
        if not m:
            continue
        sid = m.group(1).lower()
        rest = m.group(2).strip()
        out.setdefault(sid, []).append(rest)
    return out


def review_errors(slug: str, proj: Path, shot_ids: list[str] | None = None) -> list[str]:
    """Return review.md errors ([] = complete). Required for frameworkVersion >= 3.

    With `shot_ids=None` this keeps the original section/keyword-only contract for older projects.
    When `shot_ids` is supplied (ship_check main does this for fw3), every shot also needs its own
    concrete evidence line with at least five substantive words; range-only shot tables do not count.
    """
    review_p = proj / "review.md"
    if not review_p.is_file():
        return [f"MISSING REVIEW: write projects/{slug}/review.md (card/premise, gate output, frames inspected, fixes made, kept WARNs, answers to the 4 self-review questions, and a concrete line per shot)."]
    review_raw = review_p.read_text(encoding="utf-8")
    review_txt = review_raw.lower()
    req_groups = {
        "card or premise": ("card", "premise", "logline"),
        "gate output": ("preflight", "gate", "check_prop", "0 fail"),
        "frames inspected": ("frame", "smoke", "sheet", "still"),
        "fixes made": ("fix", "changed", "rework"),
        "kept WARNs": ("warn",),
        "self-review answers": ("mute", "at its word", "watched", "follow it"),
    }
    errs: list[str] = []
    # Check status headers/banners (not Fixes notes describing replaced draft placeholders).
    draft_status_hit = any(
        re.match(r"^[>\s#*-]*status\s*:\s*(?:draft|wip|tbd|pending)\b", ln, re.I)
        or (
            not re.match(r"^\s*[-*]?\s*(?:fix(?:es)?|changed|rework)\b", ln, re.I)
            and re.search(r"not inspected,\s*not passed|pending ci smoke sheet inspection", ln, re.I)
        )
        for ln in review_raw.splitlines()
    )
    if draft_status_hit:
        errs.append(
            f"REVIEW_IS_DRAFT projects/{slug}/review.md: review is still marked DRAFT / uninspected! "
            "Inspect every downloaded sheet*.png tile honestly, replace DRAFT lines with real visual observations, and update Status before shipping."
        )
    missing = [label for label, keys in req_groups.items() if not any(k in review_txt for k in keys)]
    if missing:
        errs.append(f"INCOMPLETE REVIEW projects/{slug}/review.md: missing {missing}. Must document card/premise, gate output, frames inspected, fixes, kept WARNs, and the 4 self-review answers.")
    if shot_ids is not None:
        ev = _per_shot_review_lines(review_raw)
        missing_shots: list[str] = []
        weak_shots: list[str] = []
        draft_shots: list[str] = []
        for sid in shot_ids:
            key = str(sid).lower()
            if key not in ev:
                missing_shots.append(str(sid))
                continue
            lines_s = ev[key]
            if all(
                re.match(r"^(?:draft|tbd|wip|todo|pending)\b", x, re.I)
                or "inspect ci smoke sheet before shipping" in x.lower()
                or re.search(r"\bplaceholder\b", x, re.I)
                for x in lines_s
            ):
                draft_shots.append(str(sid))
                continue
            best = max((len(_substantive_words(x)) for x in lines_s), default=0)
            if best < 5:
                weak_shots.append(f"{sid}({best})")
        if missing_shots:
            errs.append(
                f"REVIEW_MISSING_PER_SHOT_EVIDENCE projects/{slug}/review.md: no concrete line for shot(s) "
                f"{missing_shots}. Add one `- [NN] ...` or `NN: ...` evidence line per shot (range-only tables do not count)."
            )
        if draft_shots:
            errs.append(
                f"REVIEW_DRAFT_PER_SHOT_EVIDENCE projects/{slug}/review.md: shot line(s) {draft_shots} are still uninspected DRAFT placeholders. "
                "Inspect the smoke sheets and write real visual observations per shot."
            )
        if weak_shots:
            errs.append(
                f"REVIEW_WEAK_PER_SHOT_EVIDENCE projects/{slug}/review.md: shot line(s) {weak_shots} have fewer than 5 "
                "substantive words. Describe what is visibly on screen at the cue."
            )
    return errs


def project_shot_ids(proj: Path, staged_dir: Path | None = None) -> list[str]:
    """Ordered shot ids from staged plan.json, else anim/shots.json, else autokey.json."""
    staged_dir = staged_dir or (ROOT / "public" / "mc-preview" / proj.name / "short")

    def _add(out: list[str], val) -> None:
        sid = str(val or "").strip()
        if sid and sid not in out:
            out.append(sid)

    plan_p = staged_dir / "plan.json"
    if plan_p.is_file():
        try:
            plan = json.loads(plan_p.read_text(encoding="utf-8"))
            out: list[str] = []
            for sh in plan.get("shots") or []:
                if isinstance(sh, dict):
                    _add(out, sh.get("shotId") or sh.get("id"))
            if out:
                return out
        except Exception:
            pass
    sh_p = proj / "anim" / "shots.json"
    if sh_p.is_file():
        try:
            data = json.loads(sh_p.read_text(encoding="utf-8"))
            rows = data.get("shots") if isinstance(data, dict) else data
            out = []
            for sh in rows or []:
                if isinstance(sh, dict):
                    _add(out, sh.get("id") or sh.get("shotId"))
            if out:
                return out
        except Exception:
            pass
    ak_p = proj / "anim" / "autokey.json"
    if ak_p.is_file():
        try:
            ak = json.loads(ak_p.read_text(encoding="utf-8"))
            return [str(k) for k in (ak.get("shots") or {}).keys()]
        except Exception:
            pass
    return []


def visual_audit_errors(
    slug: str,
    proj: Path,
    *,
    audit_dir: Path | None = None,
    staged_dir: Path | None = None,
    manifest: dict | None = None,
    direction_mtime: float | None = None,
    min_scale: float = 0.4,
    min_tile_short: int = 400,
) -> list[str]:
    """Pure checker for the smoke contact-sheet audit manifest and evidence files.

    Requires: manifest + sheets exist and are fresh vs direction.json; scale >= 0.4; tile short side
    >= 400px; 2x2 sheet layout metadata; manifest `frames[]` entries with existing tile files; and
    every project shot covered (no missing shots, fullCoverage true).
    """
    audit_dir = Path(audit_dir) if audit_dir else (ROOT / "out" / "smoke" / slug)
    staged_dir = Path(staged_dir) if staged_dir else (ROOT / "public" / "mc-preview" / slug / "short")
    errs: list[str] = []

    if manifest is None:
        manifest_p = audit_dir / "audit_manifest.json"
        if not manifest_p.is_file():
            return [f"MISSING VISUAL AUDIT: run 'npm run smoke -- {slug}' and inspect ALL {audit_dir}/sheet*.png with Read before shipping!"]
        try:
            manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
        except Exception as e:
            return [f"BAD VISUAL AUDIT MANIFEST {manifest_p}: {e}"]
    if not isinstance(manifest, dict):
        return [f"BAD VISUAL AUDIT MANIFEST for {slug}: expected a JSON object"]

    # 1. Render resolution / sheet geometry must be readable enough for a real visual audit.
    sc = manifest.get("scale")
    if not isinstance(sc, (int, float)) or isinstance(sc, bool):
        errs.append(f"VISUAL_AUDIT_BAD_MANIFEST: missing numeric scale (run smoke without --scale<0.4; default is 0.5).")
    elif float(sc) < min_scale - 1e-9:
        errs.append(f"VISUAL_AUDIT_TOO_SMALL: smoke scale={sc} < {min_scale}; re-run 'npm run smoke -- {slug}' at the default 0.5 scale.")
    tw, th = manifest.get("tileWidth"), manifest.get("tileHeight")
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 for v in (tw, th)):
        errs.append("VISUAL_AUDIT_BAD_MANIFEST: missing numeric tileWidth/tileHeight.")
    elif min(float(tw), float(th)) < min_tile_short:
        errs.append(
            f"VISUAL_AUDIT_TILES_TOO_SMALL: tile {tw}x{th} has short side < {min_tile_short}px; "
            f"re-run 'npm run smoke -- {slug}' at scale 0.5 (or larger)."
        )
    if manifest.get("cols") != 2 or manifest.get("perSheet") != 4:
        errs.append(
            f"VISUAL_AUDIT_LAYOUT: expected 2x2 sheets (cols=2, perSheet=4), got cols={manifest.get('cols')} perSheet={manifest.get('perSheet')}."
        )

    # 2. Freshness vs staged direction (and direction_mtime override)
    dm = direction_mtime
    if dm is None:
        dp = staged_dir / "direction.json"
        if dp.is_file():
            dm = dp.stat().st_mtime
    sheets = manifest.get("sheets")
    if not isinstance(sheets, list) or not sheets:
        errs.append("VISUAL_AUDIT_BAD_MANIFEST: no sheet files listed in manifest.")
        sheets = []
    for sh in sheets:
        sp = Path(str(sh))
        if not sp.is_absolute():
            sp = audit_dir / sp
        if not sp.is_file() or sp.stat().st_size <= 0:
            errs.append(f"MISSING VISUAL AUDIT SHEET: {sp}. Re-run 'npm run smoke -- {slug}'.")
            continue
        if dm is not None and sp.stat().st_mtime < dm:
            errs.append(f"STALE VISUAL AUDIT: direction.json is newer than {sp.name}. Re-run 'npm run smoke -- {slug}' and inspect every sheet!")

    # 3. Per-frame manifest evidence: every recorded frame must exist and cover all shots.
    frames = manifest.get("frames")
    frame_ids: set[str] = set()
    bad_shape: list[str] = []
    missing_files: list[str] = []
    stale_files: list[str] = []
    if not isinstance(frames, list) or not frames:
        errs.append("VISUAL_AUDIT_BAD_MANIFEST: manifest has no frames[] audit entries (re-run the updated smoke renderer).")
        frames = []
    for idx, fr in enumerate(frames):
        if not isinstance(fr, dict):
            bad_shape.append(f"frames[{idx}] not object")
            continue
        sid = str(fr.get("shotId") or "").strip()
        frame = fr.get("frame")
        file_val = fr.get("file")
        if not sid or not isinstance(frame, (int, float)) or isinstance(frame, bool) or not file_val or "meta" not in fr or not isinstance(fr.get("anchor"), bool):
            bad_shape.append(f"frames[{idx}]")
            continue
        frame_ids.add(sid)
        fp = Path(str(file_val))
        if not fp.is_absolute():
            cand = [audit_dir / fp, ROOT / fp]
            fp = next((c for c in cand if c.is_file()), cand[0])
        if not fp.is_file() or fp.stat().st_size <= 0:
            missing_files.append(str(file_val))
        elif dm is not None and fp.stat().st_mtime < dm - 1.0:
            stale_files.append(str(file_val))
    if bad_shape:
        errs.append(f"VISUAL_AUDIT_BAD_MANIFEST: malformed frames[] entries {bad_shape[:6]} (need shotId/frame/meta/file/anchor).")
    if missing_files:
        errs.append(f"VISUAL_AUDIT_MISSING_TILE_FILES: {missing_files[:6]} referenced by manifest do not exist.")
    if stale_files:
        errs.append(f"STALE VISUAL AUDIT TILES: {stale_files[:6]} are older than direction.json. Re-run smoke.")

    # 4. Coverage against project shots and manifest counts.
    expected = project_shot_ids(proj, staged_dir)
    if expected:
        missing_frame_ids = [sid for sid in expected if sid not in frame_ids]
        if missing_frame_ids:
            errs.append(
                f"VISUAL_AUDIT_MISSING_SHOTS: audited frames[] do not cover shot(s) {missing_frame_ids} "
                f"(covered {len(frame_ids & set(expected))}/{len(expected)}). Run full smoke (no --quick)."
            )
    if not manifest.get("fullCoverage"):
        errs.append(
            f"INCOMPLETE VISUAL AUDIT ({manifest.get('coveredShots')}/{manifest.get('totalShots')} shots, "
            f"missing {manifest.get('missingShots')}): run full 'npm run smoke -- {slug}' (no --quick/--shots)."
        )
    missing_ms = manifest.get("missingShots")
    if isinstance(missing_ms, list) and missing_ms:
        errs.append(f"INCOMPLETE VISUAL AUDIT: manifest still lists missingShots={missing_ms}.")
    try:
        cov = int(manifest.get("coveredShots") or 0)
        tot = int(manifest.get("totalShots") or 0)
        if tot <= 0 or cov < tot:
            errs.append(f"INCOMPLETE VISUAL AUDIT: coveredShots={cov} < totalShots={tot}.")
        if expected and cov < len(expected):
            errs.append(f"INCOMPLETE VISUAL AUDIT: manifest coveredShots={cov} < project shots={len(expected)}.")
    except (TypeError, ValueError):
        errs.append("VISUAL_AUDIT_BAD_MANIFEST: coveredShots/totalShots are not numeric.")
    return errs


def run(cmd: list[str], label: str) -> None:
    print(f"==> {label}: {' '.join(cmd)}")
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode != 0:
        raise SystemExit(f"FAILED at step '{label}' (exit {r.returncode})")


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 scripts/ship_check.py <slug-or-CompId>")
    slug, comp = resolve_slug(sys.argv[1])
    proj = ROOT / "projects" / slug
    staged = ROOT / "public" / "mc-preview" / slug / "short"

    # 1. Sets + Preflight (strict mode for frameworkVersion >= 2 projects)
    run([sys.executable, "scripts/mccheck/sets.py", slug], "sets.py")
    ak_path = proj / "anim" / "autokey.json"
    pj_path = proj / "anim" / "project.json"
    pj_cfg = json.loads(pj_path.read_text(encoding="utf-8")) if pj_path.is_file() else {}
    ak_ver = int(pj_cfg.get("frameworkVersion") or 1)
    if ak_path.is_file():
        try:
            ak_ver = max(ak_ver, int(json.loads(ak_path.read_text(encoding="utf-8")).get("frameworkVersion") or 1))
        except Exception as exc:
            raise SystemExit(f"BAD AUTOKEY JSON {ak_path}: {exc}. FIX: rebuild anim/autokey.json from story.py or build_autokey.py.")
    topic = str(pj_cfg.get("topic") or "")
    expected_thumb_size = (int(pj_cfg.get("width") or 1920), int(pj_cfg.get("height") or 1080)) if topic in ("story-time", "simulation") else (1080, 1920)
    pf_cmd = [sys.executable, "scripts/preflight.py", slug] + (["--strict"] if ak_ver >= 2 else [])
    run(pf_cmd, "preflight.py")

    # 2. Freshness guards
    nar = proj / "narration.md"
    words = proj / "audio" / "words.json"
    snd = proj / "sound.json"
    mix = proj / "audio" / "mix.mp3"
    ak = proj / "anim" / "autokey.json"
    st_dir = staged / "direction.json"
    st_mix = staged / "mix.mp3"

    is_sim = topic == "simulation"
    if not is_sim and not nar.is_file():
        raise SystemExit(f"MISSING NARRATION: projects/{slug}/narration.md not found. FIX: write narration.md (inside ```narration ... ```) or build story.py via beatkit.py.")
    if not snd.is_file():
        raise SystemExit(f"MISSING SOUND SPEC: projects/{slug}/sound.json not found. FIX: create sound.json before running ship_check.py.")
    if not ak.is_file():
        raise SystemExit(f"MISSING AUTOKEY: projects/{slug}/anim/autokey.json not found. FIX: run build_autokey.py or `python3 scripts/beatkit.py build projects/{slug}/story.py`.")
    if not is_sim and (not words.is_file() or words.stat().st_mtime < nar.stat().st_mtime):
        raise SystemExit(f"STALE AUDIO: narration.md is newer than audio/words.json. FIX: npm run tts -- {slug} && npm run narration -- build {slug} --require-alignment")
    if not mix.is_file() or mix.stat().st_mtime < (snd.stat().st_mtime if is_sim else max(snd.stat().st_mtime, nar.stat().st_mtime)):
        raise SystemExit(f"STALE MIX: audio/mix.mp3 is older than sound.json/narration.md. FIX: npm run sound -- build {slug}")
    if not st_dir.is_file() or st_dir.stat().st_mtime < (ak.stat().st_mtime if is_sim else max(ak.stat().st_mtime, words.stat().st_mtime)):
        raise SystemExit(f"STALE STAGE: short/direction.json is older than autokey.json/words.json. FIX: npm run stage -- {slug}")
    if not st_mix.is_file() or st_mix.stat().st_mtime < mix.stat().st_mtime:
        raise SystemExit(f"STALE STAGE MIX: short/mix.mp3 is older than audio/mix.mp3. FIX: npm run stage -- {slug}")

    # 3. Typecheck + check
    run(["npm", "run", "typecheck"], "npm run typecheck")
    run(["npm", "run", "check"], "npm run check")

    # 4. Full-shot visual smoke audit check (mandatory for frameworkVersion >= 2)
    audit_dir = ROOT / "out" / "smoke" / slug
    if ak_ver >= 2:
        v_errs = visual_audit_errors(slug, proj, audit_dir=audit_dir, staged_dir=staged)
        if v_errs:
            raise SystemExit(v_errs[0])
        am = json.loads((audit_dir / "audit_manifest.json").read_text(encoding="utf-8"))
        print(
            f"OK visual audit: {am.get('coveredShots')}/{am.get('totalShots')} shots, scale={am.get('scale')}, "
            f"tiles={am.get('tileWidth')}x{am.get('tileHeight')}, {len(am.get('frames') or [])} audited frames across {am.get('sheets')}"
        )

    # 4b. Mandatory written review (frameworkVersion >= 3): the owner's "no prose-only gate" companion.
    if ak_ver >= 3:
        shot_ids = project_shot_ids(proj, staged)
        rerrs = review_errors(slug, proj, shot_ids=shot_ids)
        if rerrs:
            raise SystemExit(rerrs[0])
    # 4c. Reference-study & anti-slop gate (hard FAIL on frameworkVersion >= 4).
    if ak_ver >= 4:
        import reference_gate
        rg_fails, rg_warns = reference_gate.check_reference_compliance(
            proj, strict_flag=True, fw_ver=ak_ver, require_real_shots=True
        )
        for _w in rg_warns:
            print(_w)
        if rg_fails:
            raise SystemExit(rg_fails[0])

    # 5. Thumbnail check
    thumb_candidates = [
        ROOT / "thumbnails" / f"thumb_{slug.replace('-', '_')}.png",
        ROOT / "thumbnails" / f"thumb_{slug.replace('-', '_').replace('_when_you_enter_a_room', '')}.png",
    ]
    thumb = next((t for t in thumb_candidates if t.is_file()), None)
    if not thumb:
        raise SystemExit(f"MISSING THUMBNAIL: expected {thumb_candidates[0].relative_to(ROOT)}. FIX: python3 scripts/thumbnail.py --comp {comp} ...")
    with Image.open(thumb) as im:
        im_size = im.size
    if im_size != expected_thumb_size:
        raise SystemExit(
            f"BAD THUMBNAIL SIZE {thumb}: got {im_size}, expected {expected_thumb_size}. "
            f"FIX: re-run python3 scripts/thumbnail.py --comp {comp} at {expected_thumb_size[0]}x{expected_thumb_size[1]}."
        )
    print(f"OK thumbnail: {thumb.relative_to(ROOT)} ({im_size[0]}x{im_size[1]})")

    print("\nALL SHIP CHECKS PASSED!")
    print(f"Next commands:\n  git add -A && git commit -m \"feat: add {slug}\" && git push origin main")
    print(f"  gh workflow run render.yml --ref main -f composition={comp} -f scale=1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
