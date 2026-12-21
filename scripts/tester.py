#!/usr/bin/env python3
"""tester.py — Launch or duplicate the 3D Voxel Animation Pre-flight Tester.

`tools/tester/tester.html` is the CLEAN REUSABLE MASTER template — never bake a short into it.
For every short (especially when running 2-4 sessions in parallel), pass `--copy` to duplicate
it into a gitignored `tools/tester/tester-<slug>.html` with that short's project JSON +
narration embedded so the owner can even double-click it directly (`file://`) with zero server.

Multi-session safe:
  - Auto-picks the next free port starting at --port (8765, 8766, 8767, ...).
  - Isolates `localStorage` via `?session=<slug>` / preloaded slug.
  - `--copy` embeds raw voxel sets + autokey.json + shots.json + narration.md (+ words.json)
    into `tools/tester/tester-<slug>.html` (gitignored).
  - Over HTTP, if `public/mc-preview/<slug>/short/plan.json` exists and `--raw` is NOT passed,
    it also loads full PNG textures and synced `mix.mp3` via `?project=`.

Usage:
  python3 scripts/tester.py                                         # open clean master demo
  python3 scripts/tester.py <slug> --copy --raw --build-only        # create standalone tester-<slug>.html & exit
  python3 scripts/tester.py <slug> --copy --raw                     # duplicate + embed + open in browser
  python3 scripts/tester.py <slug> --copy --watch                   # duplicate + embed + live HTTP textures/audio
"""
from __future__ import annotations

import argparse
import base64
import functools
import http.server
import json
import re
import socketserver
import struct
import sys
import urllib.parse
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        if args and str(args[1]).startswith(("4", "5")):
            super().log_message(format, *args)


class ReuseTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def safe_session_name(raw: str) -> str:
    return re.sub(r"[^a-z0-9_-]+", "-", raw.lower()).strip("-") or "session"


def resolve_project_path(slug: str | None, force_raw: bool) -> tuple[str | None, str | None]:
    """Return (http_rel_path, raw_slug_dir_rel_path)."""
    if not slug:
        return None, None
    clean = slug.strip().strip("/")
    direct = ROOT / clean
    if direct.is_dir():
        rel = clean.rstrip("/") + "/"
        return rel, rel if (direct / "anim" / "autokey.json").is_file() else None
    staged = ROOT / "public" / "mc-preview" / clean
    raw = ROOT / "projects" / clean
    raw_rel = f"projects/{clean}/" if raw.is_dir() else None
    has_staged_dir = staged.is_dir() and (staged / "short" / "plan.json").is_file()
    if not force_raw and has_staged_dir:
        return f"public/mc-preview/{clean}/", raw_rel
    if raw_rel:
        return raw_rel, raw_rel
    raise SystemExit(f"Could not find project folder for '{slug}' (checked {staged} and {raw}).")


def collect_embed_files(slug: str, raw_rel: str | None, http_rel: str | None) -> list[list[str]]:
    """Collect compact JSON + narration files to embed directly into a standalone tester copy."""
    files: list[list[str]] = []
    seen: set[str] = set()

    def add_json(path: Path, rel_key: str) -> None:
        if rel_key in seen or not path.is_file():
            return
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
            files.append([rel_key, json.dumps(obj, separators=(",", ":"), ensure_ascii=False)])
            seen.add(rel_key)
        except Exception as exc:
            print(f"  Warning: skipped embedding {rel_key} ({exc})", file=sys.stderr)

    def add_text(path: Path, rel_key: str) -> None:
        if rel_key in seen or not path.is_file():
            return
        files.append([rel_key, path.read_text(encoding="utf-8")])
        seen.add(rel_key)

    base = ROOT / raw_rel if raw_rel else (ROOT / http_rel if http_rel else None)
    if base is None:
        return files

    # Always prefer raw voxel sets + autokey + shots when present so latest edits are immediately viewable
    if raw_rel:
        sets_dir = base / "sets"
        if sets_dir.is_dir():
            for p in sorted(sets_dir.glob("*.voxel.json")):
                add_json(p, f"sets/{p.name}")
        add_json(base / "anim" / "autokey.json", "anim/autokey.json")
        add_json(base / "anim" / "shots.json", "anim/shots.json")
        add_text(base / "narration.md", "narration.md")
        # Include words.json from raw audio/ or staged short/ if present
        raw_words = base / "audio" / "words.json"
        staged_words = ROOT / "public" / "mc-preview" / slug / "short" / "words.json"
        if raw_words.is_file():
            add_json(raw_words, "audio/words.json")
        elif staged_words.is_file():
            add_json(staged_words, "short/words.json")
    elif http_rel:
        # Fallback: embed staged plan + direction + words if no raw folder exists
        staged_base = ROOT / http_rel
        add_json(staged_base / "short" / "plan.json", "short/plan.json")
        add_json(staged_base / "short" / "direction.json", "short/direction.json")
        add_json(staged_base / "short" / "words.json", "short/words.json")
        for wj in sorted(staged_base.glob("*/world.json"))[:12]:
            add_json(wj, f"{wj.parent.name}/world.json")

    return files


EXTRA_BLOCK_TEX: dict[str, tuple[str, ...]] = {
    "grass_block": ("grass_block_top", "grass_block_side", "grass_block_side_overlay", "dirt"),
    "dirt_path": ("dirt_path_top", "dirt_path_side", "dirt"),
    "oak_log": ("oak_log", "oak_log_top"),
    "deepslate": ("deepslate", "deepslate_top"),
    "cake": ("cake_top", "cake_side", "cake_bottom"),
    "oak_door": ("oak_door_top", "oak_door_bottom"),
    "campfire": ("campfire_log", "campfire_log_lit", "campfire_fire"),
    "water": ("water_still",),
}


def collect_embed_textures(files: list[list[str]]) -> tuple[dict[str, str], dict[str, dict[str, int]]]:
    """Embed local mc-assets vanilla block PNGs into a GITIGNORED standalone tester copy only.

    Never called on the tracked master tools/tester/tester.html.
    """
    tex_dir = ROOT / "mc-assets" / "vanilla" / "1.21.10" / "textures" / "block"
    if not tex_dir.is_dir():
        return {}, {}
    stems: set[str] = set()
    for key, text in files:
        if not key.endswith(".voxel.json"):
            continue
        try:
            vj = json.loads(text)
        except Exception:
            continue
        for raw in (vj.get("palette") or {}).values():
            base = str(raw).split(":", 1)[-1].split("[", 1)[0]
            if base == "air":
                continue
            stems.add(base)
            for extra in EXTRA_BLOCK_TEX.get(base, ()):
                stems.add(extra)
    textures: dict[str, str] = {}
    tex_meta: dict[str, dict[str, int]] = {}
    for stem in sorted(stems):
        p = tex_dir / f"{stem}.png"
        if not p.is_file():
            continue
        raw = p.read_bytes()
        textures[f"block/{stem}"] = "data:image/png;base64," + base64.b64encode(raw).decode("ascii")
        # Read PNG IHDR width/height to detect animated vertical strips (e.g. water_still, campfire_fire)
        if len(raw) >= 24 and raw[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", raw[16:24])
            if w > 0 and h > w and h % w == 0:
                tex_meta[f"block/{stem}"] = {"frames": h // w}
    return textures, tex_meta


def write_duplicated_copy(
    base_html: Path,
    out_html: Path,
    slug: str,
    files: list[list[str]],
    textures: dict[str, str] | None = None,
    tex_meta: dict[str, dict[str, int]] | None = None,
) -> int:
    html = base_html.read_text(encoding="utf-8")
    obj: dict[str, object] = {"slug": slug, "files": files}
    if textures:
        obj["textures"] = textures
    if tex_meta:
        obj["texMeta"] = tex_meta
    payload = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
    # Prevent closing </script> tags inside embedded text from breaking HTML parsing
    payload = payload.replace("</script", "<\\/script").replace("</SCRIPT", "<\\/SCRIPT")
    inject = f'    <script>window.__PRELOADED_PROJECT__={payload};</script>\n    <script type="module">'
    marker = '    <script type="module">'
    if marker not in html:
        raise SystemExit(f"Could not find module script marker in {base_html}")
    updated = html.replace(marker, inject, 1)
    # Give each duplicate a clear browser tab title
    updated = re.sub(r"<title>.*?</title>", f"<title>Voxel Tester — {slug}</title>", updated, count=1)
    out_html.write_text(updated, encoding="utf-8")
    return len(updated.encode("utf-8"))


def bind_free_server(start_port: int, handler) -> tuple[ReuseTCPServer, int]:
    for port in range(start_port, start_port + 50):
        try:
            return ReuseTCPServer(("127.0.0.1", port), handler), port
        except OSError:
            continue
    raise SystemExit(f"No free port found between {start_port} and {start_port + 49}.")


def main() -> int:
    ap = argparse.ArgumentParser(description="Serve or duplicate tools/tester/tester.html for instant 3D pre-flight preview.")
    ap.add_argument("slug", nargs="?", default=None, help="Project slug (or repo-relative folder path)")
    ap.add_argument("--raw", action="store_true", help="Open/embed projects/<slug>/ even if public/mc-preview/<slug>/ exists")
    ap.add_argument("--copy", action="store_true", help="Duplicate master tester.html -> tools/tester/tester-<slug>.html (gitignored) with project embedded")
    ap.add_argument("--build-only", action="store_true", help="With --copy: write the standalone HTML copy and exit (do not start a server)")
    ap.add_argument("--out", default=None, help="Optional custom output filename inside tools/tester/ when using --copy")
    ap.add_argument("--session", default=None, help="Custom localStorage session name (default: slug)")
    ap.add_argument("--watch", action="store_true", help="Enable 5s live-reload polling in tester.html over HTTP")
    ap.add_argument("--port", type=int, default=8765, help="Starting local port on 127.0.0.1 (auto-increments if busy)")
    ap.add_argument("--no-open", action="store_true", help="Print URL without opening a browser tab")
    args = ap.parse_args()

    base_html = ROOT / "tools" / "tester" / "tester.html"
    if not base_html.is_file():
        print(f"Missing {base_html}", file=sys.stderr)
        return 1

    http_rel, raw_rel = resolve_project_path(args.slug, args.raw)
    slug_name = Path(raw_rel or http_rel).name if (raw_rel or http_rel) else "default"
    session = safe_session_name(args.session or slug_name)

    served_html = base_html
    if args.copy:
        dup_name = args.out or f"tester-{session}.html"
        if not dup_name.startswith("tester-"):
            dup_name = f"tester-{dup_name}"
        if not dup_name.endswith(".html"):
            dup_name += ".html"
        served_html = ROOT / "tools" / "tester" / dup_name
        embed_files = collect_embed_files(slug_name, raw_rel, http_rel)
        embed_tex, embed_meta = collect_embed_textures(embed_files)
        size_bytes = write_duplicated_copy(base_html, served_html, session, embed_files, embed_tex, embed_meta)
        print(
            f"Created standalone copy: tools/tester/{dup_name} "
            f"({len(embed_files)} embedded files, {len(embed_tex)} block textures, {size_bytes/1024:.1f} KB)",
            flush=True,
        )
        print(f"  Direct file URL: file://{served_html}", flush=True)
        if args.build_only:
            return 0
    elif args.build_only:
        raise SystemExit("--build-only requires --copy.")

    params: dict[str, str] = {"session": session}
    if http_rel and (not args.copy or not args.raw):
        params["project"] = f"/{http_rel}"
    if args.watch:
        params["watch"] = "1"
    qs = f"?{urllib.parse.urlencode(params)}"

    handler = functools.partial(NoCacheHandler, directory=str(ROOT))
    httpd, port = bind_free_server(args.port, handler)
    url = f"http://127.0.0.1:{port}/tools/tester/{served_html.name}{qs}"

    print(f"Voxel Animation Pre-flight Tester ready (session={session}):\n  {url}", flush=True)
    if port != args.port:
        print(f"  Note: port {args.port} was busy (another session running), using {port}.", flush=True)
    if http_rel:
        print(f"  Project: {http_rel}", flush=True)
        if http_rel.startswith("projects/") and not (ROOT / http_rel / "audio" / "words.json").is_file():
            print("  Note: raw mode uses narration.md / narrationText captions until words.json exists.", flush=True)
    print("Press Ctrl+C to stop.", flush=True)

    try:
        with httpd:
            if not args.no_open:
                try:
                    webbrowser.open(url)
                except Exception:
                    pass
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
