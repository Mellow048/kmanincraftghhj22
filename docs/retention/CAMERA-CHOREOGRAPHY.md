# Constant-Motion Narration-Locked Camera (Zack D Style)

Core rule: **The camera never stops moving, never lags behind the narrator, and always fills frame above captions (`y 0.08..0.72`) with the exact noun or action spoken right now.**

## 1. Lock Every Beat to Words (`~0.8–1.5 s` / 2–4 Words)
- **Camera leads, never lags:** Start drifting or pushing toward the next subject slightly *before* the chunk finishes so you arrive **on or before** the key `@word`. Never reveal an object *after* the narrator says it.
- **One subject, literal visuals:** Show what the words name (`red door`, `golden apple`, `smoking arm`, `brewing stand`), large and readable. Zero generic B-roll.
- **Multi-beat takes (`moves` in `autokey.json`):** Inside one shot, chain 2–3 moves using `"moves"` + per-segment `"aim"` / `"pos2"` / `"fov2"` / `"move": "whip"` (adds directional blur) so angle, height, or target changes on every beat.
- **Zero locked-off frames:** Even during holds/reactions, keep a subtle `push`, `orbit`, `arc`, `crane`, or `handheld` breath moving.

## 2. Size Ladder, Angles & Continuity
- **Vary every beat:** Never repeat the same shot size + angle + move 3 times in a row. Progress **Wide** (orient) -> **Medium** (interact) -> **Close / ECU** (payoff `@word`). End tight on the payoff, never on a distant wrap-up.
- **Angle language:** High angle = actions/tabletops (`canted` or `crane` drop); Eye level = reactions/dialogue; Low floor-level = flashbacks/childhood perspective; **Over-the-shoulder** = watching hands work; **First-person `pov`** (`pov` + `attack`/`reach` arm) = whenever someone reaches, grabs, or spots something.
- **Chain moves across cuts:** Push-in on face -> `whip` into POV or new room; grab door handle -> push *through* the opening doorway into the next shot.

## 3. Physical Contact, Real FX & Word-Synced SFX
- **Close reach (`<= 0.75 m`):** Never trigger `knock`, `reach`, or `press` from `1.5–2 m` away (looks like waving at air). Step the character right up to the target face (`<= 0.75 m`) and cut tight or use `pov` on the contact.
- **Hinged doors (`doors`):** Use `doors` specs for knocks (`hits` wobble) and opening/slamming (`open` keys) instead of static block pops.
- **Real smoke (`steams` + `beams`):** Never use `bursts` (falling cubes) for smoke or burning — use rising `steams` (`big_smoke` wisps) inside `beams` light shafts.
- **Sound (`sound.json`):** Lock SFX directly to `"word"` (`cue` + `word`) for every knock, handle grab, creak, smoke sizzle, slam, and chime (`>= 40 sfx/min`, no >2.5 s gaps, plus ambient `beds`). Keep `compose.see` + `mcq.py gate` at `0 FAIL` before cloud rendering.
