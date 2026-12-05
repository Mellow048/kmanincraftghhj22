#!/usr/bin/env python3
"""
patch_glue.py — Fast patch-and-glue video assembly without re-rendering untouched scenes.

When a short only needs fixes in specific frame ranges (e.g., 0..1694 and 2102..2317),
slice untouched ranges out of your existing rendered MP4 (`--base`), splice in the
newly rendered patch clip(s) (`--patch FROM-TO=path.mp4`), and mux the clean audio
track (`--audio projects/<slug>/audio/mix.mp3`) in seconds via ffmpeg.

Usage:
  python3 scripts/patch_glue.py \
    --base ~/Downloads/ThePlayerWhoBoxedEveryoneIn.mp4 \
    --patch 0-1694=patch_0_1694.mp4 \
    --patch 2102-2317=patch_2102_2317.mp4 \
    --audio projects/the-player-who-boxed-everyone-in/audio/mix.mp3 \
    --out ~/Downloads/ThePlayerWhoBoxedEveryoneIn_fixed.mp4
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def probe_video(path: Path) -> tuple[int, float]:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-count_packets", "-show_entries", "stream=nb_read_packets,r_frame_rate",
            "-of", "json", str(path),
        ],
        text=True,
    )
    st = json.loads(out)["streams"][0]
    n = int(st["nb_read_packets"])
    num, den = st["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    return n, fps


def main() -> int:
    ap = argparse.ArgumentParser(description="Splice newly rendered patch clips into an existing MP4.")
    ap.add_argument("--base", type=Path, required=True, help="Existing full rendered MP4 with untouched segments")
    ap.add_argument("--patch", action="append", required=True, help="Replacement clip as FROM-TO=path/to/clip.mp4 (0-indexed inclusive frames)")
    ap.add_argument("--audio", type=Path, default=None, help="Optional clean mix.mp3/wav to mux across the full patched video (default: keep base MP4 audio)")
    ap.add_argument("--out", type=Path, required=True, help="Final glued MP4 output path")
    args = ap.parse_args()

    total, fps = probe_video(args.base)
    patches: list[tuple[int, int, Path]] = []
    for spec in args.patch:
        rng, clip = spec.split("=", 1)
        a_s, b_s = rng.split("-", 1)
        patches.append((int(a_s), int(b_s), Path(clip).expanduser().resolve()))
    patches.sort()

    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        seg_files: list[Path] = []
        cursor = 0
        idx = 0

        def add_seg(src: Path, trim_frames: tuple[int, int] | None = None) -> None:
            nonlocal idx
            out_seg = td / f"seg_{idx:03d}.mp4"
            idx += 1
            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src)]
            if trim_frames is not None:
                f0, f1 = trim_frames
                cmd += ["-vf", f"trim=start_frame={f0}:end_frame={f1 + 1},setpts=PTS-STARTPTS"]
            cmd += ["-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(round(fps)), str(out_seg)]
            subprocess.run(cmd, check=True)
            seg_files.append(out_seg)

        for fa, fb, ppath in patches:
            if fa > cursor:
                add_seg(args.base, (cursor, fa - 1))
            add_seg(ppath, None)
            cursor = fb + 1
        if cursor < total:
            add_seg(args.base, (cursor, total - 1))

        lst = td / "concat.txt"
        lst.write_text("\n".join(f"file '{p}'" for p in seg_files) + "\n", encoding="utf-8")
        vid_only = td / "glued_video.mp4"
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid_only)],
            check=True,
        )

        audio_src = args.audio or args.base
        args.out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-i", str(vid_only), "-i", str(audio_src),
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                str(args.out),
            ],
            check=True,
        )
        out_n, _ = probe_video(args.out)
        print(f"Glued {len(seg_files)} segment(s) -> {args.out} ({out_n} frames, base had {total})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
