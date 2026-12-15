# Sub-30 AA & Small-Model Quickstart (`templates/SUB30-QUICKSTART.md`)

> **You do NOT need to memorize 20 design docs.** Copy the prefabs below verbatim, run `npm run stage -- <CompId>`, and fix any reported line using the Fix-It table at the bottom. **NEVER run full Chromium renders locally** — dispatch renders to GitHub Actions after `npm run stage -- <CompId>` exits `0`.

---

## 1. The 5-Step Build Loop (Zero Guesswork)

```bash
npm run new -- "In This Town..." --topic in-this-town    # or explainer | server-lore | story-time
# 1. Edit projects/<slug>/narration.md  (<=16 words on [01], 2-3.5s beats, natural conversational speech)
# 2. Edit projects/<slug>/sets/build_sets.py        (import build_town_porch_and_doors / build_organic_village / build_house_interior)
# 3. Edit projects/<slug>/anim/build_autokey.py     (import front_dialogue_pair / door_kick_open / prop_on_table / flashback_distinct_kid)
npm run tts -- <slug> && npm run narration -- build <slug> --require-alignment
npm run sound -- build <slug>
npm run stage -- <CompId>   # Runs preflight + voxel staging + gate.py -> MUST exit 0 (0 FAIL)!
```

---

## 2. Never-Fail Rules (What `preflight.py` + `gate.py` Hard-Block)

1. **Front-Facing Shot `01` & No Back-Shot Spam:**
   - Shot `01` MUST face the character (`three_quarter`, `two_shot`, `hero`, `low_angle`) — **NEVER** `over_shoulder`, `follow_rear`, or `pov` on `[01]`.
   - Keep `over_shoulder` / `follow_rear` shots **`<= 20%`** of the film and **never 2 in a row**.
   - Use **`front_dialogue_pair(id_a, pos_a, id_b, pos_b, speaker=id_a)`** for two-person conversations so neither character ever turns their back to the lens.
2. **Never Reuse Cast Skins or Have `hero` Act Out Another Kid:**
   - Every character in `cast` MUST have a unique skin/variant (`build_cast({...})` from `prefabs.py`).
   - When narration introduces *"the last kid"*, *"another kid"*, or *"a stranger"*, use **`flashback_distinct_kid("other-kid", ...)`** with **`"other-kid": "kid_stranger"`** (or `"kid_blue"`, `"kid_friend"`). Never show `hero` hugging/walking to represent a different kid!
3. **Zero Empty-Grass Doors & Zero Invisible Props ("Show, Don't Tell"):**
   - Any *"kicked / opened / slammed / closed door"* line MUST have a staged house door (`door="open"`) AND **`raw["doors"]`** (use **`door_kick_open(...)`** or **`door_open_peek(...)`**).
   - Any concrete noun (**bread, stray dog, school bag, lantern, torch, sword, poppy, book, fish, apple, bed**) MUST physically exist in that shot (`prop_on_table(...)`, `town_torch_rescue(...)`, `cast={"stray-dog": "stray_dog"}`, `props=[...]`, or set blocks).
4. **Never Trap Cameras in Brick Walls or Chop Characters on the Edge:**
   - Keep buildings at `z <= 3`, walk lane at `z = 4..7`, and cameras clear at `z >= 8` (already guaranteed by `build_town_porch_and_doors`, `build_organic_village`, `build_house_interior`, `build_storytime_bedroom`).
   - Avoid tight `close` / `ecu` on two spaced actors (`use subject="two:a,b", shot="two_shot"` or `shot="three_quarter"`).

---

## 3. Copy-Paste Minimal Starter (`v3`)

```python
from prefabs import (
    build_cast, build_town_porch_and_doors, front_dialogue_pair,
    door_kick_open, prop_on_table, flashback_distinct_kid, town_torch_rescue,
)

# In build_sets.py:
st, spots = build_town_porch_and_doors(sky="night")
Stage.write_variant(sets_dir, "town", st.build_voxel("town"), backdrop_seed=19)

# In build_autokey.py:
cast = build_cast({
    "hero": "itt_hero",
    "girl": "itt_girl",
    "other-kid": "kid_stranger",   # Distinct skin for flashback kid!
    "stray-dog": "stray_dog",      # Real wolf mob whenever narration mentions a dog!
    "golem": "iron_golem",
})

# Shot 01 (Front 3/4 dialogue, NEVER rear):
d = front_dialogue_pair("hero", spots["street_mid"], "girl", [4.2, 0.0, 4.8], speaker="hero")
sb.add_shot("01", set_name="town", **d)

# Kick an actual front door open:
dk = door_kick_open(spots["door_at"], spots["door_front"])
sb.add_shot("02", set_name="town", subject="hero", shot="three_quarter",
            figs={"hero": {"at": spots["door_front"], "facing": dk["facing"], "look": spots["door_at"]}},
            acts={"hero": dk["acts"]}, raw={"doors": [dk["door"]]})

# Bread + School Bag visible on porch/table + Stray Dog present:
bag = prop_on_table("school-bag", "bundle", spots["porch_rail"], actor_id="hero")
loaf = prop_on_table("stolen-bread", "bread", spots["table_top"])
sb.add_shot("03", set_name="town", subject={"targets": ["hero", "stray-dog"], "pad": 1.6}, shot="wide",
            figs={"hero": {"at": spots["table_front"], "facing": 20}, "stray-dog": {"at": [13.5, 0.0, 2.2], "facing": -35}},
            acts=bag["acts"], props=bag["props"] + loaf["props"], raw={"items": bag["items"] + loaf["items"]})
```

---

## 4. Instant Error-to-Fix Lookup

| Gate / Preflight Error | Exact 1-Line Fix |
|---|---|
| `HOOK_BACK_TO_CAMERA` | Change Shot `01` preset to `three_quarter`, `two_shot`, or `hero`, and set actor `facing` near `0` (facing `+Z`). |
| `BACK_SHOT_SPAM` / `BACK_SHOT_STREAK` | Swap excess `over_shoulder` / `follow_rear` shots to `three_quarter`, `two_shot`, `low_angle`, or `front_dialogue_pair(...)`. |
| `BACK_TO_CAMERA` | Rotate `facing` toward `+Z` (`0` = camera, `-55`..`+55`) using `face_yaw(actor_pos, partner_pos)` or `front_dialogue_pair(...)`. |
| `DUPLICATE_CAST_SKIN` | Assign a unique preset per actor from `CAST_PRESETS` (`itt_hero`, `itt_girl`, `kid_stranger`, `kid_blue`, `kid_friend`, `villager_desert`..). |
| `HERO_PLAYS_OTHER_KID` | Add `"other-kid": "kid_stranger"` to `cast` and stage the shot with `flashback_distinct_kid(...)` instead of showing `hero`. |
| `DOOR_MISMATCH` | Use `door="open"` in `Stage.add_house(...)` (or `build_town_porch_and_doors`) + `door_kick_open(...)` / `door_open_peek(...)`. |
| `MISSING_NARRATED_PROP` | Add the missing item (`prop_on_table(...)`, `props=[...]`, `town_torch_rescue(...)`) or mob (`"stray-dog": "stray_dog"`). |
| `WALL` / `CAM_RAY_BLOCKED` | Move actors/props to `z = 1..6`, keep walls at `z <= 3`, or move to clear `build_town_porch_and_doors` spots. |
| `EMPTY_FRAME` / `SUBJECT_CUTOFF` | Use `subject="two:a,b"` or `subject={"targets": [...], "pad": 1.6}` with `shot="wide"` or `shot="three_quarter"`. |
| `HEAD_CUT` | Widen framing (`size="medium"` / `"three_quarter"`), check `face:` only for tight solo closeups, or tag `exit:<id>@f0-f1` if walking off. |
