#!/usr/bin/env python3
"""
stage_composition.py — Stage a Remotion composition (McDemo, McPreview, or any projects/<slug>/)
into public/mc-preview/ so Remotion can render it locally or in GitHub Actions.

Usage:
  python3 scripts/stage_composition.py McDemo
  python3 scripts/stage_composition.py <slug> [--base short]
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ensure_assets():
    """Bootstrap gitignored Mojang vanilla textures + procedural FX if absent on a fresh checkout."""
    mc_assets = ROOT / "mc-assets"
    fx_index = ROOT / "public" / "mc-preview" / "_fx" / "index.json"
    has_vanilla = (mc_assets / "vanilla").is_dir() and any((mc_assets / "vanilla").iterdir())
    if not (mc_assets / "manifest.json").is_file() or not has_vanilla:
        print("Bootstrapping Minecraft vanilla textures via scripts/setup_assets.py ...")
        subprocess.run([sys.executable, str(ROOT / "scripts" / "setup_assets.py")], cwd=ROOT, check=True)
    if not fx_index.is_file() and (ROOT / "scripts" / "mc_fx_textures.py").is_file():
        print("Generating procedural FX textures via scripts/mc_fx_textures.py ...")
        subprocess.run([sys.executable, str(ROOT / "scripts" / "mc_fx_textures.py")], cwd=ROOT, check=True)
    # Mirror simulation meme face decals into public/mc-assets/custom/faces/meme/ so Remotion's static URL never 404s
    meme_src = ROOT / "assets" / "faces" / "meme"
    if meme_src.is_dir():
        meme_dst = ROOT / "public" / "mc-assets" / "custom" / "faces" / "meme"
        meme_dst.mkdir(parents=True, exist_ok=True)
        for png in sorted(meme_src.glob("*.png")):
            target = meme_dst / png.name
            if not target.is_file() or target.stat().st_mtime_ns < png.stat().st_mtime_ns:
                shutil.copy2(png, target)


def stage_demo():
    ensure_assets()
    subprocess.run([sys.executable, str(ROOT / "demo" / "build_demo.py")], cwd=ROOT, check=True)


def stage_project(slug: str, base: str = "short", no_gate: bool = False):
    ensure_assets()
    proj = ROOT / "projects" / slug
    if not proj.is_dir():
        raise SystemExit(f"Unknown composition or project: {slug}")

    # Auto-rebuild stale Python generators so edited build_sets.py / build_autokey.py never stay out of date
    sets_dir = proj / "sets"
    bsets = sets_dir / "build_sets.py"
    if bsets.is_file():
        voxs = list(sets_dir.glob("*.voxel.json"))
        if not voxs or bsets.stat().st_mtime > max(v.stat().st_mtime for v in voxs):
            subprocess.run([sys.executable, str(bsets)], cwd=ROOT, check=True)
    bauto = proj / "anim" / "build_autokey.py"
    ak_json = proj / "anim" / "autokey.json"
    if bauto.is_file() and (not ak_json.is_file() or bauto.stat().st_mtime > ak_json.stat().st_mtime):
        subprocess.run([sys.executable, str(bauto)], cwd=ROOT, check=True)

    # Bake sightline-checked raw.cam keys. BeatKit/SimKit bake these at authoring time, but a
    # fresh regeneration via build_autokey.py drops them, silently reverting framing to the
    # unchecked director solve in mcshort/build.py (mass BEHIND/SEE/OFFSCREEN gate failures).
    if ak_json.is_file():
        try:
            if str(ROOT / "scripts") not in sys.path:
                sys.path.insert(0, str(ROOT / "scripts"))
            from mcshort.cam_bake import bake_raw_cams
            bake_raw_cams(proj)
        except Exception as e:
            print(f"stage_composition: raw.cam bake skipped ({e})")

    # Drop stale staged direction.json if autokey.json/sets changed so preflight checks fresh geometry only
    stage_root = ROOT / "public" / "mc-preview" / slug
    stale_dir = stage_root / base / "direction.json"
    if stale_dir.is_file() and ak_json.is_file() and ak_json.stat().st_mtime > stale_dir.stat().st_mtime:
        stale_dir.unlink()

    # Fast schema & FX preflight BEFORE staging voxels
    pf = ROOT / "scripts" / "preflight.py"
    if pf.is_file():
        subprocess.run([sys.executable, str(pf), slug, "--pre-stage"], cwd=ROOT, check=True)

    # Stage every voxel set in projects/<slug>/sets/*.voxel.json
    stage_root = ROOT / "public" / "mc-preview" / slug
    for vox in sorted(sets_dir.glob("*.voxel.json")):
        set_id = json.loads(vox.read_text(encoding="utf-8")).get("id") or vox.stem.replace(".voxel", "")
        out = stage_root / set_id
        subprocess.run(
            ["node", str(ROOT / "src" / "director" / "mc.ts"), "mc-stage", str(vox), "--out", str(out)],
            cwd=ROOT, check=True,
        )
        bd = sets_dir / f"{set_id}.backdrop.json"
        if bd.is_file():
            shutil.copy2(bd, out / "backdrop.json")

    # Build plan.json + direction.json via mcshort/build.py (runs framing check & mcq gate unless --no-gate)
    cmd = [sys.executable, str(ROOT / "scripts" / "mcshort" / "build.py"), slug, "--base", base]
    if no_gate:
        cmd.append("--no-gate")
    # Capture the child's output: a bare CalledProcessError hides WHY the plan/direction build failed,
    # and in CI that traceback is all a maintainer ever sees.
    run = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    sys.stdout.write(run.stdout)
    sys.stderr.write(run.stderr)
    if run.returncode:
        tail = (run.stderr or run.stdout or "").strip().splitlines()[-25:]
        raise SystemExit(
            f"stage_composition: mcshort/build.py failed for '{slug}' (exit {run.returncode}).\n"
            "---- last lines of the plan/direction build ----\n" + "\n".join(tail)
        )

    # Re-run preflight AFTER mcshort/build.py writes direction.json so staged framing checks
    # (PROP_OFFSCREEN, KEY_TELEPORT, DIALOGUE_PARTNER_OFFSCREEN, CAM_RAY_BLOCKED) inspect the fresh file!
    if pf.is_file() and not no_gate:
        subprocess.run([sys.executable, str(pf), slug], cwd=ROOT, check=True)

    # Stage optional captions (words.json), mixed audio (mix.mp3), & StoryTime media/ assets
    out_base = stage_root / base
    words = proj / "audio" / "words.json"
    if words.is_file():
        shutil.copy2(words, out_base / "words.json")
    mix = proj / "audio" / "mix.mp3"
    if mix.is_file():
        shutil.copy2(mix, out_base / "mix.mp3")
    media_src = proj / "media"
    if media_src.is_dir():
        media_dst = out_base / "media"
        media_dst.mkdir(parents=True, exist_ok=True)
        for mf in media_src.iterdir():
            if not mf.is_file() or mf.name == "sources.json" or mf.name.endswith("_inspect.png"):
                continue
            if mf.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp", ".mp4", ".mov", ".webm"):
                shutil.copy2(mf, media_dst / mf.name)
    print(f"Staged project {slug} -> {out_base.relative_to(ROOT)}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("composition", help="McDemo, McPreview, or project slug / CompId")
    ap.add_argument("--base", default="short")
    ap.add_argument("--no-gate", action="store_true", help="Skip mcq.py gate verification")
    args = ap.parse_args()

    comp = args.composition
    if comp in ("McDemo", "McPreview", "demo"):
        stage_demo()
        return 0

    # Match either slug directly or PascalCase CompId -> project slug
    if (ROOT / "projects" / comp).is_dir():
        stage_project(comp, args.base, no_gate=args.no_gate)
        return 0

    for p in sorted((ROOT / "projects").glob("*/anim/project.json")):
        cfg = json.loads(p.read_text(encoding="utf-8"))
        if comp in (cfg.get("comp"), cfg.get("comp60"), cfg.get("slug")):
            stage_project(cfg["slug"], args.base, no_gate=args.no_gate)
            return 0

    raise SystemExit(f"No demo or project matched '{comp}'")


if __name__ == "__main__":
    raise SystemExit(main())
