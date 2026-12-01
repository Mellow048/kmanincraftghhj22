#!/usr/bin/env python3
"""Emit a small exact-frame review sheet through the GitHub checks API."""
import base64
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ffmpeg, video, offsets, half = sys.argv[1:]
if not re.fullmatch(r"[0-9]{1,5}(,[0-9]{1,5}){0,11}", offsets):
    raise SystemExit("Expected up to 12 comma-separated frame offsets")
frames = [int(s) for s in offsets.split(",")]
if frames != sorted(set(frames)):
    raise SystemExit("Offsets must be unique and increasing")
frames = frames[int(half) * 6 : int(half) * 6 + 6]
if not frames:
    raise SystemExit(0)
selection = "+".join(f"eq(n,{frame})" for frame in frames)
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "review.jpg"
    for width, height, quality in [(144, 256, 10), (144, 256, 17), (108, 192, 19)]:
        subprocess.run([ffmpeg, "-v", "error", "-y", "-i", video, "-vf",
                        f"select='{selection}',scale={width}:{height},tile=3x2:padding=3",
                        "-frames:v", "1", "-q:v", str(quality), str(path)], check=True)
        data = base64.b64encode(path.read_bytes()).decode()
        if len(data) <= 35_000:
            break
    else:
        raise SystemExit("Review sheet exceeds the Checks annotation budget")
    for index in range(0, len(data), 3500):
        print(f"::notice title=preview-review-{half}-{index//3500:03d}::{data[index:index+3500]}")
