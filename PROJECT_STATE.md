# Project State
Last updated: 2026-12-16 · Based on commit: 70945d0e (local main; origin/main ce14a38a) · By: agent

## Immediate Next Action
Rewrite `projects/in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/anim/build_autokey.py` for creeper pass 5 (clean box-prop chest/bed helpers, tight portrait framing, full rework of all 36 shots), regenerate `anim/autokey.json`, pass local static gates, commit/push project files, and dispatch GitHub Actions `render-chunked-tts.yml`. Done when a new Actions run passes staging/render/publish and a new release MP4 exists.

## Current Objective
Rework the creeper film `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house` (pass 5) to fix the 0–30s viewer critique and likely ending issues, validate on GitHub Actions only, and publish a new render.

## In Progress
- Pass-5 rewrite of creeper `anim/build_autokey.py` NOT yet written; current file is pass-4 plus one local shot-06 diff.
- Framework docs `MODEL_MEMORY_GUIDE.md` + `PROJECT_STATE.md` added for continuity.

## Current Status
- [verified 2026-12-16] Local `python3 scripts/preflight.py <creeper-slug> --strict --pre-stage` → 0 FAIL, 0 WARN (pass-4 tree); `node scripts/check_props.mjs <slug>` → 21 props, 0 invalid; `python3 scripts/test_direction.py` → 68 passed.
- [verified 2026-12-16] Last published release is render-11 (`InThisTownUnderTheMountainIHidACatInMyHouse.mp4`); audit frames at `/tmp/opencode/creeper_render11.mp4`, `/tmp/opencode/p5ref/`, sheets `/tmp/opencode/p5sheet_*.png`.
- [claimed] Local `main` 70945d0e is behind `origin/main` ce14a38a (Actions-generated audio/timing commit). Do NOT stage unrelated working-tree diffs or drop `stash@{0}`.

## Blockers and Known Bugs
- Render-11 audit: dark/far wides with tiny characters (01,05,08–13,20–24,30–36); scrambled BlockProp `entity/chest/normal` chests (06,08); tiny kid/stretched cat in 07; table dominates 16–18; giant player far in 30–31; empty ending 36.
- GitHub Actions re-synthesizes narration with the default cloned Chatterbox TTS each run: word timings and shot lengths can shift; design with hard cuts and point subjects, not fragile blended sweeps.

## Commands
- regen autokey: `python3 projects/in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/anim/build_autokey.py` (run from repo root)
- static gate: `python3 scripts/preflight.py in-this-town-under-the-mountain-i-hid-a-cat-in-my-house --strict --pre-stage`
- props: `node scripts/check_props.mjs in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`; tests: `python3 scripts/test_direction.py`
- dispatch: `gh workflow run render-chunked-tts.yml --ref main -f slug=in-this-town-under-the-mountain-i-hid-a-cat-in-my-house -f composition=InThisTownUnderTheMountainIHidACatInMyHouse -f speed=1.15 -f sentence_pause=0.20 -f exaggeration=0.35 -f gap=0.10`
- memory emulators: `/tmp/opencode/gate_check.py`, `/tmp/opencode/staged_check.py`, `/tmp/opencode/sim11.py` (read-only/local analysis only)

## Environment
- Repo: `/home/mellbot/Desktop/kmanincraftghhj22` (workdir `/home/mellbot`). Remote validation/render only; laptop reserved for TF2.
- Local allowed: lightweight text edits, build_autokey regen, static preflight, read-only analysis/frame extraction, git. NO local render/TTS/mix/smoke/staging loops.

## Important Files
- `projects/in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/anim/build_autokey.py` — 36-shot spec to rewrite pass 5
- `.../anim/autokey.json` — generated spec; `.../review.md` — required keyword gates + fix log
- `.../narration.md` — cues/word anchors; `.../sets/build_sets.py` — set geometry/spots
- `scripts/mcshort/cam_director.py`, `scripts/mcshort/autokey.py`, `scripts/safecraft.py`, `scripts/preflight.py` — camera/gate contracts
- `templates/reusable/props.py` — `_v3`/`_box`/`_static_boxprop` reference helpers (define local copies)

## Technical Decisions
- GitHub Actions is the only render/validation authority; push `main` + dispatch authorized. — owner rule — revisit: no
- Use clean local box-prop chest (spruce body, oak lid, iron trim, flat gold latch) for moving/static chests instead of BlockProp `entity/chest/normal` atlas boxes; use `raw.chests`/`props chest:true` for hinged open/close. — fixes scrambled chest texture — revisit: no
- Avoid BlockProp `tags` on committed specs (HEAD validator safety); numeric `f0=0` only, timing via path keys. — revision/staging safety — revisit: no
- Portrait 9:16: tight point subjects `{at,h,min_d,facing}` with explicit `azimuth/azimuthTo/elevation/elevationTo/fov/fovTo/headroom/move`; hard `move:"cut"` between different subjects; avoid `targets` spans (span distance explodes). — fixes far/tiny shots — revisit: no
- Do not stage/overwrite unrelated working-tree changes (workflows, scripts, apology film, docs) or drop stash. — owner/repo safety — revisit: no

## Failed Approaches
- Tried: pass-1..4 group-wide/subshot blends with `targets` spans + BlockProp chest atlas. Result: far/dark tiny figures, cropped heads, scrambled chests, viewer retention loss. Retry only if new evidence; pass-5 replaces with tight points/hard cuts/clean box chest.
- Tried: local full render/TTS/mix/ci loops. Result: forbidden by owner ("laptop stays idle, for tf2 only"). Retry only if owner explicitly authorizes.

## Verification
- [2026-12-16 @70945d0e] static preflight/check_props/test_direction on pass-4 → PASS 0 FAIL/0 WARN, 21/0, 68/0. Limits: does not prove rendered video look; Actions authoritative.
- [2026-12-16] fresh word timings + `Film.legal_spot` for planned pass-5 positions (cave/house-int/mouth/mouth-day/cave-flashback) → all planned spots legal (only airborne cat key non-standing). Limits: timings can shift after Actions TTS.

## Completed
- Passes 1–4 framework gates + story fixes committed/pushed to 70945d0e; Actions render-11 published 2026-12-16; full render-11 storyboard audit + pass-5 shot plan drafted; memory files added.

## Remaining
1. Write pass-5 `build_autokey.py` per plan and regenerate `autokey.json`.
2. Run static gates + gate/staged emulators; iterate to 0 FAIL/0 WARN.
3. Update `review.md` with pass-5 fix log (keep keyword groups; state final watch deferred to Actions).
4. Stage only creeper project files; reconcile with `origin/main` (`ce14a38a`); commit/push; dispatch Actions; monitor through publish.
5. Watch new Actions render and report outcome.

## Open Questions for the Human
- None blocking. Final human watch/listen on new release still recommended after Actions publishes.

## Framework Update 2026-12-17 (faces + topics/agents)
- Vanilla faces: `src/minecraft/mobs/expr.ts` no longer draws cartoon expression overlays (`buildExprPlane`/`getExprTexture` return null); elastic bounce toned to subtle; `expr` acts/aliases/preflight unchanged. Verified old renders showed painted sad/angry mouths/tears — now skins stay vanilla.
- Topics reworked: `topics/server-lore/{README,SCRIPT,SHOTS,REFERENCE-SCRIPTS}.md` now follow *He Kept Digging STRAIGHT DOWN..* (hook rule+goal, repeated failure montage, ritual calls, bedrock dead end, parent reversal, warm payoff, story CTA). `topics/in-this-town/README.md` + `WHY-IT-WORKED.md` add compact *Pull The Ladder Up* study (rule+stake in 4s, physical scale, wound→mirror, ticking clock, active hero, dilemma ending).
- Agents/skills: `skills/minecraft-story/SKILL.md` + `agents/{script-writer,formula-analyst,mc-keyer}.md` now enforce reference structure, narration=visual match, dynamic blocking, vanilla-face acting, no generic repeated plots.
- Scaffold: `scripts/new_short.py` server-lore starter and `templates/server_lore_template.py` header updated to the new spine.
- Checks: `tsc --noEmit` clean; `scripts/test_direction.py` 68 passed.
- Scaffold verified 2026-12-17: `npm run new -- "..." --topic server-lore` now builds the new "built straight up" reference-shape starter and passes `preflight.py` 0 FAIL / 0 WARN out of box; template story/acts rewritten, all agent docs aligned, skill tests 54/54 pass, test_direction 68/68 pass, tsc clean.

## Framework Update 2026-12-17 (cloned TTS default + Qwen second critic + hook over-zoom guard)
- **DO NOT RENDER ON THE LAPTOP — even on arena.ai, render in GitHub Actions.** Local work is text/code edits, static preflight/test_direction, and git.
- **Cloned Chatterbox TTS is the default** (`scripts/tts.py` engine `clone`; `assets/voice/clone-this-ref.mp3`; pitch-preserved 1.15x; internal pauses ~0.04s; 0.2s sentence pause incl. trailing; MP3 24k mono 160k; loudnorm `I=-15:TP=-1.5:LRA=9`; exaggeration 0.35). Edge/kokoro only explicit legacy `--engine` fallback. Workflows (`clone-voice.yml`, `render-chunked-tts.yml`, `render-with-tts.yml`, `tts.yml`) install CPU torch/torchaudio + chatterbox-tts on GitHub runners; inputs `speed`, `sentence_pause`, `exaggeration`.
- **Qwen pre-render second critic:** `scripts/nim_critic.py <slug>` (model `qwen/qwen4-35b-a3b`) sends fresh smoke sheets + narration/builders/camera specs, requires strict PASS/FAIL JSON, fails closed on timeout/429/truncated/invalid, uses a non-blocking single-flight lock + GitHub older-run check (`WAITLISTED: qwen critic is busy reviewing <slug>`, exit 0 with `--allow-waitlist`), 25 RPM spacing/rolling cap, second key fallback only. Integrated into `render.yml`, `render-chunked-tts.yml`, and standalone `qwen-critic.yml`. Keys only in GitHub secrets `NVIDIA_API_KEY` / `NVIDIA_API_KEY_2` or gitignored `.env` (`.env.example` template); never print/commit.
- **Camera over-zoom fix:** `cam_director.clamp_part_zoom()` caps zoom-in ratio at `1.45x` normal / `1.40x` hook + first-3s (size frac `<=0.90`, fov `>=34°`) unless explicit opt-out `"allow_zoom": true` (or `allowOverzoom` / `zoom_clamp:false`); fixed `_expand_spec` preset merge bug; `preflight.py` adds `HOOK_OVERZOOM` gate; `test_direction.py` fixture added. Verified `test_direction.py` 69 passed / 0 failed; `preflight.py TheOneBlockBridge` 0 FAIL / 0 WARN.

## Framework Update 2026-12-17 (Qwen critic anti-yesman + reference floor)
- `scripts/nim_critic.py` is now an explicit adversarial non-yesman: prompt forbids rewarded intent/effort and requires a studied `reference_floor`, a substantive `devils_advocate` case against passing, and >=3 shot-cited `evidence` entries from distinct real project shots for any PASS.
- Fail-closed validation rejects PASS with missing/below-reference floor, missing/placeholder/thin `devils_advocate`, missing/vague/fewer-than-3/non-distinct/invented-shot `evidence`, blocking defects, or truncated output. Below-floor FAIL with no defects synthesizes a `[STORY]` blocker.
- `scripts/test_direction.py` adds 19 critic regression checks (88 passed / 0 failed total). Docs (`AGENTS.md`, `DIRECTOR-CONTRACT.md`, `VOICE-AND-TTS.md`) updated. Dry-run loads all 3 owner reference docs (26,588 reference chars).
