---
name: minecraft-story
description: Build, visually self-audit, and ship vertical 9:16 Minecraft shorts under projects/<slug>/ without babysitting.
---

# `minecraft-story` — Studio Workflow

Every decision obeys [`RULES.md`](RULES.md) first, then the active topic guide (`topics/<topic>/README.md`), [`CINEMATOGRAPHY.md`](CINEMATOGRAPHY.md), and [`ENGINE_API.md`](ENGINE_API.md).

## Reference Quality Bar (Mandatory Baseline — Read First!)

Before writing any story or shot, run `python3 scripts/reference_gate.py --digest` and read [`docs/REFERENCE_BASELINE_CARD.md`](../../docs/REFERENCE_BASELINE_CARD.md) + [`docs/VIRAL_STORY_PLAYBOOK.md`](../../docs/VIRAL_STORY_PLAYBOOK.md) + the **Owner Taste Card** in [`AGENTS.md`](../../AGENTS.md) plus at least 2 real bundles under [`topics/in-this-town/reference/`](../../topics/in-this-town/reference/) (`the-player-who-sold-everything-for-a-zombie` + `MAKING_A_VIDEO_THAT_IS_NOT_BORING.md` for visual/staging craft; `creeper-parents` / `enderman-parents` for script & idea quality; `topics/server-lore/` for server-lore). Study the structure, never copy the plot.

- **Owner Taste Card (short version):** Love `shader: "server-shaders"`, warm lanterns, vanilla `NameTag`s, official skins (`wide/itt_red`, `wide/itt_girl`, `wide/server_mom`), MC-logic humor/running gags, bone-locked props, `make_boom` + persistent craters, and seamless loops. Hate babysitting, tiny/backwards props, AI bezels, `shield` in `props`, camera clipping/lantern glare, Jesus-walking on water, dead tail freezes, `look="cam"`/`nod`/side-profile spam, and `"everyone cheered"` with no witness.
- **75%+ Stayed-to-Watch Formula:** Bright Frame-0 physical action hook (`0–3s`, `<= 16` words) -> real MC-logic gag -> `<= 2.5s` target median shot (`MEDIAN_SHOT_SLOW` fails `> 3.0s`) -> midpoint escalation (`STALE_REBUILD_OR_NO_ESCALATION`) -> earned reversal + `1.5–2.5s` breath -> seamless loop (`LOOP_VISUAL_MISMATCH`).

- **Hook in first 4s:** weird rule/forbidden action AND personal stakes/goal, shown on Frame 0. No logo/establishing pan/background lecture.
- **Zero narration-video mismatch:** every noun/verb at `@word` is physically on screen AT or BEFORE it is spoken (object, place, body action, held prop, FX). If the frame does not show it, rewrite/restage — never render "believe me bro".
- **No stiff scenes:** every beat has body acting (walk, run, climb, reach, pick up, open, hand off, throw, sit, look-at) and/or camera movement. No frozen mannequins, no standing in one plaza reciting lore. Repeated beats (server-lore montage) must vary depth/lighting/blocking each time.
- **Show emotion vanilla-style:** faces are vanilla Minecraft skins — NEVER painted cartoon eye/mouth overlays. Act with head turns, posture, hands, props, particles, weather/lighting, camera distance, cuts and pauses. Keep `expr` acts for gates if needed, but the mute picture must read.
- **Payoff = earned reversal/setup-payoff:** dead ends and rituals planted earlier must visibly pay off; end on the relationship/choice, then one story-locked CTA in the final beat only.

## Gates (legacy storyboard pipeline, optional) & Single-Pass Pipeline

Only if the user explicitly asks for the legacy storyboard agents (`mc-builder`, `mc-keyer`, `sound-designer`), **GATE STORYBOARD** and **GATE DRAFT** apply. The single-pass pipeline below is the default path; both obey the same Reference Quality Bar and `RULES.md`.

## ⚡ Worker-first (plan first, use when available, never stall)
1. Write/update `projects/<slug>/PLAN.md` FIRST (from `templates/PLAN_TEMPLATE.md`) so you never suffer 200k-context amnesia or re-explain everything.
2. When `python3 scripts/nim_worker.py --status` reports `READY`, batch scoped text/code work into 1 call and verify the reply against real files:
`python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --context <file> --task "..."`
`NIM_WORKER_SLOT` (1 or 2) is inherited from the session; never call NIM directly, print keys, or use the worker for vision frames. If the worker returns **exit `4` (`NIM_WORKER_OFFLINE`)**, no key is set, or the key is cooling down, **just do the task yourself — never stall.**

## Single-Pass Zero-Babysitting Pipeline (Laptop Stays Idle!)

1. **Plan First + Read Topic Benchmark First:** Fill `projects/<slug>/PLAN.md`, then read the matching topic guide (`in-this-town` / `explainer` / `server-lore`). Prefer `npm run beat -- new` (`story.py` ~60–120 lines) over hand-coding 1,000+ raw coordinates.
2. **Scaffold:** `npm run beat -- new "<Title>" --topic <topic>` (or `npm run new -- "<Title>" --topic <topic>`)
3. **Narration + Sound (no local TTS/mix on laptop!):**
   - Write conversational Grade 3–5 `narration.md` wrapped inside ```` ```narration ... ``` ```` with `[01] ...` clip headers (`NARRATION_MISSING_FENCE` / `NARRATION_MISSING_CLIP_HEADER`), concrete nouns/actions, zero documentary openers or `"nobody knew"` filler.
   - Write `sound.json` (`in_this_town_sad.m4a` MUST have `"loop": false`).
   - Run `npm run check:itt -- projects/<slug>/narration.md` for `in-this-town` scripts.
4. **Sets & Choreography (`story.py` via `beatkit.py`, or `templates/*_template.py` + `scripts/safecraft.py`):**
   - Use 1-line helpers exported from both `scripts/safecraft.py` & `scripts/prefabs.py`: `make_boom(...)`, `dig_action(actor, at, f=16, item="iron_shovel")`, `pour_water_action(actor, from_pt, land_pt, f=24)`, `blink_squint(mode="squint_shut"|"blink_open"|"full_blink", *, f=0, end_f=74)`, `sleep_zzz(actor, at, f=0, *, pose="headDrop", y_off=2.9)`, `creeper_wade(points, speed=0.055, *, water_y=-0.55)`, `shield_equip(actor, f=0, *, to=None, block=False)` (`ACT_ALIASES = {"lying": "bed"}`).
   - Frame size, subject focus (`subject={"at": ...}` / `two:a,b` / `wide`), and eyelines match spoken nouns/verbs on every cue.
   - **Natural Eyelines:** Look at partners (`"look": "girl"`), interactive props (`"look": [x,y,z]`), or travel heading. Do **NOT** force `"look": "cam"` across walking, two-shot, or dialogue scenes (`EXCESSIVE_LOOK_CAM` fails at `> max(2, 10%)` non-POV shots unless `allow_fourth_wall`!). Also avoid `BACK_TO_CAMERA`.
   - **Purposeful 2–3s Pacing:** Keep shots readable (target `<= 2.5s` median; `MEDIAN_SHOT_SLOW` fails `> 3.0s`), split >4.0s cues via `sub_shots`, keep camera level (`roll=0`) on `explainer` & `server-lore`, and only use gentle purposeful moves (`three_quarter`, `over_shoulder`, `hero`, `low_angle`, `high_angle`, `reaction_closeup`, `wide`) on `in-this-town`.
   - Use `"cat"` for cats, `"unarmed": True` in `figs` to hide forced default Piglin swords, `"tag": "Name"` for floating nametags, and `raw.sunDisc` (`size: 12-20`) **paired with `raw.cycle`** for sunlight stories (without `raw.cycle`, `sunDisc` renders nothing!).
5. **Fast Static Checks + Browser Preview BEFORE CI (CI Does Heavy TTS/Smoke/Render!):**
   - Run locally (and **re-run once after your final edit** if you're a fast model like Flash!): `python3 scripts/preflight.py <slug> --strict && python3 scripts/reference_gate.py <slug> --strict && python3 scripts/test_direction.py && npm run typecheck`.
   - Keep `tools/tester/tester.html` clean (`MASTER_BASE64=0`), duplicate it via `python3 scripts/tester.py <slug> --copy --raw --build-only`, and **review `tools/tester/tester-<slug>.html` in browser BEFORE dispatching GitHub Actions** (`raw.booms[].cells` hide & `raw.waves` preview run live!).
   - Push to `main` and dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true`; skips Qwen automatically unless `run_qwen=true`, `skip_qwen=true` also accepted for zero-NIM-RPM **agent self-critique** first!).
   - Download `audit-<CompId>` and **inspect EVERY `sheet*.png` with `read_file`** — never skip this step, never ship stale sheets, never ask the user whether it looks good! Fix every missing prop, bad eyeline, tiny item, or wrong framing and re-audit.
6. **Review, Final Cloud Render & Ship:**
   - Fill `projects/<slug>/review.md` with concrete per-shot observations from real smoke pixels + `4 self-review answers`, update `PLAN.md`.
   - Dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=false`) on `main` (optional Qwen check runs once on final if RPM is free; `skip_qwen=true` when keeping worker RPM or during confirmed `CRITIC_OFFLINE` exit `4`). Verify the published GitHub Release MP4 URL.
