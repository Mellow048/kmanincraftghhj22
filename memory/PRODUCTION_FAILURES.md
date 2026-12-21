# Production Failures (Never Repeat These!)

Real bugs and direction mistakes caught in rendered MP4s — read before animating or approving any shot:

1. **Floating wolf ear dots (`src/minecraft/mobs/models.ts`):** `ear_r`/`ear_l` had double offset (`at: [-2,-5,0]` + `o: [-3,-5,0]`), floating ears 5 px above the wolf's head. **FIXED** (`at: [0,0,0]`). Always inspect mob faces/ears on smoke sheets.
2. **Exploded / fake carried chest (`chest_carry_slide`):** `blockProps` maps flat UVs per face, NOT entity atlases (`entity/chest/normal` exploded!), and plain brown cubes looked nothing like the cave chest. **FIXED:** use real animated `raw.chests` (`ChestSpec`: `pos`, `rot`, `open`, `scale`) in `src/minecraft/Chest.tsx` so the exact same Minecraft wooden chest is opened, carried, dropped, and tilted to pour bones!
3. **Solid yellow glow glitch (`peek` act):** `peek` in `src/minecraft/mobs/itw2.ts` turns the entire mob neon yellow (`#ffd35a`). **BAN** `peek` for stealth hiding — use `duck`, `crouch`, `doubleTake`, or real motion behind cover!
4. **Narration says action, actor stands still:**
   - *"tripped"* standing upright -> use real `trip` act (stumbles forward flat face-down) + dropped tumbling real chest + spilled bones!
   - *"ducked behind the tree"* standing exposed -> use real `duck` act (`-0.54m` low crouch) actually hidden behind trunk/bushes!
   - *"hopped back down"* teleporting -> animate ballistic arc `y: 5.0 → 0.0`!
   - *"poured out a whole pile"* standing still -> tilt real `Chest` `rot` ~85° + shower 8–10 tossing `bone` items!
5. **Lazy wide shots instead of POV:** When narration announces a discovery (`"Nothing."`) or lists 3 things (`"the chain, the hungry dog, and the crowd ignoring it"`), **use `raw.pov` with rapid distinct cuts** — never one flat wide shot!
6. **Boring "staring at fire" party:** Always decorate parties (colorful inlaid wool dance floor, overhead bunting, hanging string lanterns, real `cake` feast table, confetti `bursts`, `♪/♫` `worldMarks`, varied facing directions & dance acts!).
7. **Abrupt / unexplained endings:** Never slap on an unexplained gag (like a golem stuck in a tree for no reason) or cut off abruptly right after a reveal — give the emotional payoff a warm breathing beat.
8. **Humanoid `crouch` false ban (`safecraft.py` / `preflight.py`):** Previously forbade `crouch` on skeletons. **FIXED** — allowed on all humanoid rigs.
9. **Rigid `fallBack` on villagers:** `fallBack` only lays down humanoids cleanly — use `bed` act (`f: -10, ein: 0`) for villagers lying flat asleep!
10. **Token bloat from 60+ overlapping `.md` files:** Replaced competing `docs/` guides with `AGENTS.md` + 6 concise `standards/` files + `references/` + `memory/`.
11. **Double-applied `duck`/`trip` in `src/minecraft/mobs/acts.ts`:** Defining `duck` and `trip` in both pass 1 and pass 2 doubled `body(-0.54)` / `body(-0.56)` to `-1.08m` / `-1.12m`, submerging the skeleton underground. **FIXED:** single-pass only in pass 2, using `squat(1.02 * w, w)` for `duck` so feet stay planted on `y=0`, and `body(-0.38 * drop + slam, 1.32 * drop, ...)` for `trip`.
12. **Staged `direction.json` has no `actors` dict; `exit:group:a,b@x-y` tags break the exit-tag int parser; CI `SEE_BLOCKED`/`HEAD_CUT` run at gate step 3 — verify with `gate.py --step 3` before dispatch. CI smoke takes ~50 min at 0.5 scale; do not cancel near completion.**
