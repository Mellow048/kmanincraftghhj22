#!/usr/bin/env python3
"""ci_gate.py — GitHub Actions gate for visual audit evidence and per-shot review.

Run after `node scripts/smoke_render.mjs <comp>` in CI:
  python3 scripts/ci_gate.py <slug-or-CompId>

Enforces the same evidence ship_check.py reads (manifest/sheets/tiles fresh vs direction.json,
scale >= 0.4, 2x2 sheets, every shot covered, and one concrete review.md line per shot for fw3).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ship_check  # noqa: E402


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 scripts/ci_gate.py <slug-or-CompId>")
    slug, _comp = ship_check.resolve_slug(sys.argv[1])
    proj = ROOT / "projects" / slug
    staged = ROOT / "public" / "mc-preview" / slug / "short"
    audit = ROOT / "out" / "smoke" / slug
    fw = 1
    for ver_p in (proj / "anim" / "project.json", proj / "anim" / "autokey.json"):
        if ver_p.is_file():
            try:
                fw = max(fw, int(json.loads(ver_p.read_text(encoding="utf-8")).get("frameworkVersion") or 1))
            except Exception:
                pass
    if fw >= 2:
        errs = ship_check.visual_audit_errors(slug, proj, audit_dir=audit, staged_dir=staged)
        if errs:
            print("\n".join(errs), file=sys.stderr)
            return 1
        am = json.loads((audit / "audit_manifest.json").read_text(encoding="utf-8"))
        print(
            f"OK visual audit: {am.get('coveredShots')}/{am.get('totalShots')} shots, "
            f"scale={am.get('scale')}, tiles={am.get('tileWidth')}x{am.get('tileHeight')}, "
            f"{len(am.get('frames') or [])} frames across {len(am.get('sheets') or [])} sheet(s)"
        )
    if fw >= 3:
        shot_ids = ship_check.project_shot_ids(proj, staged)
        rerrs = ship_check.review_errors(slug, proj, shot_ids=shot_ids)
        if rerrs:
            print("\n".join(rerrs), file=sys.stderr)
            return 1
        print(f"OK per-shot review: {len(shot_ids)} shot evidence line(s) in projects/{slug}/review.md")
    if fw >= 4:
        import reference_gate
        rg_fails, rg_warns = reference_gate.check_reference_compliance(
            proj, strict_flag=True, fw_ver=fw, require_real_shots=True
        )
        for _w in rg_warns:
            print(_w, file=sys.stderr)
        if rg_fails:
            print("\n".join(rg_fails), file=sys.stderr)
            return 1
        print(f"OK reference gate: projects/{slug}/PLAN.md + baseline checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
