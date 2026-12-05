# Framework notes — commit `805f481` (learned 2026-12-05)

Working notes from studying the repo at `805f481` ("add Explainer & ServerLore channels, shaders, 3D
glasses/crown, and full cast skins"). Read alongside [AGENTS.md](../AGENTS.md),
[docs/retention/CAMERA-CHOREOGRAPHY.md](retention/CAMERA-CHOREOGRAPHY.md) and the per-topic playbooks.

## 1. Architecture, in one screen

```
VO/topic ── new_short.py ──► projects/<slug>/ anim/{project,shots,autokey}.json
                              ├─ audio/{vo.wav, words.json, timing.json}
                              └─ sets/*.voxel.json
        │
        ├─ autokey.py  (cam_director.py = Sketch_Engine camera brain)  → anim/autokey.json → anim/direction.json
        ├─ stage_composition.py → public/mc-preview/<slug>/short/{plan,direction}.json + world set
        └─ Remotion McShort (src/minecraft/) → 9:16 2K60 MP4, rendered only on GitHub Actions
```

Channel identity is **data, not code**: `--topic` writes `shader`, `cameraStyle`, `captions`, `maxCuts`,
`bgm`/`bgm_sad`, `cast` and the opening shot into `anim/autokey.json` + `anim/project.json`. The renderer
(`McPost.tsx`, `VoxelWorld.tsx`, `Captions.tsx`, `cam_director.py`) just reads those fields.

## 2. The three channels (as scaffolded today)

| | `in-this-town` | `explainer` | `server-lore` |
|---|---|---|---|
| Shader | `default` | `explainer-clean` | `server-shaders` / `-night` |
| Camera style | `in-this-town` (`expoOut`) | `explainer` (lateral slides) | `server-lore` (`inOut` glides) |
| Captions | `mc-pixel`, y 0.715, upper, 1.05 | `clean-sans`, y 0.59, keep case, 1.0 | `smp-pixel`, y 0.575, upper, 0.88, accent `#ffd84d` |
| `maxCuts` | 1 | 6 | 3 |
| BGM | `InThisTownMusic.aac` @ -16 | `explainer_bgm_loop.wav` @ -12 | `up_happy.m4a` @ -14 ↔ `up_sad.m4a` (from section 03) |
| Lead / co-lead | `wide/itt_red` / `wide/steve` | `wide/felint` (3D spectacles) / `wide/sterling` | `wide/server_hero` / `wide/server_owner` (3D ruby crown) |
| Extra cast | — | `explainer_sam`, `explainer_maya`, `explainer_builder` | `server_mom`, `server_bully`, `server_griefer`, `server_friend_a/b/c` |
| Opening shot | `wide` | `two_shot` (`two:lead,colead`) | `wide` + `chatHud` + `crouch`/`badge` acts |

`extra_cast` only pre-registers **two** bodies per channel (`builder`+`sam`, `mom`+`friend`). Any other
skin from `topics/CHARACTERS.md` must be added to `anim/autokey.json → cast` by hand (`{"<id>": {"skin": "wide/<name>", "h": 1.8}}`).

## 3. What `shader` actually switches

- `VoxelWorld.tsx` `SHADER_RIG`: per-preset sky/fog/hemi/sun rig. `server-shaders` = sun 3.15 / sun `#ffe2a8`;
  `explainer-clean` = flat bright `#7ab5ff` sky, near-zero blockLight; `server-shaders-night` = the night rig.
- `resolveShaderMode()` auto-promotes `server-shaders` + `sky.preset: "night"` → `server-shaders-night`. So a night
  Server Lore scene needs no extra flag.
- `McPost.tsx` adds `SunShaftsEffect` + `ShaderFinishEffect` (lift/warm) for server shaders, `GRADE_EXPLAINER`
  and AO 1.4 for explainer, AO 2.8 + bloom 0.72 for server shaders.
- Gotcha in the file's own comment: `autoClear` must stay off, or N8AO silently does nothing.

## 4. Camera system (`scripts/mcshort/cam_director.py`)

- `SIZE_FRAC`: wide .40 / full .58 / medium .88 / close 1.18 / ecu 1.45; distance derived from subject height
  and FOV, so "faraway speck" framing is a data error, not a taste call.
- `SHOT_PRESETS` (16): `establishing, wide, medium, closeup, face_closeup, reaction_closeup, two_shot,
  prop_closeup, over_shoulder, ots_dialogue, hero, dolly_focus, spot_distant, macro_wide, macro_spectacle, pull_back`.
- Subjects: `"<id>"`, `"face:<id>"`, `"two:<a>,<b>"`, a named camera, or `{"at": [x,y,z], "h": 1.3}`.
- Every shot blends out of the previous live pose (`mixPose`, `blend` 0.25–0.90s); `reveal` snap-zooms
  0.30–0.60s **before** a target word.
- `compose.see` is the contract that autofit must keep every named subject/target in frame — never ship
  `frame: ["lead"]` when a co-star or prop is the point of the line.

## 5. Acting surface added in this commit

- `expr` act: `neutral | shock | happy | sad | angry | worried | excited`, each firing a 0.30s elastic
  squash-and-stretch head bounce (`expr.ts`), best on a `face_closeup`/`reaction_closeup`.
- `crouch` act (`len`, `n` pulses) = Shift-sneak greeting; `badge` act (`! ? heart broken`) floats a
  billboarded sprite above the head — the Server Lore "Owner realises" beat.
- 3D accessories mount automatically off the skin id (`Mob.tsx`): `felint`/`explainer_maya` → half-rim
  spectacles, `server_owner` → gold crown with ruby. No per-shot flag needed.

## 6. Pipeline, verified on this clone

`npm run setup:assets` (manifest) → `new` → `tts` → `narration build --require-alignment` → `sound` →
`stage` → `typecheck && check` → Actions render (`render.yml`, chunked by `render-plan.mjs`).

Reproduced here: `build_skins.py` → `check_skin.mjs` = 16/16 OK and byte-identical to the committed PNGs
(the skin layer is deterministic); `npm run check` = OK; `npx tsc --noEmit` = clean; `new_short.py` for both
new topics wires shader/camera/captions/cast/acts correctly. `mc-validate` and the `mcq.py gate` cannot run
here — they need `mc-assets/manifest.json` from a local game jar — so voxel-set and camera numbers are
unverified in this environment, not failing.

## 7. Two real snags found while learning this commit

1. **Path case split: `Topics/` vs `topics/`.** Reference folders are `Topics/Explainer/reference/…`,
   `Topics/ServerLore/reference/…`, `Topics/InThisTown/reference/…` (capital T), while the playbooks are
   `topics/explainer/`, `topics/server-lore/`, `topics/in-this-town/` (lowercase). The playbooks link to
   `reference/tariffs-explained/`, `reference/napoleon/`, `reference/3am-mom/` relative to the lowercase
   folder, so every reference link in every playbook is dead. Confirmed in Git itself: `git ls-files` shows
   only `Topics/…`, so this is broken on case-sensitive checkouts (actions runners, Linux), not just here.
   It also means two case-colliding directories ship in one tree — a Windows/macOS checkout of this repo will
   keep only one of them.
2. **Three docs point at files that do not exist anywhere in the tree**: `docs/PICTURE-GATE.md` (linked from
   all three topic READMEs, together with a `pictureCheck: true` instruction nothing in the code reads),
   `docs/VIRAL-DIRECTION-MANUAL.md` (the manual is at `docs/retention/VIRAL-DIRECTION-MANUAL.md`; AGENTS.md
   links the correct path), and `scripts/check-story-film.mjs` (cited by `topics/server-lore/README.md` as
   the enforcement of "zero torso detachment").

Neither blocks a render, but both make the docs rate-limits that the tools cannot see, which is exactly the
kind of thing a keying agent trusts and then "fixes" in the wrong way.

## 8. Working cheat-sheet (what I actually need per new short)

1. `npm run new -- "<Title>" --topic <explainer|server-lore|in-this-town|story>` (topic is the identity).
2. Story: hook in the first 4s, 7-beat spine, 8–12 word sentences, story-locked subscribe line.
3. Shots in `anim/autokey.json`: `cam.shot` + `cam.subject` (`face:` / `two:`), `compose.see` for every
   subject, acts on the spoken word, `exit:` tags when a body changes place, buy cuts only up to `maxCuts`.
4. `npm run narration -- build <slug> --require-alignment` (≤ 0.43s gaps), `npm run sound -- build <slug>`,
   then `npm run stage -- <slug>`.
5. `npm run typecheck`, `npm run check`, `python3 scripts/mccheck/mcq.py gate <slug>/short` (0 FAIL), and a
   keyed still review; MP4s come from `render.yml`, never from this box.
