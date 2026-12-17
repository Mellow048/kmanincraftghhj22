#!/usr/bin/env python3
"""Zero-shot voice clone sample using Chatterbox TTS (CPU).

Usage:
  python3 scripts/clone_voice_sample.py \
    --ref assets/voice/clone-this-ref.mp3 \
    --text "In this town, nobody opens the red door after sunset." \
    --out out/cloned_voice_sample.mp3
"""
from __future__ import annotations
import argparse, os, subprocess, sys, tempfile
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True, help="Reference voice clip (mp3/wav)")
    ap.add_argument("--text", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--exaggeration", type=float, default=0.35)
    args = ap.parse_args()

    ref = Path(args.ref)
    out = Path(args.out)
    if not ref.is_file():
        sys.exit(f"Reference audio missing: {ref}")
    out.parent.mkdir(parents=True, exist_ok=True)

    import torch
    import torchaudio
    from chatterbox.tts import ChatterboxTTS

    threads = max(1, min(8, os.cpu_count() or 4))
    torch.set_num_threads(threads)
    print(f"Chatterbox on cpu, threads={threads}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        ref_wav = Path(td) / "ref.wav"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(ref), "-ac", "1", "-ar", "24000", str(ref_wav)],
            check=True,
        )
        model = ChatterboxTTS.from_pretrained(device="cpu")
        print("model loaded; generating...", flush=True)
        wav = model.generate(args.text, audio_prompt_path=str(ref_wav), exaggeration=args.exaggeration, temperature=0.8)
        raw_wav = Path(td) / "clone.wav"
        torchaudio.save(str(raw_wav), wav, model.sr)
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(raw_wav), "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "24000", "-b:a", "160k", str(out)],
            check=True,
        )
    print(f"wrote {out} ({out.stat().st_size} bytes)", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
