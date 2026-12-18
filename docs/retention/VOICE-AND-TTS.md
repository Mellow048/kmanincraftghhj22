# MANDATORY TTS & VOICE STANDARD (IGNORE ALL OLDER VOICE NOTES)

> **DO NOT RENDER ON THE LAPTOP — even on arena.ai, render in GitHub Actions.**
> All narration TTS, alignment, mixing, smoke audits, and MP4 renders belong on GitHub Actions CPU runners. Local machines are for text/code edits, static preflight, and git only.

> **CRITICAL OVERRIDE:** If any older file in this repo mentions `voice-00`, `voice-01`, `voice-08`, slow/heavy documentary voices, or conflicting TTS notes from earlier drafts, **IGNORE THEM.** This document is the single standing voice rule for **every Arena agent** and **every new Short**.

---

## 1. Required Voice Profile (Non-Negotiable Checklist)

Every narration TTS you pick or audition **MUST match ALL FIVE traits**:

| Trait | Required | Immediate Reject (Do NOT Use) |
|---|---|---|
| **Gender** | **Male** | Female narrator (unless casting a specific side character's dialogue line) |
| **Accent** | **No accent / Natural American English** | British, Australian, thick regional, or synthetic ESL-sounding voices |
| **Energy** | **Energetic & engaged** | Sleepy, flat, bored, monotone reading |
| **Age feel** | **Young / NOT old** (teen to young-adult storyteller energy) | Deep grandpa/movie-trailer boomer voice or weathered "wise old man" |
| **Tone** | **NOT too serious** — bright, expressive, reactive, human | Heavy grimdark, stiff news anchor, corporate/explainer robot, melodramatic gloom |

### Why This Exact Voice Wins on YouTube Shorts
- Compare the 1k-in-15h flops vs the winners (*Creeper Parents*, *Enderman Parents*, *Never Walk Alone After Dark*): viewers decide in **0.5 seconds** whether the speaker feels like **a fun friend telling a wild Minecraft story** or **an AI content farm**.
- A young, energetic, unaccented male storyteller sells jokes (*"we're on our ninth baker"*), awkward kid embarrassment (*"they cluck when I walk by"*), AND sudden emotional dread (*"five blocks... two blocks..."*) cleanly in the same 2-minute run.

---

## 2. Audition & Delivery Rules

1. **Test-listen BEFORE batch-recording the whole script:** Generate or audition one 1-sentence test line first (including both a joke beat and an urgent climax beat). If the voice sounds:
   - robotic / "cheap TTS generator"
   - too old, overly gravelly, or too serious
   - accented or clipped with weird mid-sentence pauses
   **reject it immediately and pick a better candidate before generating the rest.**
2. **Delivery speed & clarity:**
   - Natural spoken pace + tuned output via `scripts/narration.py build <film>` around **230–255 words per minute** (`tempo` roughly `1.30x–1.47x`, never muddy or slurred).
   - **Ban 0.8s–1.0s sentence delays:** Raw TTS often injects long silence at every period. The approved cloned pipeline trims internal pauses to **~0.04s** and inserts a **0.2s** pause after each sentence (including the trailing sentence); `narration.py build` additionally enforces `--max-pause 0.43` (capping internal dead pauses to **~0.41–0.46s** between sentences) and `--gap 0.10` between clips. Never bypass `--max-pause` with `0`.
   - Use short intentional breath gaps (`# clip <name> wait 0.25` to `0.45`) ONLY right before punchlines or plot twists — never leave dead-air gaps at the start (`0.0s`) or `0.8s+` gaps between ordinary lines.
3. **Never write "AI trailer" lines:** No TTS on earth can save *"Little did he know, a shadow awaited."* Keep every line conversational, as if spoken out loud to a 9-year-old friend (`docs/NARRATION-RULES.md`).

---

## 3. Mix Check (Post-Build Gate)

When running `python3 scripts/sound.py build <film>`:
- Voice sits **13–17 dB** above the music/ambient bed (median), and **never drops below 3–4 dB** over any SFX burst (`sound.lock.json`).
- **0.0s–0.3s:** Voice starts IMMEDIATELY on beat 1 of the video. No musical intro.

---

## 4. Generating & Aligning TTS (GitHub Actions Only — Cloned Chatterbox Default)

> **Owner rule: agents must use the cloned TTS, NOT Edge TTS.** `edge`/`kokoro` remain legacy explicit `--engine` fallbacks only; never select them for a new film.

1. **Primary TTS (`clone`, default — zero-shot Chatterbox voice clone, owner-approved):**
   - Reference clip: **`assets/voice/clone-this-ref.mp3`**.
   - Baked-in approved pacing: pitch-preserving **1.15x** speed (`atempo`), internal pauses capped at **~0.04s**, **0.2s** pause after every sentence (including the trailing sentence), final loudnorm **`I=-15:TP=-1.5:LRA=9`**, **24 kHz mono 160k MP3**, Chatterbox **`exaggeration=0.35`**, `temperature=0.8`.
   - The wrapper is the default engine:
     ```bash
     python3 scripts/tts.py <slug>
     # or explicitly:
     python3 scripts/tts.py <slug> --engine clone \
       --ref assets/voice/clone-this-ref.mp3 --speed 1.15 --sentence-pause 0.20 --exaggeration 0.35
     ```
     It reads `projects/<slug>/narration.md` via `narration.read_script(slug)` and writes `projects/<slug>/audio/raw/<clip>.mp3`. The Chatterbox model is loaded once per process; sentence splitting/pacing lives in `scripts/clone_voice_sample.py`.
   - **Run it in GitHub Actions, not on the laptop:** use `.github/workflows/render-chunked-tts.yml` (or `render-with-tts.yml` / `tts.yml`), which installs CPU `torch==2.6.0`/`torchaudio==2.6.0`, `chatterbox-tts`, ffmpeg, and caches Hugging Face weights. Inputs: `speed` (default `1.15`), `sentence_pause` (default `0.20`), `exaggeration` (default `0.35`), `gap` (default `0.10`).
   - **Legacy fallbacks (explicit `--engine` only, do NOT use for new films):**
     ```bash
     python3 scripts/tts.py <slug> --engine edge --voice en-US-GuyNeural --rate=+10%
     python3 scripts/tts.py <slug> --engine kokoro --voice am_puck
     ```
2. **Forced Alignment (`pocketsphinx` via cached `uv` environment):**
   - Run `narration.py build <slug> --require-alignment` (`npm run narration -- build <slug> --require-alignment`):
     ```bash
     python3 scripts/narration.py build <slug> --require-alignment
     ```
   - If any word in `narration.md` is missing from CMUdict, add its ARPAbet pronunciation to `SAY` in `scripts/narration.py` and re-run (`--require-alignment` aborts cleanly without replacing outputs).
3. **Final Audio Mix (`sound.py`):**
   ```bash
   python3 scripts/sound.py build <slug>
   ```
   Writes `projects/<slug>/audio/mix.mp3` and `projects/<slug>/sound.lock.json`. Then run `python3 scripts/stage_composition.py <slug>` (`npm run stage -- <slug>`), which stages `mix.mp3` + `voice.wav` and runs `mcq.py gate` (`0 FAIL`).

---

## 5. Pre-Render Qwen Second Critic (Vision + Code)

`scripts/nim_critic.py <slug>` is the critique model gate: Qwen `qwen/qwen4-35b-a3b` (NVIDIA NIM). It automatically attaches the project narration, `anim/build_autokey.py`, `sets/build_sets.py`, `review.md`, compact camera specs, owner reference docs, and **all** fresh CI-generated 2x2 smoke sheets (`out/smoke/<slug>/sheet*.png` + `audit_manifest.json`) and requires strict JSON (`PASS`/`FAIL` + `reference_floor` + `devils_advocate` + shot-cited `evidence` + concrete `blocking_defects`). NIM rejects requests with **5+ images** (`HTTP 422 content safety screening`), so the critic audits all sheets in **vision batches of ≤4 images** (1600px JPEG sheets, thinking enabled with `reasoning_effort="low"` + ~60-word batch / ~100-word final reasoning cap and live shared RPM-budget prompt so it verifies each tile without burning the token budget), strictly parses each batch (shot-cited observations covering every attached sheet, no invented shots, explicit defects list), then runs a text-only synthesis against the reference floor. Any batch visual defect blocks PASS; PASS evidence must cite shots actually observed in the batch reports; batch and final defects are merged/deduped.

The prompt is explicitly adversarial ("do not be a yesman", default skepticism, judge only what is visible in the frames/code) and embeds the canonical owner reference standard (`docs/retention/WHOLESOME-STORY-CRAFT.md`), the owner post-mortem, and the reference narration. **A PASS is impossible unless Qwen (1) studied that reference and judged the story premise, causal act, setup→payoff, and earned payoff equal to or better than *Everyone Gets a Flower Except Me*, (2) wrote a substantive `devils_advocate` case against passing (≥12 words, not a placeholder), and (3) cited at least 3 concrete `evidence` entries from 3 distinct real shot ids in the project.** Generic or below-reference ideas fail as `[STORY]` blocking defects. It **fails closed** on timeout, 429 exhaustion, empty/truncated output, missing/invalid `reference_floor`, thin/missing `devils_advocate`, missing/vague/fewer-than-3/distinct-shot/invented-shot `evidence`, malformed batch output, or invalid JSON. A non-blocking single-flight lock / GitHub in-progress check makes a second caller print `WAITLISTED: qwen critic is busy reviewing <slug>` and exit `0` with `--allow-waitlist` (exit `3` otherwise) without spending RPM; render workflows do **not** pass `--allow-waitlist`, so WAITLISTED fails closed and never renders without PASS. Calls share the 28 RPM/key limiter (Qwen cap 25 RPM, 2.4s spacing); keys come from GitHub Actions secrets `NVIDIA_API_KEY` / `NVIDIA_API_KEY_2` or the gitignored repo-local `.env` (copy `.env.example`). Never commit, print, or put key values in prompts/logs/artifacts.

**Sending work to the critic:** normal shipping path = push `main` + dispatch `render-chunked-tts.yml` (`gh workflow run render-chunked-tts.yml --ref main -f slug=<slug> -f composition=<CompId>`), which builds fresh smoke sheets, runs `ci_gate.py` + Qwen, and only renders on PASS. Before dispatching, the **director must personally review every worker response, the final diff, prior Qwen defect fixes, available smoke artifact sheets, `review.md`, and local static-gate output** — never hand unverified worker output or unseen-frame claims to Qwen. Critique-only CI: `gh workflow run qwen-critic.yml --ref main -f slug=<slug> -f composition=<CompId>` (renders fresh smoke on Actions, uploads `qwen-critic-<slug>` artifacts). Local `python3 scripts/nim_critic.py <slug> --dry-run` validates payloads/batches with zero API calls; live local diagnosis is allowed only on CI-produced sheets via `--audit-dir <extracted>/out/smoke/<slug>`. Read `out/qwen-critic/<slug>.json` (CI artifact `audit-<CompId>`) and fix every blocking defect before re-dispatching; never run smoke/stage/render/TTS locally or bypass the critic.
