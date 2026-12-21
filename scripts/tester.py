#!/usr/bin/env python3
"""tester.py — Launch the browser-based 3D Voxel Animation Pre-flight Tester (tools/tester/tester.html).

Zero-render, zero-Chromium local preview: serves the repo over 127.0.0.1 with no-store
headers so you can scrub cameras, actors, block sets, textures, captions, and audio in
seconds before spending ~1 hour on GitHub Actions smoke_render.mjs.

Multi-session safe (2-4 shorts in parallel):
  - Auto-picks the next free port starting at --port (8765, 8766, 8767, ...).
  - Passes ?session=<slug> so localStorage (notes, drafts, prefs, recovery) never collides.
  - Use --copy to duplicate tools/tester/tester.html -> tools/tester/tester-<slug>.html
    (gitignored) so each session has its own standalone HTML tab/file.

Usage:
  python3 scripts/tester.py                                    # built-in demo / drop any folder
  python3 scripts/tester.py <slug>                             # staged public/mc-preview/<slug>/ or projects/<slug>/
  python3 scripts/tester.py <slug> --copy                      # duplicate HTML as tools/tester/tester-<slug>.html
  python3 scripts/tester.py <slug> --raw --watch               # force projects/<slug>/ with 5s live-reload
"""
from __future__ import annotations

import argparse
import functools
import http.server
import re
import shutil
import socketserver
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


def resolve_project_path(slug: str | None, force_raw: bool) -> str | None:
    if not slug:
        return None
    clean = slug.strip().strip("/")
    direct = ROOT / clean
    if direct.is_dir():
        return clean.rstrip("/") + "/"
    staged = ROOT / "public" / "mc-preview" / clean
    raw = ROOT / "projects" / clean
    has_staged_dir = staged.is_dir() and (staged / "short" / "plan.json").is_file()
    if not force_raw and has_staged_dir:
        return f"public/mc-preview/{clean}/"
    if raw.is_dir():
        return f"projects/{clean}/"
    raise SystemExit(f"Could not find project folder for '{slug}' (checked {staged} and {raw}).")


def bind_free_server(start_port: int, handler) -> tuple[ReuseTCPServer, int]:
    for port in range(start_port, start_port + 50):
        try:
            return ReuseTCPServer(("127.0.0.1", port), handler), port
        except OSError:
            continue
    raise SystemExit(f"No free port found between {start_port} and {start_port + 49}.")


def main() -> int:
    ap = argparse.ArgumentParser(description="Serve tools/tester/tester.html for instant 3D pre-flight preview.")
    ap.add_argument("slug", nargs="?", default=None, help="Project slug (or repo-relative folder path)")
    ap.add_argument("--raw", action="store_true", help="Open projects/<slug>/ even if public/mc-preview/<slug>/ exists")
    ap.add_argument("--copy", action="store_true", help="Duplicate tester.html -> tools/tester/tester-<slug>.html (gitignored) for multi-session isolation")
    ap.add_argument("--session", default=None, help="Custom localStorage session name (default: slug)")
    ap.add_argument("--watch", action="store_true", help="Enable 5s live-reload polling in tester.html")
    ap.add_argument("--port", type=int, default=8765, help="Starting local port on 127.0.0.1 (auto-increments if busy)")
    ap.add_argument("--no-open", action="store_true", help="Print URL without opening a browser tab")
    args = ap.parse_args()

    base_html = ROOT / "tools" / "tester" / "tester.html"
    if not base_html.is_file():
        print(f"Missing {base_html}", file=sys.stderr)
        return 1

    rel_proj = resolve_project_path(args.slug, args.raw)
    session = safe_session_name(args.session or (Path(rel_proj).name if rel_proj else "default"))

    served_html = base_html
    if args.copy:
        dup_name = f"tester-{session}.html"
        served_html = ROOT / "tools" / "tester" / dup_name
        shutil.copy2(base_html, served_html)
        print(f"  Duplicated: tools/tester/{dup_name} (gitignored local session copy)")

    params: dict[str, str] = {"session": session}
    if rel_proj:
        params["project"] = f"/{rel_proj}"
    if args.watch:
        params["watch"] = "1"
    qs = f"?{urllib.parse.urlencode(params)}"

    handler = functools.partial(NoCacheHandler, directory=str(ROOT))
    httpd, port = bind_free_server(args.port, handler)
    url = f"http://127.0.0.1:{port}/tools/tester/{served_html.name}{qs}"

    print(f"Voxel Animation Pre-flight Tester ready (session={session}):\n  {url}")
    if port != args.port:
        print(f"  Note: port {args.port} was busy (another session running), using {port}.")
    if rel_proj:
        print(f"  Project: {rel_proj}")
        if rel_proj.startswith("projects/") and not (ROOT / rel_proj / "audio" / "words.json").is_file():
            print("  Note: raw mode estimates @word cues from narrationText until words.json exists.")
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
