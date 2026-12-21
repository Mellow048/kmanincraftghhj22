#!/usr/bin/env python3
"""tester.py — Launch the browser-based 3D Voxel Animation Pre-flight Tester (tools/tester/tester.html).

Zero-render, zero-Chromium local preview: serves the repo over 127.0.0.1 with no-store
headers so you can scrub cameras, actors, block sets, textures, captions, and audio in
seconds before spending ~1 hour on GitHub Actions smoke_render.mjs.

Usage:
  python3 scripts/tester.py                              # opens built-in demo / drop any folder
  python3 scripts/tester.py <slug>                       # auto-opens staged public/mc-preview/<slug>/ or projects/<slug>/
  python3 scripts/tester.py <slug> --raw                 # force projects/<slug>/ (autokey.json + *.voxel.json)
  python3 scripts/tester.py <slug> --watch --port 8765   # auto-reload every 5s when JSON changes
"""
from __future__ import annotations

import argparse
import functools
import http.server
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
        # Keep terminal quiet except errors
        if args and str(args[1]).startswith(("4", "5")):
            super().log_message(format, *args)


class ReuseTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def resolve_project_path(slug: str | None, force_raw: bool) -> str | None:
    if not slug:
        return None
    clean = slug.strip().strip("/")
    # Allow passing an explicit repo-relative directory path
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


def main() -> int:
    ap = argparse.ArgumentParser(description="Serve tools/tester/tester.html for instant 3D pre-flight preview.")
    ap.add_argument("slug", nargs="?", default=None, help="Project slug (or repo-relative folder path)")
    ap.add_argument("--raw", action="store_true", help="Open projects/<slug>/ even if public/mc-preview/<slug>/ exists")
    ap.add_argument("--watch", action="store_true", help="Enable 5s live-reload polling in tester.html")
    ap.add_argument("--port", type=int, default=8765, help="Local port on 127.0.0.1 (default: 8765)")
    ap.add_argument("--no-open", action="store_true", help="Print URL without opening a browser tab")
    args = ap.parse_args()

    tester_file = ROOT / "tools" / "tester" / "tester.html"
    if not tester_file.is_file():
        print(f"Missing {tester_file}", file=sys.stderr)
        return 1

    rel_proj = resolve_project_path(args.slug, args.raw)
    params: dict[str, str] = {}
    if rel_proj:
        params["project"] = f"/{rel_proj}"
    if args.watch:
        params["watch"] = "1"
    qs = f"?{urllib.parse.urlencode(params)}" if params else ""
    url = f"http://127.0.0.1:{args.port}/tools/tester/tester.html{qs}"

    handler = functools.partial(NoCacheHandler, directory=str(ROOT))
    print(f"Voxel Animation Pre-flight Tester ready:\n  {url}")
    if rel_proj:
        print(f"  Project: {rel_proj}")
        if rel_proj.startswith("projects/") and not (ROOT / rel_proj / "audio" / "words.json").is_file():
            print("  Note: raw mode estimates @word cues from narrationText until words.json exists.")
    print("Press Ctrl+C to stop.")

    try:
        with ReuseTCPServer(("127.0.0.1", args.port), handler) as httpd:
            if not args.no_open:
                try:
                    webbrowser.open(url)
                except Exception:
                    pass
            httpd.serve_forever()
    except OSError as exc:
        print(f"Could not bind 127.0.0.1:{args.port} ({exc}). Try --port 8766.", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
