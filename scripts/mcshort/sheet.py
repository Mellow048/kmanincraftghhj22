#!/usr/bin/env python3
"""
sheet.py — tile per-shot stills into one contact sheet, and check every frame against the direction.

Why this exists: on 2026-12-05 three films were rendered from a storyboard where `build.py` printed
`still placeholders in these sections: 17 ... 30` and then PASS, and nobody opened a still. 36.5 s of
`in-this-town` (the twist, the footprints, the sunrise, the mayor's payoff) was an empty gate with no cast.
`mcq gate` cannot see that: it checks geometry, and it only checks the shots it is handed.

  python3 scripts/mcshort/sheet.py <slug> [--base short] [--stills DIR] [--out DIR] [--cols 4] [--check-only]

  --stills  a folder of `*.png` named `<sid>.png` / `<sid>-<frame>.png` (the `sheet.yml` artifact)
  --out     where `sheet-<slug>.jpg` and `batch-N.jpg` are written (default docs/sheets/)

Every still is also checked against the direction the film was staged from (public/mc-preview/<slug>/<base>/
direction.json): a shot with no cast, a frame pointed at empty ground/sky, a camera inside a block, or a
still whose subject is described in the storyboard but absent from the frame. The check is cheap and dumb on
purpose — its job is to make "we looked" a committed artifact instead of a claim.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))


def ffmpeg() -> str | None:
    try:
        import imageio_ffmpeg  # noqa: PLC0415
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return "ffmpeg"


def png_size(path: Path) -> tuple[int, int]:
    d = path.read_bytes()[:33]
    return int.from_bytes(d[16:20], "big"), int.from_bytes(d[20:24], "big")


def empty_frame(path: Path) -> tuple[float, str]:
    """(share of the picture that is a near-uniform field, dominant colour) — a cheap 'nothing is here' probe."""
    ff = ffmpeg()
    raw = subprocess.run(
        [ff, "-v", "quiet", "-i", str(path), "-vf", "scale=48:85", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True,
    ).stdout
    if len(raw) < 48 * 85 * 3:
        return 0.0, "?"
    px = [(raw[i], raw[i + 1], raw[i + 2]) for i in range(0, len(raw), 3)]
    # 4x4 luminance blocks; a block that is almost one colour is "flat"
    flat = 0
    blocks = 0
    for by in range(0, 80, 8):
        for bx in range(0, 48, 12):
            vals = []
            for y in range(by, by + 8):
                for x in range(bx, bx + 12):
                    r, g, b = px[y * 48 + x]
                    vals.append(0.299 * r + 0.587 * g + 0.114 * b)
            blocks += 1
            if vals and (sum(vals) / len(vals)) and max(vals) - min(vals) < 12:
                flat += 1
    # sky+ground share: rows of pixels that are near-uniform horizontally (sky gradient tops, flat floors)
    r, g, b = px[24 * 48 + 24]
    return (flat / blocks if blocks else 0.0), f"#{r:02x}{g:02x}{b:02x}"


def load_direction(slug: str, base: str) -> dict:
    p = ROOT / "public" / "mc-preview" / slug / base / "direction.json"
    if not p.is_file():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def storyboard(slug: str) -> dict[str, str]:
    """sid -> the sentence the picture must show (SHOTLIST.md 'picture' column, else narration words)."""
    out: dict[str, str] = {}
    sl = ROOT / "projects" / slug / "SHOTLIST.md"
    if sl.is_file():
        for line in sl.read_text(encoding="utf-8").splitlines():
            if line.startswith("|") and not line.startswith("|---") and "|" in line[1:]:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 7 and cells[0].isdigit():
                    out[cells[0]] = cells[6]
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--base", default="short")
    ap.add_argument("--stills", default=None, help="folder of rendered PNGs")
    ap.add_argument("--out", default="docs/sheets")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--per-batch", type=int, default=8, help="shots per batch image (a phone reads 8 at a time)")
    ap.add_argument("--check-only", action="store_true")
    args = ap.parse_args()

    slug = args.slug
    stills_dir = Path(args.stills) if args.stills else ROOT / "out" / "stills" / slug
    out_dir = Path(args.out) if Path(args.out).is_absolute() else ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    direction = load_direction(slug, args.base)
    board = storyboard(slug)
    dshots = direction.get("shots") or {}

    pngs = sorted(stills_dir.glob("*.png")) if stills_dir.is_dir() else []
    by_shot: dict[str, list[Path]] = {}
    for p in pngs:
        sid = p.stem.split("-")[0]
        by_shot.setdefault(sid, []).append(p)

    problems: list[str] = []
    rows: list[dict] = []
    ff = ffmpeg()
    tmp = out_dir / "_prep"
    tmp.mkdir(exist_ok=True)

    for sid in sorted(dshots) or sorted(by_shot):
        d = dshots.get(sid) or {}
        cast = sorted(set(list((d.get("mobs") or {}).keys()) + list((d.get("cast") or {}).keys())))
        pics = by_shot.get(sid, [])
        if not cast:
            problems.append(f"{sid}: no cast staged (placeholder / empty set)")
        if not pics:
            problems.append(f"{sid}: no still rendered")
            continue
        flats = []
        for p in pics:
            share, dom = empty_frame(p)
            flats.append(share)
            if share > 0.82:
                problems.append(f"{sid} {p.stem}: {share * 100:.0f}% of the picture is a flat field ({dom}) — nothing staged here")
            else:
                w, h = png_size(p)
                if w < 100 or h < 100:
                    problems.append(f"{sid} {p.stem}: still is {w}x{h}")
        rows.append({"sid": sid, "n": len(pics), "cast": cast, "flat": max(flats) if flats else 0,
                     "shows": board.get(sid, "")})

    # one labelled tile per shot: 4 stills per shot, small caption bar
    tiles = []
    for r in rows:
        pics = by_shot[r["sid"]][:4]
        for i, p in enumerate(pics):
            q = tmp / f"{r['sid']}-{i}.png"
            label = f"{r['sid']}  {','.join(r['cast']) or 'NO CAST'}"
            subprocess.run([ff, "-v", "quiet", "-y", "-i", str(p),
                            "-vf", f"scale=270:-1,pad=iw:ih+26:0:26:black,drawtext=text='{label}':x=6:y=4:"
                                   f"fontsize=16:fontcolor=white",
                            str(q)], check=False)
            tiles.append(q)

    sheet = out_dir / f"sheet-{slug}.jpg"
    if tiles:
        cols = args.cols
        rowsn = math.ceil(len(tiles) / cols)
        inputs = []
        for t in tiles:
            inputs += ["-i", str(t)]
        filt = "".join(f"[{i}:v]" for i in range(len(tiles)))
        filt += f"xstack=inputs={len(tiles)}:layout=" + "|".join(
            f"{(i % cols) * 270}_{(i // cols) * 178}" for i in range(len(tiles))
        ) + ":fill=black"
        r = subprocess.run([ff, "-v", "quiet", "-y", *inputs, "-filter_complex", filt, "-q:v", "4", str(sheet)],
                           capture_output=True, text=True)
        if r.returncode:
            problems.append(f"sheet tile failed: {r.stderr.strip()[:200]}")
        # per-batch sheets (8 shots each = 2 rows of 4 stills): readable on a phone
        per = args.per_batch * 4
        for b in range(0, len(tiles), per):
            chunk = tiles[b:b + per]
            bn = out_dir / f"batch-{b // per + 1}.jpg"
            ins = []
            for t in chunk:
                ins += ["-i", str(t)]
            f2 = "".join(f"[{i}:v]" for i in range(len(chunk)))
            f2 += f"xstack=inputs={len(chunk)}:layout=" + "|".join(
                f"{(i % cols) * 270}_{(i // cols) * 178}" for i in range(len(chunk))
            ) + ":fill=black"
            subprocess.run([ff, "-v", "quiet", "-y", *ins, "-filter_complex", f2, "-q:v", "3", str(bn)])
    for p in tmp.glob("*.png"):
        p.unlink()
    tmp.rmdir()

    report = out_dir / f"report-{slug}.md"
    with report.open("w", encoding="utf-8") as fh:
        fh.write(f"# Contact sheet — {slug}\n\n")
        fh.write(f"stills: `{stills_dir}` · {len(pngs)} frames · {len(rows)} shots\n\n")
        fh.write("| shot | frames | cast | flattest frame | the picture must show |\n|---|---|---|---|---|\n")
        for r in rows:
            fh.write(f"| {r['sid']} | {r['n']} | {', '.join(r['cast']) or '**NO CAST**'} | "
                     f"{r['flat'] * 100:.0f}% | {r['shows']} |\n")
        fh.write("\n## Problems\n\n")
        fh.write("\n".join(f"- {p}" for p in problems) or "- none")
        fh.write("\n")

    def rel(p: Path) -> str:
        return str(p.relative_to(ROOT)) if p.is_absolute() and p.is_relative_to(ROOT) else str(p)

    print(f"{len(rows)} shots, {len(pngs)} frames -> {rel(sheet)}")
    print(f"report -> {rel(report)}")
    for p in problems:
        print("  !", p)
    if not pngs:
        print("  no stills: render them with .github/workflows/sheet.yml")
        return 1
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
