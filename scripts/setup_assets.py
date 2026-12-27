#!/usr/bin/env python3
"""
setup_assets.py — Ensure Mojang base textures (mc-assets/), custom main-character skins,
FX textures (public/mc-preview/_fx/), and staged Remotion worlds are ready locally or in CI.

Never commits Mojang files to git: locally it uses an installed Minecraft client .jar
(~/.minecraft/versions/...); in GitHub Actions / clean environments it downloads the official
vanilla client.jar directly from Mojang's public piston-meta manifest (SHA-1 verified).

Usage:
  python3 scripts/setup_assets.py [--version 1.21.10] [--jar path/to/client.jar] [--stage <id>] [--force]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import time
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_VER = os.environ.get("MC_VERSION", "1.21.10")
PISTON_MANIFEST = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
CACHE_DIR = Path.home() / ".cache" / "mc-assets"
# The Mojang version manifest is a *network* dependency of every render. Keep the last one on disk so a
# piston-meta outage (or a rate limit) cannot take the whole render pipeline down with it.
MANIFEST_CACHE = CACHE_DIR / "version_manifest.json"


def fetch_json(url: str, tries: int = 4) -> dict:
    """GET + parse JSON, retrying transient failures. piston-meta drops connections (TLS EOF) often enough
    that a single attempt turns into a failed render; each retry waits a little longer."""
    last: Exception | None = None
    for i in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": "kmanincraftghhj22-ci/2.0"})
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:                      # noqa: BLE001 - any transport/parse failure is retryable
            last = e
            if i < tries - 1:
                time.sleep(2 + 4 * i)
                print(f"  retry {i + 1}/{tries - 1} for {url.split('/')[2]}: {e}")
    raise SystemExit(f"could not fetch {url}: {last}")


def sha1_of(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_local_jar(version: str, explicit: Path | None) -> Path | None:
    if explicit and explicit.is_file():
        return explicit
    env = os.environ.get("MC_JAR")
    if env and Path(env).is_file():
        return Path(env)
    mc_vers = Path.home() / ".minecraft" / "versions"
    preferred = mc_vers / version / f"{version}.jar"
    if preferred.is_file():
        return preferred
    cached = CACHE_DIR / version / f"{version}.jar"
    if cached.is_file():
        return cached
    in_repo = ROOT / "mc-assets" / version / f"{version}.jar"
    if in_repo.is_file():
        return in_repo
    if mc_vers.is_dir():
        for jar in sorted(mc_vers.glob("*/*.jar")):
            if jar.is_file() and jar.name == f"{jar.parent.name}.jar" and "Fabric" not in jar.name and "OptiFine" not in jar.name:
                return jar
    return None


def cached_manifest(version: str) -> dict | None:
    try:
        m = json.loads(MANIFEST_CACHE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return m if any(v.get("id") == version for v in m.get("versions", [])) else None


def download_vanilla_jar(version: str) -> Path:
    dest = CACHE_DIR / version / f"{version}.jar"
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"Fetching Mojang version manifest for {version}...")
    manifest = cached_manifest(version)
    if manifest is None:
        manifest = fetch_json(PISTON_MANIFEST)
        MANIFEST_CACHE.parent.mkdir(parents=True, exist_ok=True)
        MANIFEST_CACHE.write_text(json.dumps(manifest), encoding="utf-8")
    entry = next((v for v in manifest["versions"] if v["id"] == version), None)
    if entry is None:
        raise SystemExit(f"Minecraft version {version} not found in Mojang manifest")
    vmeta = fetch_json(entry["url"])
    client = vmeta["downloads"]["client"]
    url, expected_sha1 = client["url"], client["sha1"]
    if dest.is_file() and sha1_of(dest) == expected_sha1:
        print(f"Using cached vanilla jar {dest}")
        return dest
    print(f"Downloading vanilla {version} client.jar from piston-meta ({client.get('size', 0) // (1024 * 1024)} MB)...")
    tmp = dest.with_suffix(".jar.tmp")
    req = urllib.request.Request(url, headers={"User-Agent": "kmanincraftghhj22-ci/2.0"})
    with urllib.request.urlopen(req, timeout=180) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f)
    actual_sha1 = sha1_of(tmp)
    if actual_sha1 != expected_sha1:
        tmp.unlink(missing_ok=True)
        raise SystemExit(f"SHA-1 mismatch for {version}: got {actual_sha1}, expected {expected_sha1}")
    tmp.replace(dest)
    print(f"Verified vanilla jar -> {dest}")
    return dest


def sync_custom_skins() -> int:
    count = 0
    src_root = ROOT / "assets" / "skins"
    dst_root = ROOT / "mc-assets" / "custom" / "skins"
    for arm in ("wide", "slim"):
        src_dir = src_root / arm
        if not src_dir.is_dir():
            continue
        dst_dir = dst_root / arm
        dst_dir.mkdir(parents=True, exist_ok=True)
        for png in sorted(src_dir.glob("*.png")):
            shutil.copy2(png, dst_dir / png.name)
            count += 1
    # Also copy project-local skins if present
    proj_dir = ROOT / "projects"
    if proj_dir.is_dir():
        for skin_dir in proj_dir.glob("*/assets/skins"):
            for arm in ("wide", "slim"):
                sdir = skin_dir / arm
                if sdir.is_dir():
                    ddir = dst_root / arm
                    ddir.mkdir(parents=True, exist_ok=True)
                    for png in sorted(sdir.glob("*.png")):
                        shutil.copy2(png, ddir / png.name)
                        count += 1
    print(f"Synced {count} custom skin PNG(s) into mc-assets/custom/skins/")
    # Also sync 2D villager meme/troll face decals (simulation topic)
    face_src = ROOT / "assets" / "faces" / "meme"
    if face_src.is_dir():
        face_dst = ROOT / "mc-assets" / "custom" / "faces" / "meme"
        face_dst.mkdir(parents=True, exist_ok=True)
        fc = 0
        for png in sorted(face_src.glob("*.png")):
            shutil.copy2(png, face_dst / png.name)
            fc += 1
        print(f"Synced {fc} meme face decal PNG(s) into mc-assets/custom/faces/meme/")
    return count


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default=DEFAULT_VER)
    ap.add_argument("--jar", type=Path, default=None)
    ap.add_argument("--stage", default=None, help="Optional composition/project id to stage after asset setup")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--no-gate", action="store_true",
                    help="Stage without running the mcq gate (the gate scores craft, it does not "
                         "decide whether a film may be rendered; CI reports findings separately)")
    args = ap.parse_args()

    manifest_file = ROOT / "mc-assets" / "manifest.json"
    if args.force or not manifest_file.is_file():
        jar = find_local_jar(args.version, args.jar) or download_vanilla_jar(args.version)
        subprocess.run(
            [sys.executable, "-I", str(ROOT / "tools" / "mc_extract.py"), "--jar", str(jar), "--version", args.version],
            cwd=ROOT, check=True,
        )
    else:
        print(f"Manifest present at {manifest_file.relative_to(ROOT)}")

    sync_custom_skins()

    # Stage shared FX + font glyphs
    subprocess.run([sys.executable, str(ROOT / "scripts" / "mc_fx_textures.py")], cwd=ROOT, check=True)

    if args.stage:
        cmd = [sys.executable, str(ROOT / "scripts" / "stage_composition.py"), args.stage]
        if args.no_gate:
            cmd.append("--no-gate")
        subprocess.run(cmd, cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
