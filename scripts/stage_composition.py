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
    fx_gen = ROOT / "scripts" / "mc_fx_textures.py"
    if fx_gen.is_file() and (not fx_index.is_file() or fx_gen.stat().st_mtime > fx_index.stat().st_mtime):
        print("Generating procedural FX textures via scripts/mc_fx_textures.py ...")
        subprocess.run([sys.executable, str(fx_gen)], cwd=ROOT, check=True)


def stage_demo():
    ensure_assets()
    subprocess.run([sys.executable, str(ROOT / "demo" / "build_demo.py")], cwd=ROOT, check=True)


def _run_tee(cmd: list[str], buf: list[str] | None = None) -> None:
    if buf is None:
        subprocess.run(cmd, cwd=ROOT, check=True)
        return
    p = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    assert p.stdout is not None
    for line in p.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
        buf.append(line)
    if p.wait():
        raise subprocess.CalledProcessError(p.returncode, cmd)


def _stage_project_inner(slug: str, base: str, no_gate: bool, buf: list[str] | None = None):
    proj = ROOT / "projects" / slug
    # Auto-rebuild stale Python generators so edited build_sets.py / build_autokey.py never stay out of date
    sets_dir = proj / "sets"
    bsets = sets_dir / "build_sets.py"
    if bsets.is_file():
        voxs = list(sets_dir.glob("*.voxel.json"))
        spots = sets_dir / "spots.json"
        stale_spots = (not spots.is_file()) or bsets.stat().st_mtime > spots.stat().st_mtime
        if not voxs or stale_spots or bsets.stat().st_mtime > max(v.stat().st_mtime for v in voxs):
            _run_tee([sys.executable, str(bsets)], buf)
    bauto = proj / "anim" / "build_autokey.py"
    ak_json = proj / "anim" / "autokey.json"
    # Re-anchor word-timed shots whenever the aligned narration clock or shot table changes too.
    deps = [bauto, proj / "audio" / "timing.json", proj / "anim" / "shots.json", sets_dir / "spots.json"]
    newest_dep = max((p.stat().st_mtime for p in deps if p.is_file()), default=0.0)
    if bauto.is_file() and (not ak_json.is_file() or newest_dep > ak_json.stat().st_mtime):
        _run_tee([sys.executable, str(bauto)], buf)

    # Fast schema & FX preflight BEFORE staging voxels
    pf = ROOT / "scripts" / "preflight.py"
    if pf.is_file():
        _run_tee([sys.executable, str(pf), slug], buf)

    # Stage every voxel set in projects/<slug>/sets/*.voxel.json
    stage_root = ROOT / "public" / "mc-preview" / slug
    for vox in sorted(sets_dir.glob("*.voxel.json")):
        set_id = json.loads(vox.read_text(encoding="utf-8")).get("id") or vox.stem.replace(".voxel", "")
        out = stage_root / set_id
        _run_tee(["node", str(ROOT / "src" / "director" / "mc.ts"), "mc-stage", str(vox), "--out", str(out)], buf)
        bd = sets_dir / f"{set_id}.backdrop.json"
        if bd.is_file():
            shutil.copy2(bd, out / "backdrop.json")

    # Build plan.json + direction.json via mcshort/build.py (runs framing check & mcq gate unless --no-gate)
    cmd = [sys.executable, str(ROOT / "scripts" / "mcshort" / "build.py"), slug, "--base", base]
    if no_gate:
        cmd.append("--no-gate")
    _run_tee(cmd, buf)

    # Stage optional captions (words.json) & mixed audio (mix.mp3)
    out_base = stage_root / base
    words = proj / "audio" / "words.json"
    if words.is_file():
        shutil.copy2(words, out_base / "words.json")
    mix = proj / "audio" / "mix.mp3"
    if mix.is_file():
        shutil.copy2(mix, out_base / "mix.mp3")
    print(f"Staged project {slug} -> {out_base.relative_to(ROOT)}")


def stage_project(slug: str, base: str = "short", no_gate: bool = False):
    ensure_assets()
    proj = ROOT / "projects" / slug
    if not proj.is_dir():
        raise SystemExit(f"Unknown composition or project: {slug}")

    auto = None
    if (ROOT / "scripts" / "ci_autobuild.py").is_file():
        sys.path.insert(0, str(ROOT / "scripts"))
        import ci_autobuild  # noqa: E402

        auto = ci_autobuild.load(slug)
        if auto:
            import traceback
            buf = []
            err: BaseException | None = None
            try:
                ci_autobuild.prepare(slug, auto)
                if any(x.startswith(("voice/narration failed", "voice/narration crashed", "pip install"))
                       for x in auto["_state"]["failures"]):
                    ci_autobuild.post(slug, auto, None, "")
                    return
                ci_autobuild.reanchor(slug, auto)
                _stage_project_inner(slug, base, no_gate, buf)
            except BaseException as e:  # capture bootstrap/stage/gate crashes, commit diagnostics, then fail the job
                if isinstance(e, SystemExit):
                    raise
                err = e
                (ROOT / "projects" / slug / "qa").mkdir(parents=True, exist_ok=True)
                (ROOT / "projects" / slug / "qa" / "bootstrap_error.txt").write_text(traceback.format_exc(), encoding="utf-8")
            ci_autobuild.post(slug, auto, err, "".join(buf))
            return

    _stage_project_inner(slug, base, no_gate)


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
