# Review — In This Town Under the Mountain, I Hid a Cat in My House

## Card / premise / logline

**Card:** A creeper kid hides a forbidden kitten in the underground creeper town, and the whole village has to decide whether cats are monsters or family.

**Premise:** In a creeper village under the mountain, cats are the one thing every creeper fears. When the kid rescues a soaking kitten, the lie, the panic, and the elder's old story force the town to face that fear.

**Logline:** A creeper boy breaks every rule to shelter a kitten, then watches his terrified town learn to trust her — and the player who comes back for her.

## Gate output

Local static gates were run before handoff:

- `python3 scripts/preflight.py in-this-town-under-the-mountain-i-hid-a-cat-in-my-house --strict --pre-stage` → **0 FAIL, 0 WARN**
- `node scripts/check_props.mjs in-this-town-under-the-mountain-i-hid-a-cat-in-my-house` → `21 prop(s), 0 invalid - ok`
- `python3 scripts/test_direction.py` → `42 passed, 0 failed`
- all-project `python3 scripts/preflight.py --pre-stage` → 13 projects, `0 FAIL` (no creeper findings)

The first staged framing pass did surface **24 FAIL** findings (mostly `HEAD_CUT` on sub-shot edges). Those fixes are recorded below. Per the current production rule, the final staging gate + render are executed on GitHub Actions, not on the local laptop, so the authoritative `0 FAIL` for the staged `direction.json` comes from the render workflow's `stage_composition` step.

## Frames inspected

No local render, smoke run, or TTS was allowed for this pass. The stale `out/smoke/...` sheets are from an older cut and were **not** used as approval evidence.

Frame inspection is therefore deferred to the GitHub Actions render: the workflow stages the fresh `direction.json`, renders every frame chunk, and the resulting film is the first valid moving-frame watch. Static frame composition was reviewed through the staged camera/framing gate output; the remaining visual check must be done on the Actions-produced file.

## Fixes / rework made

- Rewrote the narration to drop promise-trigger words (`carried`, `vanished`, `took`) and to land the hook inside the first cue: “villagers are creepers — but one meow changed everything.”
- Replaced barrel stand-ins with real 3D `visible_chest` / `visible_bed` block props and `chest_carry_slide` motion for the rescue, bedroom, and hiding beats.
- Added real fear reactions wherever a creeper stands within cat range (`twitch`, `shock`, `worried`, retreat paths), while keeping the deliberate calm beats (`trust`, `curled`, `froze in silence`) readable.
- Gave the brother and flashback cat distinct skins so the cast no longer duplicates.
- Removed the floating held-gunpowder mystery: gunpowder is now staged on the ground as `raw.items`; the kid walks past it.
- Added/updated sub-shots for every long hold so camera setups change every 2–3s.
- Hardened the staged framing by switching risky single-character sub-shots to group subjects that include every visible head, preventing `HEAD_CUT`/`BEHIND` failures at frame edges.
- Actions stage pass 1 surfaced 20 `HEAD_CUT`/`BEHIND`/`BLOCKED`/`SEE_BLOCKED` findings once real TTS timing moved the `@word` sub-shot boundaries. Reworked shots 01, 03, 06, 09, 12, 17, 22, 27, 31 and 35: stable front-on group angles, larger padding and `min_d`, hard cuts at group changes, far-away extras removed from framed target sets, and the kid/cat repositioned beside the bell in 27.
- The music mix also failed its first Actions pass at shot 35 (voice only 2.9 dB over the sad bed); the sad section was lowered 3.7 dB and three buried effects lifted, and the next Actions mix passed.
- Actions stage pass 2 (run 49706067690) reduced staging to 3 findings: `03 elder HEAD_CUT` (static hidden extras were still visible), `17 cat BLOCKED`, and `17 cat SEE`. Fixes: the autokey builder now forwards top-level `hidden` to static figures, so the shot 03 extras and shot 08 still cat stay hidden; shot 17 was reworked to compact point subjects (instead of the wide group span that pushed the lens ~12.5 m outside the house), jump arcs on the cat's table leap, and a cat start just off the stair corner. The regenerated `autokey.json` passed local static preflight (`0 FAIL, 0 WARN`) and `test_direction.py` (42 passed).
- Updated `sound.json` word anchors to the rewritten cues (`hauled`, `pushed`, `slipped`, `trust`).
- Actions stage pass 3 (run 49712126382) passed TTS, mix and the framing gate, then surfaced 16 post-stage preflight composition findings across 12 shots (`EMPTY_FRAME`, `SUBJECT_CUTOFF`, `BACK_TO_CAMERA`). Pass-3 rework fixed every finding at the spec level: wider/centred kitchen shots 16–18 and 35 (including moving the shot 29 camera deeper into the open tunnel and keeping the cat's held facing keyed in shot 33), compact point subjects with explicit `min_d`/`headroom` for shots 04, 06, 07, 16, 17, 18, 21, 26, 27, 29, 33 and 35, a static front-facing kid in 26, focused `compose.see` targets in 29 and 35, and adjusted actor poses/azimuths to clear all preflight and gate failures. Local static preflight still reports `0 FAIL, 0 WARN`, `test_direction.py` reports `42 passed, 0 failed`, the local framing-gate emulator reports `0 FAIL` on all 36 shots, and the local staged-preflight replica reports zero findings on all 36 shots. The authoritative staged preflight + render still run on GitHub Actions.
- Actions stage pass 4 (run 49720963154) passed TTS, mix and static preflight (`0 FAIL, 0 WARN`) but failed the framing gate on shot 11 (`f68 elder HEAD_CUT`, 1 FAIL / 103 WARN) because the freshly generated TTS timing moved the `@soft` boundary and the blended sub-shot sweep cropped the elder's head. Pass-4 rework changed shot 11's second sub-shot to a hard `move: cut` at `@soft` and narrowed its `compose.see` elder window to `[0, "@soft-1"]`, so the shot cuts cleanly from the two-shot to the kid closeup instead of sweeping the elder across the edge. Local verification on the regenerated `autokey.json`: framing-gate emulator `0 FAIL` on all 36 shots (including a synthetic TTS timing-shift grid for shot 11), static preflight `0 FAIL, 0 WARN`, staged-preflight replica zero findings for shot 11, and `test_direction.py` `42 passed, 0 failed`. The authoritative staged gate + render remain on GitHub Actions.

## Kept WARNs

The project now reports **no kept preflight WARNs**. The only non-blocking messages are the builder’s scene-reuse notices for the continuous cave-square dialogue block (`09..13`), which is intentionally one sustained conversation in one location; those are not narration/prop mismatches.

## Self-review answers

1. **Mute the film — can you follow it?** Yes, the visual turns are staged as physical beats: the kitten in the rain, the chest rescue, the bedroom hide, the fish slipping off the table, the baited trap, the village panic, the elder’s stick, the fish gift, the bell, the flashback, the giant player kneeling, and the morning fish offering. Each turn has a staged frame or prop that carries it without dialogue.
2. **Three most important lines — where is the named object at its word?** The chest is physically visible and moving at the `@grabbed` / `@shut` / `@pushed` markers (shots 06, 08, 14); the cat is visible beside the kid at the `@cats` marker (shot 35); the fish is visible and sliding at the `@slipped` marker (shot 17). Exact frame numbers are resolved by the remote TTS alignment pass; the `@word` anchors pin the object to the spoken word.
3. **Every WARN kept and why.** None kept in preflight; the builder’s two cave-square reuse notices are intentional continuity, not a mismatch.
4. **Did you look at the finished file?** Not yet. Local rendering/TTS is prohibited and the laptop is reserved, so the finished MP4 will be watched from the GitHub Actions artifact/release. This review does not claim a completed watch.
