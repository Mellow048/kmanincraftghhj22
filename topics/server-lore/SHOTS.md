# Server Lore Directing & Camera Playbook (`SHOTS.md`)

> Built on `ShotBuilder("server-lore")` (`scripts/safecraft.py`) + `Stage` (`templates/reusable/`) + `cam_director.py` (`cameraStyle: "server-lore"`, `shader: "server-shaders"`). Primary reference: **`He Kept Digging STRAIGHT DOWN..`** (`REFERENCE-SCRIPTS.md`). Structure and craft only — never copy plot/lines/names.

## Reference shot grammar
1. **Frame 0 = forbidden action in progress.** Pickaxe hits dirt/blocks fly, tower rises, player already mid-habit. No logo, no establishing pan, no talking-head setup. Subjects large and readable (`three_quarter`/`medium`); nametags and `chatHud` give instant SMP context.
2. **Scale & depth change:** vertical shaft/cavern/tower cross-sections, high angles looking down, close tool shots — show how deep/high/far the goal is with real set layers (surface → stone → deepslate → lava → bedrock). Match narration's named place/object on every cue (`subject` on the object/place, not locked on a face).
3. **Repeated failure montage:** 3–4 quick beats with the same visual rhythm but different depth/light/angle (lava brighter/deeper, fall faster, blocks scatter). Each try has a clear physical consequence (fall, poof, respawn at surface); never reuse identical framing.
4. **Ritual beat:** nighttime message/phone-call spot (warm glow, same staged place each time, e.g. sitting on a block with chatHud/phone). Earliest version shows hope (reporting progress); later empty-handed version lands harder. Keep camera/tag continuity so it reads as a routine.
5. **Dead end + quiet:** tool hits the unbreakable block (bedrock/barrier) with a dead clank; hold 1.5–2.5s on body acting — lowering the tool, sitting, looking down, no message sent. No music/FX clutter; the silence is the beat.
6. **Reversal:** the other character joins (new skin + nametag appears), does the exact same forbidden action, breaks through/lands right beside the hero. Cut: close on hero looking up → wide of both in the lit space → warm physical gesture (reach/hand on shoulder/held lantern).
7. **Payoff + CTA:** final frame clean and warm, both characters together; one story-locked `endToast` CTA line only in the final 1–2 cues. No mid-story subscribe prompt.

## Motion & camera rules
- **No stiff shots:** every shot has deliberate body acting (walk, run, mine, place, jump, fall, point, present, sit, headDrop, reach, wave) and/or camera movement; use `walk_path`/`run_path` for travel, `sub_shots` to cut on `@word` when a cue has two beats. Never leave actors as statues.
- **Every spoken noun/verb is on screen at or before `@word`:** pickaxe, lava, message/chat, bedrock, parent character, tower/shaft. Animate real state changes (props, held items, block breaks/particles, falls, doors/chests) rather than only `expr`/`badge`.
- **Camera:** rock-steady level framing (`roll=0`); change framing every 2–3s; contrast scale (wide/high for depth, tight closeup for tool/face reaction); save the strongest new angle for the discovery/reversal.
- **Faces stay vanilla:** no painted expression overlays. `expr` acts are gate labels only; emotion comes from body/head acting, distance, eyelines, held props, particles, lighting and cuts.
- **Sets:** distinct variants for surface / deep layers / night ritual / payoff (never one flat plaza for all beats). Build real depth/height and keep actors on valid standing spots (`anchor`/`prev`), feet solid, no clipping.
- **Zero narration-video mismatch:** inspect every smoke sheet against `narration.md` and fix before render. If a frame doesn't show the word, restage it.
