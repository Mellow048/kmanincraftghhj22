# AGENTS.md — AI Minecraft Video Studio

> **#1 STUDIO LAW (READ FIRST — ABOVE EVERYTHING ELSE):**
> **The script should make the viewer want to know what happens next. The visuals should make the viewer afraid to look away.**

## 0. Exact Task → Command → Output Card (Zero Guessing!)
| Task | Exact Command | Output / Pass Contract |
|---|---|---|
| Digest 7 reference bundles | `python3 scripts/reference_gate.py --digest` | 1-screen floor (`0` extra reads needed to start) |
| Export preview HTML (auto-verified!) | `python3 scripts/tester.py <slug> --copy --raw --build-only` | `tools/tester/tester-<slug>.html` (`[verify OK]`, `0 FAIL`) |
| Re-verify any exported HTML | `npm run tester:verify -- <slug>` | Asserts `slug`, `shots>0`, `[[f,v]]` pairs, real `held.item`, Tester acts |
| Check static + ref gates | `python3 scripts/preflight.py <slug> --strict && python3 scripts/reference_gate.py <slug> --strict` | `0 FAIL, 0 WARN` |
| New silent long-form simulation | `python3 scripts/new_short.py "<Title>" --topic simulation` | 16:9 `1920×1080`, zero TTS, `meme_face()`, `sim_toast()`, `sim_sidebar()`, `>=0.45 SFX/s` |
| Regression suite | `python3 scripts/test_direction.py` | Must pass `100%` (restore missing refs via `git checkout origin/main -- ...`) |
| CI smoke audit (0 NIM RPM) | `gh workflow run render-chunked-tts.yml --ref main -f slug=<slug> -f composition=<Comp> -f engine=edge -f audit_only=true` | Contact sheets + real Edge-TTS `timing.json` + `mccheck` |

> **Pair/object contracts for Tester & Remotion (see [docs/GENERATED_OUTPUT_LIMITATIONS.md](docs/GENERATED_OUTPUT_LIMITATIONS.md)):** `fadeBlack`, `eyelids`, `flashback` MUST be `[[frame, number], ...]` pairs. `shake` MUST be `[{"f": 6, "amp": 0.24, "len": 12}]` objects. `glints` MUST be `[{"actor": id, "f": frame}]` objects. `raw.held[actor][].item` MUST be the item name (`"bone"`), never a prop ID (`"prop-01-bone"`). `sub_shots` MUST be passed directly to `sb.add_shot(..., sub_shots=[...])` (NOT `raw["subShots"]`) so `preflight.py` sees `cam.shots`.
> **Silent Long-Form Topic (`--topic simulation`, [topics/simulation/README.md](topics/simulation/README.md)):** `16:9` `1920×1080` ONLY, ZERO narration/TTS/captions, classic villager meme faces (`meme_face()` -> 9 PNGs in `assets/faces/meme/`), `sim_toast()`, `sim_sidebar()`, and **Johnny-Test SFX spam: 1–2 SFX every 2–3 seconds (`>=0.45 SFX/s`, enforced by `SIM_MISSING_SFX_SPAM`!)**.

## 1. Non-Negotiable Core Rules
- **Laptop stays idle (owner rule):** NEVER run local MP4 renders, Chromium `smoke_render.mjs`, TTS synthesis, or audio mixes on the laptop. Run only pure-Python checks (`preflight.py`, `reference_gate.py`, `test_direction.py`, `stage_composition.py`), `npm run typecheck`, `git`, and GitHub Actions (`render-chunked-tts.yml`).
- **Default TTS is `edge-tts`** (`en-US-GuyNeural`, `--rate=+10%`, owner-preferred `2026-12-20`). `clone`/`kokoro` are opt-in explicit `--engine` backends only. Wrap `narration.md` lines inside ```` ```narration ... ``` ```` with `[01]` clip headers (`NARRATION_MISSING_FENCE` / `NARRATION_MISSING_CLIP_HEADER`) and scaffold `sound.json` via `python3 scripts/sound.py draft <slug>` (`MISSING_SOUND_JSON`).
- **Narration is the floor, NOT the storyboard.** Expand every key verb into anticipation → physical action → contact → follow-through → persistent state. NEVER substitute a standing pose, generic walk, teleport, or fake label for an actual physical action.
- **Autonomous quality gate (self-critique first to save NIM RPM):** Never pause to ask *"is this good?"*. Judge every frame honestly against `standards/FINAL_QUALITY_ASSURANCE.md`, [`docs/REFERENCE_BASELINE_CARD.md`](docs/REFERENCE_BASELINE_CARD.md), [`docs/VIRAL_STORY_PLAYBOOK.md`](docs/VIRAL_STORY_PLAYBOOK.md), and [`topics/in-this-town/reference/`](topics/in-this-town/reference/README.md). **Qwen (`nim_critic.py`) shares the same `NVIDIA_API_KEY` pool as `nim_worker.py` (28 RPM/key hard cap under ~30–40 RPM)**, so during draft iteration use `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works) and do **agent self-critique** first (`0` NIM RPM). Save Qwen for **one optional pre-final check** before final ship; if Qwen returns **`CRITIC_OFFLINE` (exit 4, HTTP 502/503/504)**, record the exact error and complete the **Offline Critic Self-Audit** in `review.md` instead of stalling.
- **Protect secrets & keep-outs:** Never leak API keys (`.env` / GitHub secrets). Never commit untracked owner keep-out files (`GOAL.txt`, stray `thumbnails/*.png`). Never delete `projects/`, `topics/*/reference/`, `unfinished/`, or remote branches.

### Owner Taste Card (1-Screen Cheat Sheet)
| **LOVES** | **HATES (Instant Reject)** | **75%+ Stayed-to-Watch Formula** |
|---|---|---|
| `shader: "server-shaders"`, warm lantern glow, vanilla `NameTag`s (`cast[id]["tag"]`), official skins (`wide/itt_red`, `wide/itt_girl`, `wide/server_mom`) | Babysitting / nagging, narration-video mismatch, tiny/missing/backwards props, dark AI bezels | **0–3s Frame-0 Action Hook:** bright, readable mute action (`HOOK_FIRST_FRAME_BORING`) + twist question `<= 16` words |
| Bone-locked items & `wear_accessory()` props; real MC-logic humor & running gags (sleeping golem, water cancels creeper blast, cats scare creepers) | Camera inside heads/walls/`<0.78m` lantern glare, timid flat camera (`LOW_CAMERA_ENERGY`), flat side-profile / back-of-head / `look="cam"` (`> max(2, 10%)`) / `nod` / stand-and-pan spam | **Pacing, Energy & Script (75k competitor floor):** `<= 2.0s` target median beat (`MEDIAN_SHOT_SLOW` warns `> 2.05s`, fails `> 2.35s`; competitor `1.73s`), mixed cut rhythm (`UNIFORM_PACING_METRONOME`), lively sweeps (`crane_dive`/`birds_eye`/`sky_jump`/`quote_punch`/`whip_pan` auto-blur), `FLAT_ELEVATION_MONOTONY`, `NO_ACT_LIGHT_SHIFT` / `DARK_ONLY_EPISODE`, causal `SO/BUT/THEN` (`MISSING_CAUSAL_PIVOTS`), 2–3 quoted punchlines (`NO_DIALOGUE_INTERRUPT`), foveal captions **`y=0.60`** |
| Hands-on acting & spectacle helpers: `dig_action`, `pour_water_action`, `shield_equip`, `blink_squint`, `sleep_zzz`, `creeper_wade`, `make_boom`, `crowd_pack`, `item_rain_burst`, `chat_bubble`, `add_sign_ring`, `add_castle_backdrop`, `add_territory_grid`, `add_banner_tower`, `add_hay_pyramid`, `make_giant_billboard`, `flashback_grade`, `hook_punch_cut` | Dead tail freezes, Jesus-walking on water, same-set teleport resets, fake confetti booms / bounce hisses, `"everyone cheered"` with no witness | **Ending & Loop (BASELINE LOCK):** cross-topic bright shader/motion floor (`LUMA 108–127`, `SAT 28–35`, `MOTION 4.2–9.9`), exact loop to Shot `01`; NEVER weaken `MEDIAN_SHOT_SLOW`, `UNIFORM_PACING_METRONOME`, `LOW_CAMERA_ENERGY (>=32)`, `NO_ACT_LIGHT_SHIFT`, `MISSING_CAUSAL_PIVOTS`, or `MISSING_SOUND_JSON` |
| Fast `tester.html` preview (`MASTER_BASE64=0` master + `--copy --raw --build-only`) **before** GitHub Actions | Weak/confusing hooks, dry synopses, `shield` in `props` (`PROP_NOT_DRAWABLE`) | **Zero-Drift Helpers:** exported from both `scripts/safecraft.py` & `scripts/prefabs.py`; `ACT_ALIASES = {"lying": "bed"}` |

## 2. Mandatory Reading Map (Step 0 — Do NOT Skip!)
0. **BEFORE writing ANY script or blocking ANY shot (enforced by `scripts/reference_gate.py` in `preflight.py` / `ship_check.py` / `ci_gate.py`):**
   - Run **`python3 scripts/reference_gate.py --digest`** first *(single-screen real-data briefing from all 7 reference bundles — built for 200k-context & sub-30/40 AA models!)*
   - [docs/REFERENCE_BASELINE_CARD.md](docs/REFERENCE_BASELINE_CARD.md) *(45-second cheat-card distilling ALL 7 reference hits — treat as minimum floor!)*
   - [docs/VIRAL_STORY_PLAYBOOK.md](docs/VIRAL_STORY_PLAYBOOK.md) *(7-beat viral structure, MC-logic running gags, continuity laws, & 1-line helpers)*
   - [topics/in-this-town/reference/](topics/in-this-town/reference/README.md) *(MUST cite >= 2 real folders + borrowed craft lessons in `PLAN.md` -> `## 2. Reference Study Ledger`!)*
   - [MAKING_A_VIDEO_THAT_IS_NOT_BORING.md](topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md) *(Film #4 handbook: 7-step verb plan, Level 3–4 acting, phone test, 5-beat handoffs, burst allowlist, 21 bug logs)*
   - [docs/AUTONOMOUS-BASELINE-GUIDE.md](docs/AUTONOMOUS-BASELINE-GUIDE.md) *(6-reference scorecard + no-babysitting loop)*
1. **Before writing or editing ANY script:**
   - [standards/STORY_AND_SCRIPT_WRITING.md](standards/STORY_AND_SCRIPT_WRITING.md)
   - [references/](references/) *(category rules: `InThisTown/`, `ServerLore/`, `Explainer/`)*
   - [memory/STORY_HISTORY.md](memory/STORY_HISTORY.md), [memory/USED_PREMISES.md](memory/USED_PREMISES.md), [memory/USED_ENDINGS.md](memory/USED_ENDINGS.md) *(prevent recycling plots across episodes!)*
2. **Before blocking, animating, or setting cameras:**
   - [standards/NARRATION_VISUAL_ALIGNMENT.md](standards/NARRATION_VISUAL_ALIGNMENT.md)
   - [standards/CHARACTER_PERFORMANCE.md](standards/CHARACTER_PERFORMANCE.md)
   - [standards/CAMERA_DIRECTION.md](standards/CAMERA_DIRECTION.md)
   - [memory/PRODUCTION_FAILURES.md](memory/PRODUCTION_FAILURES.md) *(don't repeat known bugs!)*
3. **Audio, pacing, captions, and sound:**
   - [standards/EDITING_AND_SOUND_DESIGN.md](standards/EDITING_AND_SOUND_DESIGN.md)
4. **Before calling ANY video finished:**
   - [standards/FINAL_QUALITY_ASSURANCE.md](standards/FINAL_QUALITY_ASSURANCE.md)

## 3. Production Pipeline (`projects/<slug>/`) — Plan First, Fast & Amnesia-Proof
See [productions/README.md](productions/README.md) for how episode workspace artifacts map onto existing `projects/<slug>/` files without duplication.

0. **Plan & Reference Study First (`projects/<slug>/PLAN.md`, `frameworkVersion: 4`):** Before coding or delegating, fill ALL sections of `PLAN.md` (scaffolded by `npm run beat -- new` / `npm run new`, or [templates/PLAN_TEMPLATE.md](templates/PLAN_TEMPLATE.md)): Story Snapshot, **Reference Study Ledger (>= 2 real folders in `topics/in-this-town/reference/`)**, **6-Point Scorecard (>= 5/6)**, **7-Step Key-Verb Action Plan**, **Burst Allowlist**, and **>= 2 distinct base zones** (`square-day`/`square-night`/`square-dawn` = 1 zone!). `scripts/reference_gate.py` **FAILs** unfilled placeholders, fake mobs (`snow_golem` box-props), creeper arms, unbuilt wearables, single-zone reskins, and Level-0 prose. Re-read `PLAN.md` after any context compaction.
1. Write/update `narration.md` & `sound.json` -> check `memory/` for originality. *(Prefer `npm run beat` / `story.py` ~60–120 lines instead of hand-coding 1,000+ raw coordinates!)*
2. Build sets (`sets/build_sets.py`) & choreography (`anim/build_autokey.py`) -> register composition in `src/Root.tsx`.
3. Run fast static checks locally *(fast models like Flash: fix, then **re-run once more** after your last edit so nothing slips through! All `fw>=4` strict gates are listed in [skills/minecraft-story/RULES.md](skills/minecraft-story/RULES.md) §14.)*:
   ```bash
   python3 scripts/test_direction.py
   npm run typecheck
   python3 scripts/preflight.py <slug> --strict
   python3 scripts/reference_gate.py <slug> --strict
   ```
   *(Run `python3 scripts/stage_composition.py <slug>` only when `mc-assets/` is already extracted and `words.json` exists — otherwise CI stages it.)*
   - **Reusable 3D Pre-Flight Tester & Mini Editor (`tools/tester/tester.html`):** Keep `tools/tester/tester.html` **clean and untouched** (`MASTER_BASE64=0` — NEVER bake a short or Mojang PNGs into it). For **every** short you build or rework (especially with 2–4 parallel sessions), **duplicate it and review in your browser BEFORE dispatching GitHub Actions**:
     ```bash
     python3 scripts/tester.py <slug> --copy --raw --build-only   # alias: npm run tester -- <slug> --copy --raw --build-only
     ```
     This writes a standalone, gitignored `tools/tester/tester-<slug>.html` (with isolated `localStorage`, auto-loaded voxel sets, `autokey.json`, `shots.json`, `narration.md`, `words.json`, plus real 1.21.10 block/entity/skin textures — works even via `file://`). It includes a Blender-lite **Mini Editor**: all 34 real mob rigs with clickable **Pose Bones (`P`)**, movable **Film Camera** position/target, **Templates (`+`)** (Living mobs, interactable Props, Structures, 2D Text/Pictures, 3D Text), **Auto-Key OFF by default** (unkeyed moves revert on scrub/play unless you press **`K`**), and **Export Patch for Agent (`E`)** (`editor_patch_<slug>.json`). After editing `rig_bridge.ts` or `editor_templates.ts`, re-bundle with `npm run tester:rigs`. *(Does NOT replace final CI smoke audit or `review.md` evidence.)*
4. Push to `main`, dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true` — skips Qwen automatically unless `run_qwen=true`, so draft smoke passes spend `0` NIM RPM).
5. Download `audit-<CompId>` and visually inspect **EVERY** `sheet*.png` tile honestly (**agent self-critique first**). Fix **every** visual mismatch before rendering (`audit_only=false`).
6. Fill `review.md` with per-shot evidence from real smoke pixels + `4 self-review answers`, update `PLAN.md`, push, and dispatch final chunked render (`audit_only=false`; pass `skip_qwen=true` if preserving worker RPM for owner-approved self-audit or when NIM returns confirmed `CRITIC_OFFLINE` exit `4`).
7. Verify published GitHub Release MP4 URL and log the episode in `memory/`.

## 4. Worker-First Speed Rule (Plan First, Never Stall)
- **Use workers throughout the build loop when available** — first run `export NIM_WORKER_SLOT=1` (session 2 uses `2`) and `python3 scripts/nim_worker.py --status` (`0` RPM check). Batch related questions into 1 call and pass `--plan projects/<slug>/PLAN.md` so the worker already knows your goal without re-explaining.
- Usage is logged (secret-free) in `out/nim-limits/worker-usage.jsonl`. Always verify worker replies against actual files/diffs before applying.
- **No-lockout fallback (relaxed rule):** If `nim_worker.py` returns **exit `4` (`NIM_WORKER_OFFLINE`)**, returns an auth error (`401`/`403` exit `1`), no key is configured, or the key is cooling down on `429`/`5xx`, **do NOT stall and do NOT get locked on a rule** — just do the task yourself and keep making progress (mention a `401`/`403` key error once to the owner).
