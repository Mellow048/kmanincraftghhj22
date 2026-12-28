#!/usr/bin/env python3
"""
tts.py — synthesize raw narration clips for a story film from narration.md.

Default engine (`edge`, Microsoft Edge-TTS — fast & crisp for CI/drafts):
  python3 scripts/tts.py <slug>
  -> writes projects/<slug>/audio/raw/<clip>.mp3 (voice: en-US-GuyNeural, rate=+10%)

Optional alternative engines (explicit --engine only):
  python3 scripts/tts.py <slug> --engine clone   # Chatterbox cloned voice (assets/voice/clone-this-ref.mp3, 1.15x)
  python3 scripts/tts.py <slug> --engine kokoro --voice am_puck

Heavy synthesis belongs on GitHub Actions (`.github/workflows/render-chunked-tts.yml`);
never render or synthesize on the owner's laptop.

Follow with forced alignment & audio mix:
  uv run --offline --with numpy --with pocketsphinx python scripts/narration.py build <slug> --require-alignment
  python3 scripts/sound.py build <slug>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import narration  # noqa: E402

DEFAULT_CLONE_REF = os.path.join(ROOT, "assets", "voice", "clone-this-ref.mp3")
DEFAULT_CLONE_SPEED = 1.15
DEFAULT_SENTENCE_PAUSE = 0.2
DEFAULT_EXAGGERATION = 0.35
DEFAULT_TEMPERATURE = 0.8

DEFAULT_EDGE_VOICE = "en-US-GuyNeural"
DEFAULT_EDGE_RATE = "+10%"
DEFAULT_KOKORO_VOICE = "am_puck"
DEFAULT_KOKORO_MODEL = os.path.expanduser("~/.cache/hyperframes/tts/models/kokoro-v1.0.onnx")
DEFAULT_KOKORO_VOICES = os.path.expanduser("~/.cache/hyperframes/tts/voices/voices-v1.0.bin")


def file_sha256(path: str) -> str:
    """Content hash for cache/skip guards (never raises for missing paths)."""
    try:
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return ""


def clip_digest(text: str, *, engine: str, speed=None, sentence_pause=None,
                exaggeration=None, temperature=None, ref_sha256: str = "",
                voice: str = "", rate: str = "", model: str = "",
                voices: str = "", code_sha256: str = "") -> str:
    """Deterministic hash of everything that changes a synthesized clip.

    `--skip-existing` only skips when this digest matches the prior manifest entry, so
    editing a narration line or a TTS setting re-synthesizes the affected clip instead
    of silently reusing stale audio. No timestamps are included.
    """
    payload = {
        "v": 1,
        "engine": engine,
        "text": text,
        "speed": speed,
        "sentence_pause": sentence_pause,
        "exaggeration": exaggeration,
        "temperature": temperature,
        "ref_sha256": ref_sha256,
        "voice": voice,
        "rate": rate,
        "model": model,
        "voices": voices,
        "code_sha256": code_sha256,
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _load_tts_manifest(raw_dir: str) -> dict:
    path = os.path.join(raw_dir, ".tts-manifest.json")
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict) and isinstance(data.get("clips"), dict):
            return data
    except Exception:
        pass
    return {"version": 1, "clips": {}}


def _save_tts_manifest(raw_dir: str, manifest: dict) -> None:
    path = os.path.join(raw_dir, ".tts-manifest.json")
    tmp = path + f".{os.getpid()}.tmp"
    cleaned = {
        "version": 1,
        "clips": {str(k): str(v) for k, v in sorted((manifest.get("clips") or {}).items())},
    }
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(cleaned, fh, indent=2, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, path)


def resolve_edge_tts() -> list[str]:
    exe = shutil.which("edge-tts") or os.path.expanduser("~/.local/bin/edge-tts")
    if exe and os.path.exists(exe):
        return [exe]
    return [sys.executable, "-m", "edge_tts"]


def synth_edge(text: str, out_path: str, voice: str, rate: str) -> None:
    cmd = [
        *resolve_edge_tts(),
        "--voice",
        voice,
        f"--rate={rate}",
        "--text",
        text,
        "--write-media",
        out_path,
    ]
    subprocess.run(cmd, check=True)


def synth_kokoro(text: str, out_path: str, voice: str, speed: float, model_path: str, voices_path: str) -> None:
    try:
        import soundfile as sf
        from kokoro_onnx import Kokoro
    except ImportError as exc:
        sys.exit(f"Kokoro offline fallback requires kokoro-onnx and soundfile: {exc}")
    if not os.path.exists(model_path) or not os.path.exists(voices_path):
        sys.exit(f"Missing Kokoro model/voices at {model_path} / {voices_path}")
    kokoro = synth_kokoro._cache.get((model_path, voices_path))
    if kokoro is None:
        kokoro = Kokoro(model_path, voices_path)
        synth_kokoro._cache[(model_path, voices_path)] = kokoro
    samples, sr = kokoro.create(text, voice=voice, speed=speed, lang="en-us")
    sf.write(out_path, samples, sr)


synth_kokoro._cache = {}


def synth_clone(text: str, out_path: str, *, ref: str, speed: float, sentence_pause: float,
                exaggeration: float, temperature: float) -> None:
    try:
        from clone_voice_sample import synth_clone as _synth_clone
    except ImportError as exc:
        sys.exit(f"Cloned TTS requires chatterbox-tts + torch/torchaudio + ffmpeg (see clone-voice.yml): {exc}")
    _synth_clone(
        text,
        out_path,
        ref=ref,
        speed=speed,
        sentence_pause=sentence_pause,
        exaggeration=exaggeration,
        temperature=temperature,
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Synthesize raw narration clips from narration.md.")
    ap.add_argument("film", help="Film slug under projects/<slug>")
    ap.add_argument("--engine", choices=["edge", "clone", "kokoro"], default="edge",
                    help="TTS backend (default: edge = crisp Microsoft Edge-TTS; clone/kokoro optional)")
    ap.add_argument("--voice", default=None, help=f"Voice name for edge/kokoro (default edge: {DEFAULT_EDGE_VOICE})")
    ap.add_argument("--rate", default=DEFAULT_EDGE_RATE, help=f"Edge-TTS rate adjustment (default: {DEFAULT_EDGE_RATE})")
    # Optional alternative backends (--engine clone / kokoro)
    ap.add_argument("--ref", default=DEFAULT_CLONE_REF, help=f"Clone reference clip (default: {DEFAULT_CLONE_REF})")
    ap.add_argument("--speed", type=float, default=DEFAULT_CLONE_SPEED,
                    help=f"Pitch-preserving speaking speed for clone/kokoro (default: {DEFAULT_CLONE_SPEED})")
    ap.add_argument("--sentence-pause", type=float, default=DEFAULT_SENTENCE_PAUSE,
                    help=f"Pause after each sentence for cloned TTS in seconds (default: {DEFAULT_SENTENCE_PAUSE})")
    ap.add_argument("--exaggeration", type=float, default=DEFAULT_EXAGGERATION,
                    help=f"Chatterbox emotion exaggeration (default: {DEFAULT_EXAGGERATION})")
    ap.add_argument("--temperature", type=float, default=DEFAULT_TEMPERATURE,
                    help=f"Chatterbox sampling temperature (default: {DEFAULT_TEMPERATURE})")
    ap.add_argument("--model", default=DEFAULT_KOKORO_MODEL, help="Path to kokoro-v1.0.onnx")
    ap.add_argument("--voices", default=DEFAULT_KOKORO_VOICES, help="Path to voices-v1.0.bin")
    ap.add_argument("--only", default="", help="Comma-separated clip name filter (e.g. 01-hook,02-crisis)")
    ap.add_argument("--skip-existing", action="store_true", help="Skip clips whose output file already exists")
    args = ap.parse_args()

    clips = narration.read_script(args.film, allow_silent=True)
    only = {s.strip() for s in args.only.split(",") if s.strip()}
    if only:
        clips = [c for c in clips if c["name"] in only]
        if not clips:
            sys.exit(f"No clips matched --only={args.only}")

    if not clips:
        print(f"{args.film}: silent film (no narration cues) — skipping TTS synthesis")
        return

    proj_dir = os.path.join(ROOT, "projects", args.film)
    if os.path.isdir(proj_dir):
        raw_dir = os.path.join(proj_dir, "audio", "raw")
    else:
        raw_dir = os.path.join(ROOT, "public", "audio", args.film, "raw")
    os.makedirs(raw_dir, exist_ok=True)
    ext = ".wav" if args.engine == "kokoro" else ".mp3"

    if args.engine == "clone":
        ref = os.path.abspath(args.ref) if not os.path.isabs(args.ref) else args.ref
        if not os.path.isfile(ref):
            sys.exit(f"Clone reference audio missing: {ref}")
    elif args.engine == "edge":
        voice = args.voice or DEFAULT_EDGE_VOICE
    else:
        voice = args.voice or DEFAULT_KOKORO_VOICE

    manifest = _load_tts_manifest(raw_dir)
    code_sha256 = hashlib.sha256()
    for code_name in ("tts.py", "clone_voice_sample.py"):
        code_sha256.update((file_sha256(os.path.join(SCRIPT_DIR, code_name)) or "").encode("ascii"))
    code_digest = code_sha256.hexdigest()
    ref_sha = file_sha256(ref) if args.engine == "clone" else ""
    manifest_changed = False
    full_run = not only

    for clip in clips:
        text = " ".join(c["text"] for c in clip["cues"])
        out_path = os.path.join(raw_dir, clip["name"] + ext)
        digest = clip_digest(
            text, engine=args.engine,
            speed=args.speed if args.engine in ("clone", "kokoro") else None,
            sentence_pause=args.sentence_pause if args.engine == "clone" else None,
            exaggeration=args.exaggeration if args.engine == "clone" else None,
            temperature=args.temperature if args.engine == "clone" else None,
            ref_sha256=ref_sha,
            voice=voice if args.engine in ("edge", "kokoro") else "",
            rate=args.rate if args.engine == "edge" else "",
            model=args.model if args.engine == "kokoro" else "",
            voices=args.voices if args.engine == "kokoro" else "",
            code_sha256=code_digest,
        )
        prev_digest = (manifest.get("clips") or {}).get(clip["name"])
        if args.skip_existing and os.path.exists(out_path) and prev_digest == digest:
            print(f"SKIP {os.path.relpath(out_path, ROOT)}")
            continue
        if args.engine == "clone":
            synth_clone(
                text, out_path, ref=ref, speed=args.speed,
                sentence_pause=args.sentence_pause,
                exaggeration=args.exaggeration, temperature=args.temperature,
            )
        elif args.engine == "edge":
            synth_edge(text, out_path, voice=voice, rate=args.rate)
        else:
            synth_kokoro(text, out_path, voice=voice, speed=args.speed, model_path=args.model, voices_path=args.voices)
        manifest.setdefault("clips", {})[clip["name"]] = digest
        manifest_changed = True
        print(f"OK   {os.path.relpath(out_path, ROOT)} ({len(narration.spoken_words(text))} words)")

    # Prune clips removed from the narration on a full run so the manifest stays deterministic.
    if full_run:
        keep = {c["name"] for c in clips}
        clips_map = manifest.setdefault("clips", {})
        stale = [name for name in clips_map if name not in keep]
        for name in stale:
            clips_map.pop(name, None)
            manifest_changed = True
    if manifest_changed or not os.path.exists(os.path.join(raw_dir, ".tts-manifest.json")):
        _save_tts_manifest(raw_dir, manifest)


if __name__ == "__main__":
    main()
