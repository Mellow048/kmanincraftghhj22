# Engaging Minecraft Shorts — Camera Choreography & Retention Rules (Zack D Style)

> Framework contract for **Engaging Minecraft Shorts**: **The narrator is the baseline. The camera flies smoothly in one continuous 3D take (`0–1 cut max`) to show the EXACT subject being spoken right now — never teleporting between unrelated cuts, never locking off, never bending human arms backward.**

## 1. The 4-Second "Why You're Here + Welcome" Hook (20k-Hit DNA)
- **No mystery stalling:** In `0.0s–4.0s`, explain *who I am*, *who this town is*, and *the impossible vanilla Minecraft rule breaking our life* (e.g., *"In this town, nobody is allowed to touch me. Everyone else here is a Zombified Piglin."*).
- **By `8–10s`:** Ground the family/origin (*mum, dad, found me as a baby*) so the viewer cares before the gags escalate.
- **Narrator = Baseline:** Never mention *kids*, *mayor*, *table*, *snowball*, or *brewing stand* while the camera hides them behind a villager's back or shows an empty street. Put the named entity on screen **before or ON `@word`** via `"compose": {"see": [...]}`.

## 2. Continuous Camera Flight (ZERO Teleports, ZERO Cast Popping, ZERO Scene Reuse)
- **BAN Point-A-to-Point-B teleports:** Do NOT cut at every 2-second line! Set `"continuous": true, "maxCuts": 1` in `autokey.json`.
- **BAN disabling/enabling/popping characters (`CAST_POP` FAIL):** NEVER vanish (`disable`) an actor in one shot and pop them back (`enable`) two shots later on the same set without a `cut`! Keep recurring cast in `"world"` or smoothly move actors offscreen before removing them (`gate.py` enforces `FAIL CAST_POP`).
- **BAN lazy scene/spot reuse (`SCENE_REUSE` FAIL):** Stage each new beat in a genuinely **distinct spatial zone** of the set (e.g., Nether Shore -> House -> School -> Street -> Vault -> Cobblestone Pillar -> Forge -> Courtyard). Never bounce back and forth to the same camera corridor for unrelated beats (`gate.py` enforces `FAIL SCENE_REUSE`).
- **Chain every beat (`from: "prev"`):** Start Shot `k+1` at the exact `(pos, look, fov)` where Shot `k` ended. Use `"move": "fly"` (with `"pos2"`, `"aim"`, `"fov2"`, optional `"lift"` arc) so the audience physically *watches* the camera swoop over roofs/bridges from one beat to the next!
- **Persistent `"world"` cast:** Put shared street/town actors & props in `autokey.json`'s `"world"` per set so nothing pops in/out of existence during continuous camera flights.
- **1 Cut Max (`cut: true`):** Reserve cuts strictly for true time/set jumps (e.g., Baby Basket flashback -> Present or Overworld/Nether transition). `gate.py` enforces `FAIL CAM_TELEPORT`, `FAIL EXCESS_CUTS`, `FAIL CAST_POP`, and `FAIL SCENE_REUSE` on continuous shorts.
- **Zero locked-off frames:** Even during holds/reactions, chain `push`, `orbit`, `arc`, `crane`, `drop`, or `fly`. Compose subjects above the lower caption bar (`y 0.08..0.72`).

## 3. Natural Anatomy, Full-Body Acting & Real FX (Ban Stiff/Broken Poses)
- **BAN backward pointing/reaching (`BACKWARD_ARM` FAIL):** Humans cannot rotate shoulders 180° behind their backs. Always turn `facing` toward the target before `point`, `reach`, `knock`, `press`, or `mine`. (`acts.ts` also clamps `aimReach` anatomically; `gate.py` FAILs any target behind facing.)
- **BAN stiff "lift-arm-only" acting:** Pair every reach/tap with head aim (`look`), body reaction (`walk`, `panicJump`, `doubleTake`, `headShake`, `crouchRun`, `fallBack`, `swordUp`), close physical distance (`<= 0.75 m`), and live 3D props (`items` flight arcs, `mines` cracks + block breaks, `doors` hinges, rising `steams` + `beams` light shafts).

## 4. Audio Pace & TTS Delay Ban (`<= 0.43s`)
- **BAN 0.8s–1.0s Edge-TTS delays:** Run `scripts/narration.py build <slug> --require-alignment` (enforces `--max-pause 0.43` -> `~0.41–0.46s` max sentence pauses, `--gap 0.10` between clips). Reserve explicit `# clip ... wait 0.25..0.35` strictly for earned twist/punchline breaths.
- **Word-locked `sound.json`:** Trigger dense SFX on spoken `"word"` cues (`>= 40/min`, no >2.5s dead gaps) + ambient `beds`, verified at `0` buried SFX in `sound.py` and `0 FAIL` in `mcq.py gate`.
