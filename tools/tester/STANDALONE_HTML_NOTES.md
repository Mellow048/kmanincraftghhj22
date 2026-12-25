# Standalone Tester HTML — read this before building one

Same folder as `tools/tester/tester.html`.

## Build the standalone copy

```bash
npm run tester -- <slug> --copy --raw --build-only
# writes gitignored tools/tester/tester-<slug>.html
```

Keep `tools/tester/tester.html` clean/untouched; never bake a project or PNGs into the master.

## #1 reason it "didn't work — showing the default scene"

The standalone copy calls `importSet(preFiles, true)` after `demo()`. If **anything** in
`normalize()` / `commit()` throws, the startup catch calls `fail(e)` — a 3.8 s toast plus
`#err` text — and the already-rendered default demo stays on screen. It looks like the
preload silently did nothing.

Most common cause: an autokey frame expression that the tester's `resolveExpr()` cannot parse.

`scripts/mcshort/autokey.py` supports expressions such as `@We#2` (2nd occurrence) and
`@word + 4` (spaces), but `tools/tester/tester.html`'s `resolveExpr()` only accepts:

```js
/^(end|mid|@[\w'\-]+)([+-]\d+)?$/i
```

Any unsupported token throws during `normalize()` for example:

```text
Error: 26.hero[3].f: invalid frame (@We#2)
```

Payload JSON parsing and "34 shots / 7 sets embedded" checks do **not** catch this. Scan every
frame-like string in `anim/autokey.json` against the tester regex before opening:

```bash
python3 - <<'PY'
import json, re, sys
p = sys.argv[1] if len(sys.argv) > 1 else (
    "projects/<slug>/anim/autokey.json"
)
d = json.load(open(p))
bad = set()
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("f", "f0", "f1", "from", "pop", "open", "start", "end") and isinstance(v, str):
                if not re.match(r"^(end|mid|@[\w'\-]+)([+-]\d+)?$", v.strip(), re.I):
                    bad.add((k, v))
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
walk(d)
print("BAD FRAME EXPRESSIONS:", sorted(bad) if bad else "none")
sys.exit(1 if bad else 0)
PY
```

## Fast fix when the scanner reports something

Preferred (keeps the master clean and future rebuilds working):

1. Convert the unsupported expression in the project's autokey source (and in
   `anim/autokey.json`) to a **numeric shot-local frame**.
   For `@word#N`, find the Nth matching word for that shot in `audio/words.json` and compute:
   `round((word_seconds - shot_start_frame / 30) * 30)`.
   For `@word + N`, just remove the spaces (`@word+N`) or convert to a number.
2. Re-run:
   ```bash
   npm run tester -- <slug> --copy --raw --build-only
   ```
3. Re-run the scanner against the regenerated embedded payload if needed, and confirm the
   copy's `<title>` / preload payload has the expected file list.

If you cannot change the source expression, patch the generated `tester-<slug>.html` resolver
directly (only the gitignored copy, never the master): support optional `#N` occurrence and
spaces around `+`/`-` in `resolveExpr()`. Remember a later rebuild will overwrite that patch.

## Known-good reference

`tools/tester/tester-the-player-who-sold-everything-for-a-zombie.html` has the newer
`resolveExpr()` that handles spaces around `+`/`-`. It still does not handle `@word#N`, so scan
for `#` expressions regardless.

## Other things that can throw in preload

- Shot/actor `at`, `rot`, `pos`, `look`, `aim`, `up`, `scale`, `facing`, `squash`, `fov` must be
  valid finite numbers / 3-number arrays (`look` may be a string on actors).
- `fadeBlack` / `eyelids` must be `[frame, value]` pairs where both resolve finite.
- Height/scale/tilt/frames must be finite; `init`/`end` frame integers.
- If the default scene still appears, check the transient toast / `#err` text or console error
  first — it names the exact shot and field (`Shot <id> → <name>[i].<field>: ...`).

## Master `tools/tester/tester.html` Features (2026-12-25)

- **Fullscreen / maximize fix:** `body.max` uses `grid-template-rows: minmax(0, 1fr) 158px;` so the 3D viewport fills the screen above the timeline instead of collapsing to `0px`.
- **Shading parity with `tester-the-player-who-sold-everything-for-a-zombie.html`:** `ACESFilmicToneMapping`, `PCFSoftShadowMap` (`2048×2048`), dynamic `_MC_SKY` + `_MC_SHADER_RIG` (`server-shaders` default: warm key `#ffdfbb` / `2.45`, lavender bounce `#b7a1c6` / `1.35`, cool sky `#e1ecff`), plus up to 12 warm `#ffd9a0` lantern/torch/campfire/furnace `PointLight`s.
- **Vanilla Minecraft NameTags:** renders `_makeNameTagSprite()` (white pixel text on translucent black bar above heads) from `tag` acts and `cast[id]["tag"]`, matching `src/minecraft/NameTag.tsx`.
- **Hand items & auto-sync:** `r.props` array entries containing `{heldBy, item}` auto-merge into `held[who]`; rig-proportional scales (`iron_golem: 1.18`, `humanoid: 0.88`, `villager/illager: 0.72`, `quadruped/cat: 0.68`, fallback `0.88`) with golem fist forward offset (`-4.4`). Script API: `api.hold(id, item, f = 0, to = null)`.
- **Bone-locked accessories:** mirrors `src/minecraft/mobs/accessories.ts` (`_slotAnchor` / `_buildWearMesh` / `_attachWear`) directly onto `mc.parts` for 13 built-in 3D kinds + custom Minecraft items across 9 slots. `scripts/tester.py` automatically embeds `cast[*].wear[*].item` PNGs into standalone copies. Script API: `api.wear(id, specOrList)`.
- **Signs, 9:16 width fit, 3/4 two-shots & anti-clipping:** `fx.texts` honors `tx.size` (with clean transparent Minecraft sign ink — no dark HUD bezel) and `fx.blockProps` honors `bx.tex` from `window.__PRELOADED_PROJECT__.textures`. `cameraState` fits horizontal width (`hfov` + `spanEff`, defaulting `span = 2.0` near signs), biases opposing `two:`/`group:` shots onto a 3/4 diagonal instead of flat side profiles, and nudges the camera out of solid voxel blocks.
