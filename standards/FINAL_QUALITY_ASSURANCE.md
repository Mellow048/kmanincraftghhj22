# Final Quality Assurance Standard

> **A completed render is not a completed task. A verified, believable, narratively complete visual performance is a completed task.**

## 1. Zero-Tolerance Defects (Fix Before Final Render!)
- Narration says X, visuals show Y or stand idle (e.g. *"tripped"* standing straight, *"poured out"* holding nothing, *"ducked"* standing exposed, *"hopped down"* teleporting).
- Broken geometry / floating mob parts (always zoom into faces/ears/legs/hands!).
- Wrong/fake props (plain brown cube or exploded UV sheet instead of the real Minecraft chest!).
- Solid yellow `peek` glow glitches.
- Lazy wide shot when narration explicitly lists 3 POV things (*"chain, dog, crowd"*).
- Unexplained random gags or abrupt endings that cut off before the emotional payoff lands.

## 2. Deterministic Checks (Run Locally — 0% GPU)
```bash
python3 scripts/test_direction.py
npm run typecheck
python3 scripts/preflight.py <slug> --strict
# run stage_composition.py <slug> only if mc-assets/ and words.json already exist; otherwise CI stages it
```
All must exit `0` (`0 FAIL`). Fast models (like Flash): fix, then **re-run once more** after your last edit! Note: `preflight.py` / `safecraft.py` guard real geometry & schema bugs while allowing creative humanoid crouching, `trip`, `duck`, `bed`, and extended multi-angle single-location sequences.

## 3. Visual Smoke Audit (Agent Self-Critique First — 0 NIM RPM!)
- Download `audit-<CompId>` from GitHub Actions (`render-chunked-tts.yml`, `engine=edge`, `audit_only=true` — skips Qwen automatically unless `run_qwen=true` so draft passes save shared NIM RPM for workers!).
- Open **every** `sheet*.png` tile and compare pixels literally against the spoken caption printed above each tile.
- **Evidence policy:** Never claim an uninspected frame passed. A script or animation plan is NOT proof of rendered quality.
- **Offline / Self-Audit Protocol (when conserving worker RPM or when NIM critic returns `CRITIC_OFFLINE` exit `4` / HTTP 502/503/504):**
  1. Never stall waiting for an offline provider.
  2. Record the exact HTTP error + UTC timestamp (or RPM-saving self-audit note) under `## Offline Critic Self-Audit` in `review.md`.
  3. Score the 6 points honestly against `references/` (Concrete Hook, Visual-Narration Match, Staging & Clarity, Pacing & Silence, Emotional Arc & Cost, Earned Ending & Callback).
  4. Document concrete per-shot `- [01] ...` visual observations + `Kept WARNs` + the **4 self-review answers** (mute test, story at its word, watched all the way through, followed start to finish).
  5. Only pass `skip_qwen=true` on the final render (`audit_only=false`) **after** every real defect spotted on the smoke sheets is fixed and verified.

## 4. Post-Release Logging
After publishing the verified MP4 release link, log the new episode in `memory/STORY_HISTORY.md`, `memory/USED_PREMISES.md`, `memory/USED_ENDINGS.md`, `memory/CHARACTER_REGISTRY.md`, and any lessons in `memory/PRODUCTION_FAILURES.md`.
