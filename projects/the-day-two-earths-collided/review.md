# Review — The Day Two Earths Collided

> **STATUS: DRAFT (NOT VISUALLY INSPECTED — static gates pass, CI smoke still required before claiming final quality).**
> Laptop-idle rule: no MP4 render, no Chromium smoke, no TTS synthesis was run locally. Every claim below is static analysis only.

## What changed in the 2026-12-27 framework + film rework
- Rewrote `anim/build_autokey.py` source (28 shots, 1640 f @ 30 fps) and rebuilt `anim/autokey.json`, `anim/shots.json`, `anim/project.json`, and all 7 voxel sets.
- Character builder now creates NEW unique characters instead of recycling presets: hero `new:Leo:hero`, mom `new:Mara:villager:farmer`, dad/dad-mem `new:Rowan:hero`, kid-fb `new:Baby Leo:kid`, with generated skins `assets/skins/wide/char-{leo,mara,rowan,baby-leo}.png` synced to `mc-assets/custom/skins/wide/`.
- Narrated furniture is real geometry: shots 06/08 stage `visible_table` + 3 `visible_chair` blockProps (tags `table/tableprop`, `chair/chairprop`); the old bare slab/stairs fake chairs were removed from `home-table`.
- Death stays down: shot 07 `dad-mem` and shot 19 `mom` use a persistent `bed` covering the whole shot with a target; `fallBack` is gone. Witnesses kneel/crouch/headDrop/wipeBrow; shots 20/23 add physical crying beats (`wipeBrow`/`headDrop`) for both named criers.
- Camera variety: mixed push/pull/orbit/pan/truck/crane segments with varied lenses/eases/lengths; top archetype share is below the monotony gate threshold and the top signature repeats below threshold. Gate `CAM_MOTION_MONOTONY` passes (old backup failed 25/28 push).
- Acting motivation: no hash-picked filler idle; every staged actor has a narration-motivated physical act. `FILLER_ACTING` gate passes.
- Blocking alternates left/right sides across cuts; `STATIC_BLOCKING` passes (old backup had 100% same-side pairs across 25 shots).
- Each story zone now has its own footprint, house placement/materials and tree layout (`town/home/road/roof-far/roof-mid/roof-touch/roof-impact` variants). Translation-normalized voxel Jaccard is below 0.70 for every zone pair; `SET_LAYOUT_REUSE` passes (old backup had home-table~road-crash=0.91 and roof clones 0.87).
- Narration -> action alignment: 0 `NARRATION_ACTION_MISMATCH` gaps across all 28 shots (old backup failed 9).

## Static Gate Output (applied to rebuilt static project)
- `python3 scripts/preflight.py the-day-two-earths-collided --strict` -> 0 FAIL, 0 WARN
- `python3 scripts/reference_gate.py the-day-two-earths-collided --strict` -> 0 FAIL, 0 WARN
- `python3 scripts/common_sense.py the-day-two-earths-collided --strict` -> 0 FAIL, 0 WARN
- `python3 scripts/tester.py the-day-two-earths-collided --copy --raw --build-only` -> `[verify OK]` (18 embedded files, 184 block tex, 50 entity/skin tex, 1 item tex, bgm=yes, 2782.4 KB)
- `npm run tester:verify -- the-day-two-earths-collided` -> 0 FAIL, 0 WARN

## Known Unverified Risks (must confirm in CI smoke sheets)
- No pixels were inspected. Static gates prove structure/motivation/layout/continuity rules, NOT final visual quality.
- Shot 08 flashback: safecraft auto-turned `kid-fb` to 149° and `mom` to -149° to match `look='dad-mem'`; may read back-of-head-ish in pixels.
- Consecutive shots still share one location (e.g. roof acts, home-table), so background variety across those acts is structurally varied but not visually verified.
- `sound.json` SFX/wind density was not auditioned (no local audio render); no TTS timing or Remotion/Edge smoke run.
- The standalone HTML preview (`tools/tester/tester-the-day-two-earths-collided.html`) is the upload candidate for owner review; it has NOT been rendered or visually inspected.

## Per-Shot Visual Evidence
- Replace DRAFT lines after inspecting real CI smoke frames.
