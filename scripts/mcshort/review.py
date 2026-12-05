#!/usr/bin/env python3
"""
review.py — turn a rendered film into the review artifact: one frame per shot, tiled and labelled.

  python3 scripts/mcshort/review.py <slug> --film out/InThisTownNobodyEverSeesMeLeave.mp4 [--out docs/sheets]
        [--per-shot 1] [--stills DIR]

`stills.yml` renders single frames, which is the expensive way to see a film (each still pays the full browser
boot and the 3D scene build). Rendering the film once at 0.25 scale on the normal render path and cutting frames
out of it costs the same wall clock and leaves a watchable proof as well.

This script does the cutting: it reads the staged plan.json for each shot's frame range, pulls the first frame of
every shot (plus the middle when `--per-shot 2`), labels each with its shot id and cast, tiles them into
`docs/sheets/<slug>/`, and writes `report-<slug>.md` against the storyboard line. Every frame is also probed for
"nothing is here" (a near-uniform field), which is what the 2026-12-05 audit needed and did not have: 14 of 30
shots in `in-this-town` rendered as an empty gate with no cast.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def ffmpeg() -> str:
    try:
        import imageio_ffmpeg  # noqa: PLC0415
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return "ffmpeg"


def flatness(png: Path) -> float:
    """share of the picture that is a near-uniform 12x8 block, 0..1 (1.0 = a single flat colour)"""
    raw = subprocess.run(
        [ffmpeg(), "-v", "quiet", "-i", str(png), "-vf", "scale=48:85", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True,
    ).stdout
    if len(raw) < 48 * 85 * 3:
        return 0.0
    lum = [0.299 * raw[i] + 0.587 * raw[i + 1] + 0.114 * raw[i + 2] for i in range(0, len(raw), 3)]
    flat = blocks = 0
    for by in range(0, 80, 8):
        for bx in range(0, 48, 12):
            vals = [lum[y * 48 + x] for y in range(by, by + 8) for x in range(bx, bx + 12)]
            blocks += 1
            if max(vals) - min(vals) < 12:
                flat += 1
    return flat / blocks if blocks else 0.0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--film", required=True, help="the rendered mp4")
    ap.add_argument("--out", default="docs/sheets")
    ap.add_argument("--per-shot", type=int, default=1)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--base", default="short")
    args = ap.parse_args()

    slug = args.slug
    film = Path(args.film)
    if not film.is_file():
        sys.exit(f"no film at {film}")
    plan_path = ROOT / "public" / "mc-preview" / slug / args.base / "plan.json"
    if not plan_path.is_file():
        sys.exit(f"no staged plan for {slug} — stage it first")
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    direction = {}
    dpath = plan_path.parent / "direction.json"
    if dpath.is_file():
        direction = json.loads(dpath.read_text(encoding="utf-8")).get("shots") or {}

    out = Path(args.out) if Path(args.out).is_absolute() else ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)
    stills = out / f"stills-{slug}"
    stills.mkdir(exist_ok=True)

    ff = ffmpeg()
    tiles: list[Path] = []
    rows = []
    problems = []
    for s in plan["shots"]:
        sid = s["shotId"]
        a, b = int(s["startFrame"]), int(s["endFrame"])
        pick = [a] if args.per_shot < 2 else [a, a + (b - a) // 2]
        d = direction.get(sid) or {}
        cast = sorted(set(list((d.get("mobs") or {}).keys()) + list((d.get("cast") or {}).keys())))
        if not cast:
            problems.append(f"{sid}: no cast staged")
        if d.get("placeholder"):
            problems.append(f"{sid}: placeholder shot (empty set, no cast)")
        worst = 0.0
        for f in pick:
            p = stills / f"{sid}-{f}.png"
            subprocess.run([ff, "-v", "quiet", "-y", "-ss", f"{f / 30:.3f}", "-i", str(film),
                            "-frames:v", "1", str(p)], check=False)
            if not p.is_file():
                problems.append(f"{sid}: frame {f} did not extract")
                continue
            worst = max(worst, flatness(p))
            label = f"{sid}  {','.join(cast)[:34] or 'NO CAST'}"
            t = stills / f"tile-{sid}-{f}.png"
            subprocess.run([ff, "-v", "quiet", "-y", "-i", str(p),
                            "-vf", f"scale=270:-1,pad=iw:ih+26:0:26:black,"
                                   f"drawtext=text='{label}':x=6:y=4:fontsize=16:fontcolor=white",
                            str(t)], check=False)
            if t.is_file():
                tiles.append(t)
        if worst > 0.82:
            problems.append(f"{sid}: {worst * 100:.0f}% of the frame is a flat field (nothing staged)")
        rows.append((sid, f"{a / 30:.1f}-{b / 30:.1f}", cast, worst))

    sheet = out / f"sheet-{slug}.jpg"
    if tiles:
        cols = args.cols
        per_batch = 8 * cols
        for chunk_i in range(0, len(tiles), per_batch):
            chunk = tiles[chunk_i:chunk_i + per_batch]
            ins = []
            for t in chunk:
                ins += ["-i", str(t)]
            filt = "".join(f"[{i}:v]" for i in range(len(chunk)))
            filt += f"xstack=inputs={len(chunk)}:layout=" + "|".join(
                f"{(i % cols) * 270}_{(i // cols) * 178}" for i in range(len(chunk))
            ) + ":fill=black"
            name = sheet if chunk_i == 0 else out / f"sheet-{slug}-{chunk_i // per_batch + 1}.jpg"
            subprocess.run([ff, "-v", "quiet", "-y", *ins, "-filter_complex", filt,
                            "-q:v", "3", str(name)], check=False)

    report = out / f"report-{slug}.md"
    with report.open("w", encoding="utf-8") as fh:
        fh.write(f"# Storyboard sheet — {slug}\n\n")
        fh.write(f"film: `{film.name}` · {len(rows)} shots · {len(tiles)} frames\n\n")
        fh.write("| shot | seconds | cast | flattest frame |\n|---|---|---|---|\n")
        for sid, secs, cast, worst in rows:
            fh.write(f"| {sid} | {secs} | {', '.join(cast) or '**NO CAST**'} | {worst * 100:.0f}% |\n")
        fh.write("\n## Problems\n\n")
        fh.write("\n".join(f"- {p}" for p in problems) or "- none")
        fh.write("\n")
    print(f"{len(rows)} shots -> {sheet.name}, report-{slug}.md")
    for p in problems:
        print("  !", p)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
