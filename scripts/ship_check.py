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


def review_errors(slug: str, proj: Path) -> list[str]:
    """Return missing review.md sections ([] = complete). Required for frameworkVersion >= 3."""
    review_p = proj / "review.md"
    if not review_p.is_file():
        return [f"MISSING REVIEW: write projects/{slug}/review.md (card/premise, gate output, frames inspected, fixes made, kept WARNs, answers to the 4 self-review questions)."]
    review_txt = review_p.read_text(encoding="utf-8").lower()
    req_groups = {
        "card or premise": ("card", "premise", "logline"),
        "gate output": ("preflight", "gate", "check_prop", "0 fail"),
        "frames inspected": ("frame", "smoke", "sheet", "still"),
        "fixes made": ("fix", "changed", "rework"),
        "kept WARNs": ("warn",),
        "self-review answers": ("mute", "at its word", "watched", "follow it"),
    }
    missing = [label for label, keys in req_groups.items() if not any(k in review_txt for k in keys)]
    if missing:
        return [f"INCOMPLETE REVIEW projects/{slug}/review.md: missing {missing}. Must document card/premise, gate output, frames inspected, fixes, kept WARNs, and the 4 self-review answers."]
    return []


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
    ak_ver = 1
    if ak_path.is_file():
        ak_ver = int(json.loads(ak_path.read_text(encoding="utf-8")).get("frameworkVersion") or 1)
    pj_path = proj / "anim" / "project.json"
    pj_cfg = json.loads(pj_path.read_text(encoding="utf-8")) if pj_path.is_file() else {}
    topic = str(pj_cfg.get("topic") or "")
    expected_thumb_size = (int(pj_cfg.get("width") or 1920), int(pj_cfg.get("height") or 1080)) if topic == "story-time" else (1080, 1920)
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

    if not words.is_file() or words.stat().st_mtime < nar.stat().st_mtime:
        raise SystemExit(f"STALE AUDIO: narration.md is newer than audio/words.json. Run: npm run tts -- {slug} && npm run narration -- build {slug} --require-alignment")
    if not mix.is_file() or mix.stat().st_mtime < max(snd.stat().st_mtime, nar.stat().st_mtime):
        raise SystemExit(f"STALE MIX: audio/mix.mp3 is older than sound.json/narration.md. Run: npm run sound -- build {slug}")
    if not st_dir.is_file() or st_dir.stat().st_mtime < max(ak.stat().st_mtime, words.stat().st_mtime):
        raise SystemExit(f"STALE STAGE: short/direction.json is older than autokey.json/words.json. Run: npm run stage -- {slug}")
    if not st_mix.is_file() or st_mix.stat().st_mtime < mix.stat().st_mtime:
        raise SystemExit(f"STALE STAGE MIX: re-run npm run stage -- {slug} to copy updated mix.mp3")

    # 3. Typecheck + check
    run(["npm", "run", "typecheck"], "npm run typecheck")
    run(["npm", "run", "check"], "npm run check")

    # 4. Full-shot visual smoke audit check (mandatory for frameworkVersion >= 2)
    audit_dir = ROOT / "out" / "smoke" / slug
    sheet1 = audit_dir / "sheet.png"
    manifest_p = audit_dir / "audit_manifest.json"
    if ak_ver >= 2:
        if not sheet1.is_file() or not manifest_p.is_file():
            raise SystemExit(
                f"MISSING VISUAL AUDIT: run 'npm run smoke -- {slug}' and inspect ALL out/smoke/{slug}/sheet*.png with Read before shipping!"
            )
        if sheet1.stat().st_mtime < st_dir.stat().st_mtime:
            raise SystemExit(
                f"STALE VISUAL AUDIT: direction.json is newer than {sheet1.relative_to(ROOT)}. Re-run 'npm run smoke -- {slug}' and visually inspect every sheet!"
            )
        am = json.loads(manifest_p.read_text(encoding="utf-8"))
        min_storytime_cov = min(16, int(am.get("totalShots") or 16))
        if topic == "story-time":
            if int(am.get("coveredShots") or 0) < min_storytime_cov:
                raise SystemExit(
                    f"INCOMPLETE VISUAL AUDIT ({am.get('coveredShots')}/{am.get('totalShots')} shots): StoryTime requires >= {min_storytime_cov} smoke frames across chapters (npm run smoke -- {slug} --quick or full)!"
                )
        elif not am.get("fullCoverage"):
            raise SystemExit(
                f"INCOMPLETE VISUAL AUDIT ({am.get('coveredShots')}/{am.get('totalShots')} shots, missing {am.get('missingShots')}): run full 'npm run smoke -- {slug}' (no --quick)!"
            )
        print(f"OK visual audit: {am.get('coveredShots')}/{am.get('totalShots')} shots across {am.get('sheets')}")

    # 4b. Mandatory written review (frameworkVersion >= 3): the owner's "no prose-only gate" companion.
    if ak_ver >= 3:
        rerrs = review_errors(slug, proj)
        if rerrs:
            raise SystemExit(rerrs[0])

    # 5. Thumbnail check
    thumb_candidates = [
        ROOT / "thumbnails" / f"thumb_{slug.replace('-', '_')}.png",
        ROOT / "thumbnails" / f"thumb_{slug.replace('-', '_').replace('_when_you_enter_a_room', '')}.png",
    ]
    thumb = next((t for t in thumb_candidates if t.is_file()), None)
    if not thumb:
        raise SystemExit(f"MISSING THUMBNAIL: expected {thumb_candidates[0].relative_to(ROOT)} (run scripts/thumbnail.py --comp {comp} ...)")
    im = Image.open(thumb)
    if im.size != expected_thumb_size:
        raise SystemExit(f"BAD THUMBNAIL SIZE {thumb}: got {im.size}, expected {expected_thumb_size}")
    print(f"OK thumbnail: {thumb.relative_to(ROOT)} ({im.size[0]}x{im.size[1]})")

    print("\nALL SHIP CHECKS PASSED!")
    print(f"Next commands:\n  git add -A && git commit -m \"feat: add {slug}\" && git push origin main")
    print(f"  gh workflow run render.yml --ref main -f composition={comp} -f scale=1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
