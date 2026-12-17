#!/usr/bin/env python3
"""Cloned narration TTS using Chatterbox on CPU (the framework default voice).

The owner-approved pacing is baked in:
  * clone reference `assets/voice/clone-this-ref.mp3`
  * pitch-preserving 1.15x speed (`atempo`)
  * internal pauses shortened to ~0.04s
  * 0.2s pause after every sentence (including the trailing sentence)
  * final loudness normalised to -15 LUFS, 24 kHz mono 160k MP3

Usage:
  python3 scripts/clone_voice_sample.py \
    --ref assets/voice/clone-this-ref.mp3 \
    --text "In this town, nobody opens the red door after sunset." \
    --out out/cloned_voice_sample.mp3

Import `synth_clone(...)` from `scripts/tts.py` to synthesize whole narration clips.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REF = ROOT / "assets" / "voice" / "clone-this-ref.mp3"

SAMPLE_RATE = 24000
DEFAULT_EXAGGERATION = 0.35
DEFAULT_SPEED = 1.15
DEFAULT_SENTENCE_PAUSE = 0.2
DEFAULT_TEMPERATURE = 0.8
PAUSE_CAP_S = 0.04

_MODEL = None


def _model():
    """Load Chatterbox once per process so multi-clip narration does not reload weights."""
    global _MODEL
    if _MODEL is None:
        import torch
        from chatterbox.tts import ChatterboxTTS

        threads = max(1, min(8, os.cpu_count() or 4))
        torch.set_num_threads(threads)
        print(f"Chatterbox on cpu, threads={threads}", flush=True)
        _MODEL = ChatterboxTTS.from_pretrained(device="cpu")
        print("model loaded", flush=True)
    return _MODEL


def split_sentences(text: str) -> list[str]:
    """Split narration into speakable sentences while keeping `.`/`!`/`?` punctuation."""
    text = re.sub(r"\s+", " ", str(text or "").strip())
    if not text:
        return []
    # Split after terminal punctuation (optionally followed by a closing quote) + whitespace.
    parts = re.split(r'(?<=[.!?])(?=["”’\']?\s)', text)
    out: list[str] = []
    for p in parts:
        p = p.strip()
        if p and re.search(r"[A-Za-z0-9]", p):
            out.append(p)
    return out or [text]


def _sentence_filter(speed: float) -> str:
    """Trim edge silence, cap internal pauses at ~0.04s, then apply pitch-preserving tempo."""
    filters = [
        "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB",
        "areverse",
        "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB",
        "areverse",
        f"silenceremove=stop_periods=-1:stop_duration={PAUSE_CAP_S}:stop_threshold=-38dB",
    ]
    if abs(float(speed) - 1.0) > 1e-3:
        filters.append(f"atempo={float(speed):.4f}")
    return ",".join(filters)


def _ffmpeg_sentence(sentence: str, model, ref_wav: Path, tmpdir: Path, idx: int,
                     exaggeration: float, speed: float, temperature: float) -> bytes:
    """Generate one sentence and return paced 24k mono signed-16-bit PCM bytes."""
    import torchaudio

    raw = tmpdir / f"sentence_{idx:03d}.wav"
    wav = model.generate(
        sentence,
        audio_prompt_path=str(ref_wav),
        exaggeration=float(exaggeration),
        temperature=float(temperature),
    )
    torchaudio.save(str(raw), wav, model.sr)
    proc = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y", "-i", str(raw),
            "-af", _sentence_filter(speed),
            "-ac", "1", "-ar", str(SAMPLE_RATE), "-f", "s16le", "-",
        ],
        check=True,
        capture_output=True,
    )
    pcm = proc.stdout
    # Do not let a degenerate/empty sentence kill the whole clip.
    if len(pcm) < 2:
        raise RuntimeError(f"Chatterbox produced empty audio for sentence: {sentence!r}")
    return pcm


def synth_clone(
    text: str,
    out_path: str | Path,
    ref: str | Path = DEFAULT_REF,
    *,
    exaggeration: float = DEFAULT_EXAGGERATION,
    speed: float = DEFAULT_SPEED,
    sentence_pause: float = DEFAULT_SENTENCE_PAUSE,
    temperature: float = DEFAULT_TEMPERATURE,
) -> Path:
    """Synthesize `text` with the cloned reference voice and write an MP3 to `out_path`."""
    ref_p = Path(ref)
    out = Path(out_path)
    if not ref_p.is_file():
        raise FileNotFoundError(f"Reference audio missing: {ref_p}")
    sentences = split_sentences(text)
    if not sentences:
        raise ValueError("No speakable text supplied")
    out.parent.mkdir(parents=True, exist_ok=True)

    model = _model()
    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        ref_wav = tmpdir / "ref.wav"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(ref_p), "-ac", "1", "-ar", str(SAMPLE_RATE), str(ref_wav)],
            check=True,
        )
        parts: list[bytes] = []
        silence = b"\x00\x00" * max(0, int(round(float(sentence_pause) * SAMPLE_RATE)))
        print(f"clone synth: {len(sentences)} sentence(s), speed={speed}x, pause={sentence_pause}s", flush=True)
        for i, sentence in enumerate(sentences, 1):
            print(f"  [{i}/{len(sentences)}] {sentence}", flush=True)
            parts.append(_ffmpeg_sentence(
                sentence, model, ref_wav, tmpdir, i,
                exaggeration=exaggeration, speed=speed, temperature=temperature,
            ))
            # Trailing pause after every sentence, including the last one (matches approved sample).
            if silence:
                parts.append(silence)

        joined = tmpdir / "joined.wav"
        with wave.open(str(joined), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(SAMPLE_RATE)
            for p in parts:
                wf.writeframes(p)

        subprocess.run(
            [
                "ffmpeg", "-v", "error", "-y", "-i", str(joined),
                "-af", "loudnorm=I=-15:TP=-1.5:LRA=9",
                "-ac", "1", "-ar", str(SAMPLE_RATE), "-b:a", "160k", str(out),
            ],
            check=True,
        )
    print(f"wrote {out} ({out.stat().st_size} bytes)", flush=True)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Cloned voice sample/clip synthesis (Chatterbox CPU).")
    ap.add_argument("--ref", default=str(DEFAULT_REF), help=f"Reference voice clip (default: {DEFAULT_REF})")
    ap.add_argument("--text", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--exaggeration", type=float, default=DEFAULT_EXAGGERATION)
    ap.add_argument("--speed", type=float, default=DEFAULT_SPEED, help="Pitch-preserving speed multiplier (default: 1.15)")
    ap.add_argument("--sentence-pause", type=float, default=DEFAULT_SENTENCE_PAUSE, help="Pause after each sentence in seconds (default: 0.2)")
    ap.add_argument("--temperature", type=float, default=DEFAULT_TEMPERATURE)
    args = ap.parse_args()

    try:
        synth_clone(
            args.text,
            args.out,
            ref=args.ref,
            exaggeration=args.exaggeration,
            speed=args.speed,
            sentence_pause=args.sentence_pause,
            temperature=args.temperature,
        )
    except Exception as exc:
        sys.exit(f"clone-voice failed: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
