#!/usr/bin/env python3
"""
fetch_media.py — Verified online research, photo/clip fair-use trimmer, and skin fetcher for StoryTime.

Capabilities:
  - search-yt    : Search real YouTube videos (titles, dates, views, thumbnails, URLs) for factual grounding.
  - search-wiki  : Fetch concise Wikipedia summary & verified Wikimedia image URLs (with clear User-Agent).
  - image        : Download (or import --from-file) a photo into projects/<slug>/media/, validate via PIL, log sources.json.
  - clip         : Download/trim a STRICT <= 7.0s fair-use video clip via yt-dlp + ffmpeg (muted by default!), extract 3-frame *_inspect.png for agent vision audit.
  - skin         : Fetch a 64x64 Minecraft player skin from Mojang username or URL into assets/skins/wide/<name>.png.
  - audit        : Validate media durations (ffprobe <= 7.5s) and image integrity for projects/<slug>/media/.

Note for sandboxed/offline environments (e.g. restricted cloud containers):
  If outbound HTTP is blocked, pass local reference images/clips via `--from-file <path>` and still obey
  the strict <= 7.0s clip limit and read_file vision inspection.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "kmanincraft-storytime/2.0 (media-research; contact: local)"
MAX_CLIP_SEC = 7.0


def _media_dir(slug: str) -> Path:
    d = ROOT / "projects" / slug / "media"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _load_sources(mdir: Path) -> dict:
    p = mdir / "sources.json"
    if p.is_file():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"items": {}}


def _save_sources(mdir: Path, data: dict) -> None:
    p = mdir / "sources.json"
    p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _parse_time(val: str) -> float:
    s = str(val).strip()
    if ":" not in s:
        return float(s)
    parts = [float(x) for x in s.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(f"Invalid timestamp '{val}' (use SS or MM:SS)")


def _fmt_hhmmss(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h:02d}:{m:02d}:{s:05.2f}"


def _http_get_bytes(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.URLError as e:
        raise SystemExit(
            f"Network request failed for {url}: {e}\n"
            "If this environment has no internet access, provide local media via `--from-file <path>`."
        ) from e


def _ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def cmd_search_yt(args) -> int:
    yt_dlp = shutil.which("yt-dlp")
    if not yt_dlp:
        raise SystemExit("yt-dlp not found on PATH (install yt-dlp or inspect metadata manually).")
    q = f"ytsearch{max(1, min(15, args.max))}:{args.query}"
    r = subprocess.run(
        [yt_dlp, "--dump-json", "--skip-download", "--no-warnings", q],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        raise SystemExit(f"yt-dlp search failed (offline or rate-limited?):\n{(r.stderr or r.stdout)[:500]}")
    rows = []
    for line in r.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        vid = d.get("id") or ""
        rows.append({
            "id": vid,
            "title": d.get("title"),
            "channel": d.get("channel") or d.get("uploader"),
            "upload_date": d.get("upload_date"),
            "duration_s": d.get("duration"),
            "view_count": d.get("view_count"),
            "url": d.get("webpage_url") or (f"https://www.youtube.com/watch?v={vid}" if vid else None),
            "thumbnail": d.get("thumbnail") or (f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg" if vid else None),
        })
    print(json.dumps(rows, indent=2))
    return 0


def cmd_search_wiki(args) -> int:
    qs = urllib.parse.urlencode({
        "action": "query",
        "format": "json",
        "list": "search",
        "srsearch": args.query,
        "srlimit": str(max(1, min(8, args.limit))),
    })
    data = json.loads(_http_get_bytes(f"https://en.wikipedia.org/w/api.php?{qs}").decode("utf-8"))
    results = []
    for hit in (data.get("query") or {}).get("search") or []:
        title = hit["title"]
        slug_t = urllib.parse.quote(title.replace(" ", "_"))
        try:
            summ = json.loads(_http_get_bytes(f"https://en.wikipedia.org/api/rest_v1/page/summary/{slug_t}").decode("utf-8"))
        except SystemExit:
            summ = {}
        results.append({
            "title": title,
            "extract": summ.get("extract"),
            "page_url": (summ.get("content_urls") or {}).get("desktop", {}).get("page"),
            "thumbnail": (summ.get("originalimage") or summ.get("thumbnail") or {}).get("source"),
        })
    print(json.dumps(results, indent=2))
    return 0


def cmd_image(args) -> int:
    mdir = _media_dir(args.slug)
    clean_id = os.path.basename(args.id).replace(" ", "_")
    raw_bytes = Path(args.from_file).read_bytes() if args.from_file else _http_get_bytes(args.source)
    with tempfile.NamedTemporaryFile(suffix=".img", delete=False) as tf:
        tf.write(raw_bytes)
        tmp_p = Path(tf.name)
    try:
        try:
            im = Image.open(tmp_p)
            im.load()
        except Exception as e:
            raise SystemExit(f"Downloaded/supplied file is NOT a valid image ({e}). Check URL and avoid HTML pages!") from e
        w, h = im.size
        if min(w, h) < 200:
            raise SystemExit(f"Image too tiny/low-res ({w}x{h} < 200px) for video display — pick a sharper source.")
        if max(w, h) > 1920:
            s = 1920.0 / max(w, h)
            im = im.resize((round(w * s), round(h * s)), Image.Resampling.LANCZOS)
        ext = ".png" if im.mode in ("RGBA", "LA") else ".jpg"
        out_p = mdir / f"{clean_id}{ext}"
        if ext == ".jpg":
            im.convert("RGB").save(out_p, quality=92)
        else:
            im.convert("RGBA").save(out_p)
    finally:
        tmp_p.unlink(missing_ok=True)

    sources = _load_sources(mdir)
    sources["items"][out_p.name] = {
        "id": clean_id,
        "kind": "image",
        "file": out_p.name,
        "label": args.label or "",
        "sourceUrl": args.from_file or args.source,
        "width": im.width,
        "height": im.height,
        "verifiedByVision": False,
    }
    _save_sources(mdir, sources)
    print(f"Saved {out_p} ({im.width}x{im.height}).")
    print(f"NEXT REQUIRED STEP: Inspect {out_p} with read_file to verify facts/visual quality before referencing it in autokey!")
    return 0


def cmd_clip(args) -> int:
    start_s = _parse_time(args.start)
    dur_s = float(args.duration)
    if dur_s <= 0 or dur_s > MAX_CLIP_SEC:
        raise SystemExit(
            f"COPYRIGHT / FAIR-USE BLOCK: clip duration {dur_s}s violates 0 < duration <= {MAX_CLIP_SEC}s. "
            "Never include full videos or long clips (YouTube Content ID strike risk)!"
        )
    mdir = _media_dir(args.slug)
    clean_id = os.path.basename(args.id).replace(" ", "_")
    out_mp4 = mdir / f"{clean_id}.mp4"
    inspect_png = mdir / f"{clean_id}_inspect.png"
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("ffmpeg not found on PATH.")

    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        if args.from_file:
            in_vid = Path(args.from_file)
            if not in_vid.is_file():
                raise SystemExit(f"Missing local clip file: {in_vid}")
        else:
            yt_dlp = shutil.which("yt-dlp")
            if not yt_dlp:
                raise SystemExit("yt-dlp not found on PATH.")
            section = f"*{_fmt_hhmmss(start_s)}-{_fmt_hhmmss(start_s + dur_s + 0.5)}"
            raw_tpl = str(td_p / "raw.%(ext)s")
            r = subprocess.run(
                [
                    yt_dlp,
                    "--download-sections", section,
                    "--force-keyframes-at-cuts",
                    "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080][ext=mp4]/b[height<=1080]",
                    "--merge-output-format", "mp4",
                    "-o", raw_tpl,
                    args.source,
                ],
                capture_output=True, text=True,
            )
            cands = list(td_p.glob("raw.*"))
            if r.returncode != 0 or not cands:
                raise SystemExit(f"yt-dlp clip download failed:\n{(r.stderr or r.stdout)[-800:]}")
            in_vid = cands[0]
            start_s = 0.0  # already cut at section start

        ff_cmd = [
            ffmpeg, "-y", "-ss", f"{start_s:.2f}", "-i", str(in_vid), "-t", f"{dur_s:.2f}",
            "-vf", "scale='min(1920,iw)':-2:force_original_aspect_ratio=decrease",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-r", "30",
        ]
        if not args.keep_audio:
            ff_cmd.append("-an")
        else:
            ff_cmd.extend(["-c:a", "aac", "-b:a", "128k"])
        ff_cmd.append(str(out_mp4))
        subprocess.run(ff_cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        actual_dur = _ffprobe_duration(out_mp4)
        if actual_dur > MAX_CLIP_SEC + 0.5:
            out_mp4.unlink(missing_ok=True)
            raise SystemExit(f"Trimmed clip measured {actual_dur:.2f}s (> {MAX_CLIP_SEC + 0.5}s). Aborted for strike safety.")

        # Extract 3 inspection frames (start, middle, end) into 1 contact strip for vision QA
        strips = []
        for idx_f, frac in enumerate((0.12, 0.50, 0.88)):
            t_pick = min(max(0.05, actual_dur * frac), max(0.05, actual_dur - 0.05))
            fp = td_p / f"f{idx_f}.png"
            subprocess.run(
                [ffmpeg, "-y", "-ss", f"{t_pick:.2f}", "-i", str(out_mp4), "-frames:v", "1", str(fp)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            strips.append(Image.open(fp).convert("RGB"))
        tw, th = strips[0].size
        s_scale = 480.0 / max(1, tw)
        rw, rh = round(tw * s_scale), round(th * s_scale)
        sheet = Image.new("RGB", (rw * 3 + 24, rh + 32), (18, 20, 26))
        draw = ImageDraw.Draw(sheet)
        draw.text((8, 6), f"{out_mp4.name} ({actual_dur:.2f}s) | {args.label or args.source[:56]}", fill=(255, 224, 102))
        for i, im in enumerate(strips):
            sheet.paste(im.resize((rw, rh), Image.Resampling.LANCZOS), (6 + i * (rw + 6), 24))
        sheet.save(inspect_png)

    sources = _load_sources(mdir)
    sources["items"][out_mp4.name] = {
        "id": clean_id,
        "kind": "video",
        "file": out_mp4.name,
        "label": args.label or "",
        "sourceUrl": args.from_file or args.source,
        "start": args.start,
        "durationSec": round(actual_dur, 2),
        "muted": not args.keep_audio,
        "inspectStrip": inspect_png.name,
        "verifiedByVision": False,
    }
    _save_sources(mdir, sources)
    print(f"Saved fair-use trimmed clip {out_mp4} ({actual_dur:.2f}s, muted={not args.keep_audio}).")
    print(f"NEXT REQUIRED STEP: Inspect {inspect_png} with read_file to verify visual factual match!")
    return 0


def cmd_skin(args) -> int:
    skin_name = re.sub(r"[^a-z0-9_]+", "_", args.name.lower()).strip("_")
    out_p = ROOT / "assets" / "skins" / "wide" / f"{skin_name}.png"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    target = args.source
    if re.fullmatch(r"[A-Za-z0-9_]{3,16}", target):
        prof = json.loads(_http_get_bytes(f"https://api.mojang.com/users/profiles/minecraft/{target}").decode("utf-8"))
        uuid = prof["id"]
        sess = json.loads(_http_get_bytes(f"https://sessionserver.mojang.com/session/minecraft/profile/{uuid}").decode("utf-8"))
        val = next((p["value"] for p in sess.get("properties") or [] if p.get("name") == "textures"), None)
        if not val:
            raise SystemExit(f"Mojang profile for '{target}' has no textures property.")
        tex_info = json.loads(base64.b64decode(val).decode("utf-8"))
        target = tex_info["textures"]["SKIN"]["url"]
    raw_bytes = Path(target).read_bytes() if Path(target).is_file() else _http_get_bytes(target)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        tf.write(raw_bytes)
        tp = Path(tf.name)
    try:
        im = Image.open(tp).convert("RGBA")
        if im.size not in ((64, 64), (64, 32)):
            raise SystemExit(f"Skin image must be 64x64 or 64x32 Minecraft skin, got {im.size}")
        if im.size == (64, 32):
            full = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
            full.paste(im, (0, 0))
            im = full
        im.save(out_p)
    finally:
        tp.unlink(missing_ok=True)
    print(f"Saved skin -> {out_p} (64x64). Check with: node skills/minecraft-story/scripts/check_skin.mjs assets/skins/wide")
    return 0


def cmd_audit(args) -> int:
    mdir = _media_dir(args.slug)
    fails = 0
    for p in sorted(mdir.iterdir()):
        if p.name == "sources.json" or p.name.endswith("_inspect.png"):
            continue
        if p.suffix.lower() in (".mp4", ".mov", ".webm"):
            dur = _ffprobe_duration(p)
            if dur > MAX_CLIP_SEC + 0.5:
                print(f"FAIL {p.name}: {dur:.2f}s > {MAX_CLIP_SEC + 0.5}s YouTube fair-use clip ceiling!", file=sys.stderr)
                fails += 1
            else:
                print(f"OK clip {p.name}: {dur:.2f}s")
        elif p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            im = Image.open(p)
            print(f"OK image {p.name}: {im.size[0]}x{im.size[1]}")
    return 1 if fails else 0


import re  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description="StoryTime online research, fair-use clip trimmer, and skin fetcher.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_yt = sub.add_parser("search-yt", help="Search YouTube metadata cleanly")
    p_yt.add_argument("query")
    p_yt.add_argument("--max", type=int, default=5)

    p_wk = sub.add_parser("search-wiki", help="Search Wikipedia summary + images")
    p_wk.add_argument("query")
    p_wk.add_argument("--limit", type=int, default=4)

    p_im = sub.add_parser("image", help="Fetch or import a verified photo into projects/<slug>/media/")
    p_im.add_argument("slug")
    p_im.add_argument("id")
    p_im.add_argument("source", nargs="?", default="")
    p_im.add_argument("--from-file", default=None)
    p_im.add_argument("--label", default="")

    p_cl = sub.add_parser("clip", help="Fetch & trim a <=7.0s fair-use video clip into projects/<slug>/media/")
    p_cl.add_argument("slug")
    p_cl.add_argument("id")
    p_cl.add_argument("source", nargs="?", default="")
    p_cl.add_argument("--from-file", default=None)
    p_cl.add_argument("--start", default="0")
    p_cl.add_argument("--duration", type=float, default=5.0)
    p_cl.add_argument("--label", default="")
    p_cl.add_argument("--keep-audio", action="store_true")

    p_sk = sub.add_parser("skin", help="Fetch a 64x64 Minecraft player skin from username, URL, or PNG file")
    p_sk.add_argument("name")
    p_sk.add_argument("source")

    p_au = sub.add_parser("audit", help="Audit projects/<slug>/media/ files & clip durations")
    p_au.add_argument("slug")

    args = ap.parse_args()
    if args.cmd == "search-yt":
        return cmd_search_yt(args)
    if args.cmd == "search-wiki":
        return cmd_search_wiki(args)
    if args.cmd == "image":
        if not args.source and not args.from_file:
            raise SystemExit("Provide image URL or --from-file <path>.")
        return cmd_image(args)
    if args.cmd == "clip":
        if not args.source and not args.from_file:
            raise SystemExit("Provide clip URL or --from-file <path>.")
        return cmd_clip(args)
    if args.cmd == "skin":
        return cmd_skin(args)
    return cmd_audit(args)


if __name__ == "__main__":
    raise SystemExit(main())
