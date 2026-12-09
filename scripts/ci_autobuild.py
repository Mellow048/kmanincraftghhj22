#!/usr/bin/env python3
"""Branch-opt-in CI autobuild hook used by `stage_composition.py` on GitHub Actions.

Why this exists: GitHub only lets `workflow_dispatch` address workflow files registered on the default branch, while
those workflows (`stills.yml`, `render.yml`) check out the dispatched branch and run the BRANCH's `stage_composition.py`.
A project carrying `projects/<slug>/ci_autobuild.json` can therefore build real Edge-TTS WordBoundary narration, level
it (~235 WPM), mix music/SFX, run the audio guard, re-anchor sets/autokey, pass the full geometric `mcq` gate, shoot
single-bundle contact sheets + a Minecraft pixel thumbnail, and commit the results back to THIS branch from a single
job (`stills`, `plan`, `preview`) — never from parallel matrix chunk jobs (`render`), which only stage committed files.

Audio is rebuilt only when `audio/timing.json` is `estimated`, `audio/mix.mp3` is missing, or `force_audio` is true;
QA stills are shot only when audio was rebuilt, `force_qa` is true, or `qa/sheet-1.png` is missing. Diagnostics under
`projects/<slug>/qa/` are committed even when a stage fails, and the failure is re-raised so Actions stays red.
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tarfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SINGLE_JOBS = {"stills", "plan", "preview", "audio-qa"}


def load(slug: str) -> dict | None:
    # An explicitly ungated render must not run the QA post-hook or report a gate pass it did not check.
    if os.environ.get("CI_SKIP_AUTOBUILD") == "true":
        return None
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return None
    if os.environ.get("GITHUB_JOB", "") not in SINGLE_JOBS:
        return None
    proj = ROOT / "projects" / slug
    cfg_path = proj / "ci_autobuild.json"
    if not cfg_path.is_file():
        return None
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    if not cfg.get("enabled", True):
        return None
    cfg["_state"] = {"audio_built": False, "failures": [], "started": time.time()}
    return cfg


def _run_logged(cmd: list[str], log_path: Path, *, check: bool = True) -> int:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "w", encoding="utf-8") as fh:
        fh.write(f"$ {' '.join(cmd)}\n\n")
        fh.flush()
        p = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        assert p.stdout is not None
        for line in p.stdout:
            sys.stdout.write(line)
            sys.stdout.flush()
            fh.write(line)
        rc = p.wait()
    if check and rc:
        raise subprocess.CalledProcessError(rc, cmd)
    return rc


def _needs_audio(proj: Path, cfg: dict) -> bool:
    if cfg.get("force_audio"):
        return True
    if not (proj / "audio" / "mix.mp3").is_file() or not (proj / "audio" / "words.json").is_file():
        return True
    tf = proj / "audio" / "timing.json"
    if not tf.is_file():
        return True
    try:
        if json.loads(tf.read_text(encoding="utf-8")).get("estimated"):
            return True
    except Exception:
        return True
    return False


def prepare(slug: str, cfg: dict) -> None:
    """Voice -> alignment -> mix -> audio guard -> sets + autokey re-anchor (before voxel staging)."""
    proj = ROOT / "projects" / slug
    qa = proj / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    st = cfg["_state"]
    if not _needs_audio(proj, cfg):
        print(f"[ci_autobuild] {slug}: committed aligned audio + mix present; reusing (no TTS)")
        # post() re-runs qa_audio_guard, which probes ffmpeg via imageio-ffmpeg; fresh runners only install
        # imageio-ffmpeg on the TTS path, so ensure the wheel is present on reuse runs too.
        frc = _run_logged([sys.executable, "-m", "pip", "install", "--no-cache-dir", "imageio-ffmpeg"],
                          qa / "pip_reuse.txt", check=False)
        if frc:
            st["failures"].append(f"pip install imageio-ffmpeg (audio reuse) failed (exit {frc}); see qa/pip_reuse.txt")
        return

    wpm = str(cfg.get("wpm", 235))
    gap = str(cfg.get("gap", 0.25))
    voice = str(cfg.get("voice", "en-US-GuyNeural"))
    rate = str(cfg.get("rate", "+0%"))

    # pocketsphinx 5.1.1 skipped cp312 wheels (sdist needs swig + ALSA headers); 5.0.4 ships cp311..cp313 manylinux.
    # PocketSphinx is only the forced-aligner fallback when Edge WordBoundary cannot cover a clip, so keep it best-effort
    # after pinning, while edge-tts + imageio-ffmpeg are required and fully logged to qa/pip.txt.
    print(f"[ci_autobuild] {slug}: installing TTS/alignment packages ...")
    prc = _run_logged([sys.executable, "-m", "pip", "install", "--no-cache-dir", "edge-tts>=7.0,<8", "imageio-ffmpeg"],
                      qa / "pip.txt", check=False)
    if prc:
        st["failures"].append(f"pip install edge-tts/imageio-ffmpeg failed (exit {prc}); see qa/pip.txt")
        return
    with open(qa / "pip.txt", "a", encoding="utf-8") as fh:
        fh.write("\n$ pip install --no-cache-dir pocketsphinx==5.0.4 (optional forced-alignment fallback)\n")
        ps = subprocess.run([sys.executable, "-m", "pip", "install", "--no-cache-dir", "pocketsphinx==5.0.4"],
                            cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
        if ps.returncode:
            fh.write(f"WARNING: pocketsphinx==5.0.4 install exited {ps.returncode}; Edge WordBoundary alignment still active.\n")
            print(f"[ci_autobuild] WARNING: pocketsphinx install exited {ps.returncode} (continuing with Edge WordBoundary)")

    try:
        with open(qa / "voice_build.txt", "w", encoding="utf-8") as fh:
            fh.flush()
            p1 = subprocess.run([sys.executable, str(ROOT / "scripts/edge_align.py"), slug, "--voice", voice, "--rate", rate],
                                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            fh.write(p1.stdout)
            sys.stdout.write(p1.stdout)
            if p1.returncode:
                raise subprocess.CalledProcessError(p1.returncode, "edge_align.py")
            p2 = subprocess.run([sys.executable, str(ROOT / "scripts/narration.py"), "build", slug, "--require-alignment", "--wpm", wpm, "--gap", gap],
                                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            fh.write(p2.stdout)
            sys.stdout.write(p2.stdout)
            if p2.returncode:
                raise subprocess.CalledProcessError(p2.returncode, "narration.py build")
        st["audio_built"] = True
    except subprocess.CalledProcessError as e:
        st["failures"].append(f"voice/narration failed (exit {e.returncode}); see qa/voice_build.txt")
        return
    except BaseException as e:  # never let an unexpected TTS/FS error skip diagnostics commit-back
        import traceback
        (qa / "voice_error.txt").write_text(traceback.format_exc(), encoding="utf-8")
        st["failures"].append(f"voice/narration crashed: {e!r}; see qa/voice_error.txt & qa/voice_build.txt")
        return

    rc = _run_logged([sys.executable, str(ROOT / "scripts/sound.py"), "build", slug], qa / "sound_build.txt", check=False)
    for src_name, dst_name in (("timeline.png", "mix_timeline.png"), ("effects.txt", "effects.txt")):
        src = ROOT / "out" / "sound" / slug / src_name
        if src.is_file():
            (qa / dst_name).write_bytes(src.read_bytes())
    if rc:
        st["failures"].append(f"sound.py mix reported failures (exit {rc}); see qa/sound_build.txt & sound.lock.json")

    grc = _run_logged([sys.executable, str(ROOT / "scripts/qa_audio_guard.py"), slug], qa / "audio_guard.txt", check=False)
    if grc:
        st["failures"].append("qa_audio_guard failed; see qa/audio_report.json")


def reanchor(slug: str, cfg: dict) -> None:
    proj = ROOT / "projects" / slug
    qa = proj / "qa"
    st = cfg["_state"]
    try:
        with open(qa / "reanchor.txt", "w", encoding="utf-8") as fh:
            for rel in ("sets/build_sets.py", "anim/build_autokey.py"):
                script = proj / rel
                if script.is_file():
                    subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True, stdout=fh, stderr=subprocess.STDOUT)
            subprocess.run([sys.executable, str(ROOT / "scripts/preflight.py"), slug], cwd=ROOT, check=True, stdout=fh, stderr=subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        st["failures"].append(f"reanchor/preflight failed (exit {e.returncode}); see qa/reanchor.txt")


def post(slug: str, cfg: dict, stage_error: BaseException | None, stage_log: str) -> None:
    """After voxel staging + build.py (+ mcq gate): QA stills, thumbnail, REPORT.md, commit & push; re-raise failures."""
    try:
        _post_inner(slug, cfg, stage_error, stage_log)
    except SystemExit:
        raise
    except BaseException as e:
        # Last-resort net: even a corrupt report JSON or post-crash must still try to land diagnostics on the branch.
        import traceback
        qa = ROOT / "projects" / slug / "qa"
        qa.mkdir(parents=True, exist_ok=True)
        (qa / "post_error.txt").write_text(traceback.format_exc(), encoding="utf-8")
        cfg["_state"]["failures"].append(f"post() crashed: {e!r}; see qa/post_error.txt")
        info = {"slug": slug, "run_number": os.environ.get("GITHUB_RUN_NUMBER"), "failures": cfg["_state"]["failures"]}
        (qa / "run.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
        try:
            commit_and_push(slug, info)
        finally:
            raise SystemExit("ci_autobuild failed:\n  - " + "\n  - ".join(cfg["_state"]["failures"])) from e


def _post_inner(slug: str, cfg: dict, stage_error: BaseException | None, stage_log: str) -> None:
    proj = ROOT / "projects" / slug
    qa = proj / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    st = cfg["_state"]
    if stage_log:
        (qa / "gate.txt").write_text(stage_log, encoding="utf-8")
    if stage_error is not None:
        st["failures"].append(f"stage/build/mcq gate failed: {stage_error}; see qa/gate.txt")

    # Re-run the audio guard against final files whenever audio exists.
    if not st["audio_built"] and (proj / "audio" / "timing.json").is_file() and not json.loads((proj / "audio" / "timing.json").read_text(encoding="utf-8")).get("estimated"):
        grc = _run_logged([sys.executable, str(ROOT / "scripts/qa_audio_guard.py"), slug], qa / "audio_guard.txt", check=False)
        if grc:
            st["failures"].append("qa_audio_guard failed; see qa/audio_report.json")

    plan_dir = ROOT / "public" / "mc-preview" / slug / "short"
    plan_ready = (plan_dir / "plan.json").is_file() and (plan_dir / "direction.json").is_file()
    if os.environ.get("CI_CAPTURE_STAGED_BASES") == "true" and plan_ready:
        # A small, temporary archive lets a local FAST build use the real compiled block models. The normal
        # Actions artifact may live on a host unavailable to a local sandbox; the branch's QA commit remains
        # accessible. It contains only base-set geometry, no game textures or generated per-shot copies.
        auto_spec = json.loads((proj / "anim" / "autokey.json").read_text(encoding="utf-8"))
        bases = sorted({s.get("set") for s in (auto_spec.get("shots") or {}).values() if s.get("set")})
        stage = plan_dir.parent
        with tarfile.open(qa / "staged-bases.tar.gz", "w:gz") as archive:
            for ident in bases:
                for name in ("world.json", "backdrop.json"):
                    path = stage / ident / name
                    if path.is_file():
                        archive.add(path, arcname=f"{ident}/{name}")
            for name in ("plan.json", "direction.json"):
                archive.add(plan_dir / name, arcname=f"short/{name}")
    if stage_error is not None and plan_ready:
        # Full WARN/FAIL detail (build.py truncates WARN lines) + visual contact sheets below so red-gate runs
        # still land inspectable frames on the branch; the run stays FAIL via st["failures"].
        _run_logged([sys.executable, str(ROOT / "scripts/mccheck/mcq.py"), "gate", f"{slug}/short", "-v"],
                    qa / "gate_verbose.txt", check=False)
    audio_ok = not any("voice/narration" in f or "audio_guard" in f or "sound.py" in f for f in st["failures"])
    # A stills workflow can request a quick geometry probe: stage and report, but don't spend 10–15 minutes
    # rendering sheets which the caller already has. The job still fails normally if the stage/gate fails.
    want_qa = (os.environ.get("CI_QA_PROBE") != "true" and
               (st["audio_built"] or bool(cfg.get("force_qa")) or not (qa / "sheet-1.png").is_file()) and
               (not st["failures"] or (plan_ready and audio_ok)))
    if want_qa:
        thumb_shots = ",".join(cfg.get("thumb_shots") or ["12", "01"])
        thumb_offsets = ",".join(str(x) for x in (cfg.get("thumb_offsets") or [0.62]))
        rc = _run_logged(
            ["node", str(ROOT / "scripts/mcshort/qa_stills.mjs"), slug, f"--scale={cfg.get('qa_scale', 0.375)}",
             f"--thumb-shots={thumb_shots}", f"--thumb-offsets={thumb_offsets}"],
            qa / "stills.txt", check=False,
        )
        if rc:
            st["failures"].append(f"qa_stills.mjs failed (exit {rc}); see qa/stills.txt")
        elif cfg.get("thumb") and int(cfg.get("thumb_pick", 0)) >= 0:
            manifest_path = ROOT / "out" / "qa" / slug / "manifest.json"
            if manifest_path.is_file():
                man = json.loads(manifest_path.read_text(encoding="utf-8"))
                pick = int(cfg.get("thumb_pick", 0))
                if man.get("thumbs"):
                    raw = man["thumbs"][min(pick, len(man["thumbs"]) - 1)]["file"]
                    th = cfg["thumb"]
                    out_png = ROOT / "thumbnails" / f"thumb_{slug}.png"
                    out_png.parent.mkdir(parents=True, exist_ok=True)
                    trc = _run_logged([
                        sys.executable, str(ROOT / "scripts/thumbnail.py"), "--raw", raw,
                        "--line1", th.get("line1", ""), "--line2", th.get("line2", ""),
                        "--line1-color", th.get("line1_color", "white"), "--line2-color", th.get("line2_color", "gold"),
                        "--pos", th.get("pos", "top"), "--out", str(out_png),
                    ], qa / "thumb.txt", check=False)
                    if trc:
                        st["failures"].append(f"thumbnail.py failed (exit {trc}); see qa/thumb.txt")

    # Optional extra post-hook (e.g. committing an external helper or regenerating a doc): projects/<slug>/ci_post.py
    post_py = proj / "ci_post.py"
    if post_py.is_file() and not st["failures"]:
        spec = importlib.util.spec_from_file_location(f"ci_post_{slug}", post_py)
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if hasattr(mod, "run"):
                mod.run(ROOT, proj, qa)

    run_info = {
        "slug": slug,
        "job": os.environ.get("GITHUB_JOB"),
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "run_number": os.environ.get("GITHUB_RUN_NUMBER"),
        "run_url": f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/{os.environ.get('GITHUB_REPOSITORY', '')}/actions/runs/{os.environ.get('GITHUB_RUN_ID', '')}",
        "sha": os.environ.get("GITHUB_SHA"),
        "audio_built": st["audio_built"],
        "elapsed_s": round(time.time() - st["started"], 1),
        "failures": st["failures"],
    }
    (qa / "run.json").write_text(json.dumps(run_info, indent=2) + "\n", encoding="utf-8")
    lines = [f"# Autonomous QA — `{slug}`", "", f"- Run: {run_info['run_url']}", f"- Audio built this run: `{st['audio_built']}`",
             f"- Elapsed: {run_info['elapsed_s']}s", f"- Result: **{'FAIL' if st['failures'] else 'PASS (numbers & geometric gate)'}**"]
    ar = qa / "audio_report.json"
    if ar.is_file():
        r = json.loads(ar.read_text(encoding="utf-8"))
        lines += ["", "## Audio", f"- Duration: `{r.get('duration')}s` (`{r.get('totalFrames')}` f), `{r.get('words')}` words, active `{r.get('activeWpm')}` WPM",
                  f"- Clip active-RMS spread: `{r.get('clipActiveRmsSpreadDb')} dB` | sad window: `{r.get('sadWindowSeconds')}s`"]
        if r.get("mix"):
            m = r["mix"]
            lines.append(f"- Mix: `{m.get('lufs')} LUFS`, true peak `{m.get('truePeakDb')} dB`, voice/rest `{m.get('voiceOverRestMedianDb')} dB`, limiter max `{m.get('limiterMaxDb')} dB`")
        for w in r.get("warns") or []:
            lines.append(f"- WARN: {w}")
    fr = qa / "frames.json"
    if fr.is_file():
        f = json.loads(fr.read_text(encoding="utf-8"))
        lines += ["", "## Visual contact sheets"] + [f"- `projects/{slug}/qa/{s}`" for s in f.get("sheets") or []]
    if st["failures"]:
        lines += ["", "## Failures"] + [f"- {x}" for x in st["failures"]]
    lines += ["", "_Audio levels were measured programmatically; audio was not literally auditioned. "
              "The gate results above and any contact sheets are diagnostic, not a claim of visual approval._"]
    (qa / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    commit_and_push(slug, run_info)
    if st["failures"]:
        raise SystemExit("ci_autobuild failed:\n  - " + "\n  - ".join(st["failures"]))


def commit_and_push(slug: str, run_info: dict) -> None:
    ref = os.environ.get("GITHUB_REF_NAME") or ""
    if not ref or ref == "main":
        print(f"[ci_autobuild] not pushing (ref={ref!r})")
        return
    proj = ROOT / "projects" / slug
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)
    paths = [
        f"projects/{slug}/audio", f"projects/{slug}/anim", f"projects/{slug}/sets", f"projects/{slug}/qa",
        f"projects/{slug}/sound.lock.json", f"projects/{slug}/SHOTLIST.md", f"projects/{slug}/ci_autobuild.json",
        f"thumbnails/thumb_{slug}.png", "src/Root.tsx",
    ]
    existing = [p for p in paths if (ROOT / p).exists()]
    if not existing:
        print(f"[ci_autobuild] {slug}: no output paths exist yet")
        return
    # -A stages new + modified + deleted files under existing roots; never fail on a not-yet-generated thumbnail pathspec.
    subprocess.run(["git", "add", "-A", "--", *existing], cwd=ROOT, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        print(f"[ci_autobuild] {slug}: no tracked changes to commit")
        return
    status = "qa-pass" if not run_info["failures"] else "qa-diagnostics"
    subprocess.run(["git", "commit", "--quiet", "-m", f"{status} {slug}: voice, mix, gate & stills (run {run_info['run_number']})"], cwd=ROOT, check=True)
    for attempt in range(1, 5):
        subprocess.run(["git", "fetch", "--quiet", "origin", ref], cwd=ROOT, check=True)
        rb = subprocess.run(["git", "rebase", "--quiet", f"origin/{ref}"], cwd=ROOT)
        if rb.returncode == 0:
            ps = subprocess.run(["git", "push", "--quiet", "origin", f"HEAD:refs/heads/{ref}"], cwd=ROOT)
            if ps.returncode == 0:
                print(f"[ci_autobuild] pushed {slug} ({status}) to {ref}")
                return
        else:
            subprocess.run(["git", "rebase", "--abort"], cwd=ROOT, check=False)
        time.sleep(attempt * 4)
    raise SystemExit(f"ci_autobuild: could not push {slug} commit to {ref} after 4 attempts")
