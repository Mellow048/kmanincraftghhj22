# Hook & Retention Blueprint (`HOOK-AND-RETENTION-GUIDE.md`)

> **Mandatory on ALL `frameworkVersion >= 3` projects (`in-this-town`, `explainer`, `server-lore`, `story-time`).** Preflight (`preflight.py`) hard-blocks slow hooks, >3.1s static camera holds, early problem-solving, chest-to-barrel swaps, stiff motionless shots, and creeper-cat logic errors.

---

## 1. The `0–3s` Slap-In Hook + Chain-of-Hooks Spine

- **Never waste Shot `01` on boring setup (*"Every single villager in town is a creeper."*).** Establish **WHERE we are + WHAT we're doing + THE WEIRD TWIST** all inside the first **`3.0–3.5 seconds`**:
  - **GOOD:** *"In this town we creepers live in a cave and deliver gunpowder door-to-door — then one day I heard a meow!"* (`0–1.7s` active gunpowder delivery -> `1.7–3.4s` sudden stop & shock meow at cave entrance!)
  - **GOOD (`explainer`):** *"Why did one loaf of bread double to twenty emeralds overnight?"* (`BREAD 10 -> 20` sign + shocked shopkeeper!)
  - **GOOD (`server-lore`):** *"This Minecraft kid broke the number one rule and [forbidden action]. And he did it all just to [clear emotional goal]."* (action already on Frame 0, goal in the same breath!)
- **Hook -> Hook -> Hook (NEVER Solve Early!):**
  - Do **NOT** solve the conflict in Shot 02–03 (`EARLY_SOLUTION` fails `preflight.py`!).
  - Chain open curiosity loops: **Weird Event -> Why Am I Even Doing This? -> Near-Discovery Lie -> Worse Trap / Crisis -> Emotional Climax -> Earned Payoff.**

---

**Reference floor (`2026-12-17`):** In `0–4s` show the weird rule/forbidden action AND personal stake/goal on screen. Then escalate: establish → repeat with visual variation (montage/faster/deeper) → unbreakable dead-end with held silence/body acting → reversal/setup-payoff → warm final frame + one story-locked CTA. Faces are vanilla skins: never draw cartoon expression overlays; act emotion with body, camera, props, lighting and cuts.

## 2. Retention Timing & Motion Rules

1. **Change Visual Framing Every `2–3s` (`MAX_BEAT_S = 3.0`):**
   - Any non-StoryTime shot running `> 3.15s` **MUST** split the cue OR add `sub_shots=[...]` (2+ distinct angles!).
   - **`narration.py` `--max-pause 0.28`:** Keep breathing breaks `<= 0.3s` across dialogue; reserve `wait 1.2` strictly for the single emotional reveal pause.
2. **Never Ship Stiff / Statue Shots (`STIFF_IDLE_SCENE`):**
   - Do NOT freeze actors across `1.4s+` shots with only a quick `"nod"`, `"twitch"`, or `"expr"` (`Mob.tsx` also adds subtle organic breathing, **never** excuse for motionless staging!).
   - Use continuous `walk_path` / `run_path`, animated `doors`/`chests`, physical item throws/slides (`slide_item_across`), or sustained `>= 20f` gestures (`talk`, `present`, `point`, `kneel`, `golemSmash`, `villagers_dance_joy`).
3. **Never Substitute Props or Break Vanilla Mob Logic:**
   - **Never use `item='barrel'` when narration says `chest`** (`BARREL_FOR_CHEST`; also scans `props`, `items`, `fxProps`, `blockProps` and `held`)! Use `chest_carry_slide("box", frm, to, ...)` (returns a visible `BlockPropSpec` for `raw["blockProps"]`), `open_chest_prop(...)` (`{"id": "box", "chest": True, ...}`) or `raw.chests`.
   - **Never float tiny 2D dust (`gunpowder`, `sugar`, `flint`) on armless mobs** (`creeper`, `pig`, `cat` — `ARMLESS_HELD_MYSTERY`); stage recognizable 3D crates/blocks or ground drops.
   - **Enforce Vanilla Creeper Terror (`CREEPER_CAT_LOGIC`):** Any `creeper` near an unhidden `cat` BEFORE an explicit trust/feeding moment MUST panic/retreat (`creeper_flee_cat`, `panicJump`, `shock`/`worried`) — never stand nodding calmly beside a cat!
4. **Never Interrupt Climax With Mid-Story Subscribe Prompts (`PREMATURE_CTA`):**
   - Save *"Subscribe"* / `endToast` strictly for the final 1–2 shots. Let sad music (`loop: false`) finish the emotional arc cleanly.


---

## 6. Custom Prop + Review Gates (`frameworkVersion >= 3`)

- **`fxProps` and `blockProps` are validated mechanically** (`preflight.py`, `check_props.mjs`, `autokey.py`):
  - `fxProps` items must be real `FX_ITEMS` (`pouch, pouch_half, megaphone, sandwich, bread, rod, torch, lantern, chisel, hammer, chalk, cap, coin`); held `fx:<name>` also allows `dried_ghast`. Unknown names fail instead of silently drawing coin art.
  - `blockProps.boxes[].tex` / `faces` must be staged `mc_fx_textures.KEYS`; every box needs `tex`/`faces`/`color`. Unknown textures fail instead of silently flat-colouring.
  - `blockProps.path[].f`, `f0`, `f1` accept `@word`/`mid`/`end` expressions and are resolved by `autokey.py`.
  - Use `templates/reusable/props.py` builders (`visible_bed`, `visible_chest`, `chest_carry_slide`, `visible_vase`, ...) for guaranteed-valid custom props.
- **Narration named things include `cat`/`kitten`/`vase`**; a camera locked on a person while the line names a thing fails (`MISSING_NAMED` / subject-focus check). A shot whose subject is the named animal itself is accepted.
- **Beds must be visible** (real wool/blockProp build, not `red_carpet`/`white_carpet`); `Stage.add_house_interior` now builds visible wool bed blocks and no barrel-as-chest.
- **`review.md` is mandatory** for fw3 (`ship_check.py`): card/premise, gate output, frames inspected, fixes made, kept WARNs, and the 4 self-review answers.
