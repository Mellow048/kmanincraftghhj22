# Reusable Templates & Prefabs Guide (`templates/RECIPES.md`)

> **Stop hand-building skins, straight ruler towns, chest jumps, crowd dances, or `DeskComputer` math from scratch.** Read [**AGENTS.md**](../AGENTS.md) first, then import battle-tested presets from [`prefabs.py`](../scripts/prefabs.py) (re-exporting [`templates/reusable/`](reusable/__init__.py))!

---

## 1. Verified Skins & Mobs (`cast_preset` / `build_cast`)

Zero guessing of mojibake texture keys or vanilla lore violations:

```python
from prefabs import build_cast, cast_preset

cast = build_cast({
    "kid": "vampire_kid",       # Pale uneven vampire villager kid (use makeupTints / sunHats / bat!)
    "mum": "vampire_mom",       # Pale vampire villager mom (cleric robe)
    "bat": "bat",               # Flying bat form
    "other-kid": "kid_stranger",# Distinct kid skin for flashbacks (also kid_blue, kid_friend, kid_bully!)
    "stray-dog": "stray_dog",   # Wolf/dog mob whenever narration mentions a stray dog
    "elder": "elder_hiss",      # Bearded wise Creeper elder (`beard=True`)
    "cat": "cat_red",           # Red tabby cat (also cat_tabby, cat_black, cat_calico, cat_siamese, cat_white)
    "eld2": "villager_desert",  # Distinct biome villagers (`villager_taiga`, `_savanna`, `_snow`, `_swamp`, `_blacksmith`)
    "golem": "iron_golem",      # Also golem_crack_low / golem_crack_med / golem_crack_high
    "trader": "wandering_trader",
    "llama": "trader_llama",
    "paul": "explainer_paul",   # Explainer (`explainer_mod`, `explainer_builder`, `explainer_sam`, `explainer_maya`)
    "owner": "server_owner",    # ServerLore (`server_hero`, `server_friend_a`..`c`, `server_griefer`)
    "hero": ("story_creator", {"skin": "wide/mrbeast"}),  # Override skin cleanly!
})
```

---

## 2. Organic Worlds & Interiors (`Stage` Kits)

Every set keeps `z >= 8` clear for cameras and calls `add_interior_subfloor(...)` inside buildings:

```python
from prefabs import (
    build_town_porch_and_doors, # Hero cottage w/ carved door + porch rail table + neighbor brick post door + square lantern
    build_organic_village,      # Curving dirt/cobble street, central well, staggered Z cottages, optional mud_pen=True
    build_house_interior,       # Bedroom + dining kitchen table w/ stove & plates + automatic interior subfloor!
    build_cavern_village,       # Vaulted terraced cave + waterfall + lavafall + glowing ore veins + homes
    build_storytime_bedroom,    # 16:9 bedroom w/ gaming desk + window trees + bookshelf
    build_smp_spawn_plaza,      # Bright cobblestone crossroads + staggered cottages + cabin down the trail
)

st, spots = build_organic_village(mud_pen=True)
Stage.write_variant(sets_dir, "town", st.build_voxel("town"), backdrop_seed=19)
```

---

## 3. Ready-Made Motion & Acting (`walk`, `run`, `jump`, `chest`, `dance`)

| Situation | 1-Liner Helper | Why It Passes Every Gate |
|---|---|---|
| **Interactive 3D Chest** | `open_chest_prop("box", [x, y, z], open_at=4)` | Schema-valid 3D chest prop (`chest=True`) — **NEVER swap a chest for `barrel`!** |
| **Carried / Dropped / Tilted 3D Chest** | `raw={"chests": [{"at": [x,y,z], "pos": [...], "rot": [...], "open": [[0,0],[8,1]]}]}` | Real animated Minecraft `Chest.tsx` model — **NEVER** use `chest_carry_slide` (exploded UV sheet!) and **NEVER** swap a chest for `barrel`! |
| **Visible Block Props (22)** | `visible_bed`, `visible_chest`, `visible_vase`, `visible_letter`, `visible_basket`, `visible_key`, `visible_ring`, `visible_rope`, `visible_ladder`, `visible_mirror`, `visible_clock`, `visible_map`, `visible_paper_bird`, `visible_rose_bush`, `visible_alarm_clock`, `visible_bucket`, `visible_paintbrush`, `visible_frame`, `visible_cake`, `visible_lamp`, `visible_plate`, `visible_swing` | Exact renderer-verified `BlockPropSpec` builders using staged `mc_fx_textures.KEYS`; fake carpet beds / invisible block entities are rejected |
| **Creeper Fleeing a Cat** | `fig, acts = creeper_flee_cat(cr_pos, cat_pos)` | Authentic vanilla `panicJump` + `shock` + sprint retreat away from unhidden cat! |
| **Front Two-Shot Dialogue** | `d = front_dialogue_pair("hero", p1, "girl", p2)` | Guaranteed camera-friendly 3/4 dialogue (`two_shot`, **never back-of-head**!) |
| **Kick Door Open (No Air)** | `d = door_kick_open(door_at, actor_pos)` | Pairs `raw["doors"]` swing with `kick` + `reach` acts (blocks `DOOR_MISMATCH`) |
| **Prop on Table / Porch** | `p = prop_on_table("loaf", "bread", table_top)` | Places visible `bread`/`bundle`/`book`/`poppy` + item drop (blocks `MISSING_NARRATED_PROP`) |
| **Flashback Other Kid** | `fb = flashback_distinct_kid("other-kid", [p0, p1])` | Distinct kid character for *"the last kid"* flashbacks (blocks `HERO_PLAYS_OTHER_KID`) |
| **Torch / Lantern Rescue** | `tr = town_torch_rescue("girl", [p0, p1])` | Sprint rescue holding glowing `redstone_torch` / `lantern` (`heldBy` + `present`) |
| **Walk / Run cleanly** | `walk_path([pos0, pos1], speed=0.075)` / `run_path(...)` | Auto-computes heading `facing` along path (never left at `0` sideways!) |
| **Vault / Leap arc** | `jump_arc(frm, to, peak_h=1.25, f0=0, f1=22)` | Smooth 5-point parabolic `keys` with airborne lift |
| **Jump into Open Chest** | `c = chest_open_jump(chest_at, start, land)` | Opens `raw["chests"]` lid AND climbs OUTSIDE `±0.55m` wood rim (**zero `CHEST_PHASE`!**) |
| **Knock & Open Door** | `d = door_open_peek(door_at, actor_pos)` | Pairs `raw["doors"]` swing with `knock` + `reach` + `doubleTake` acts (never neon-yellow `peek`!) |
| **Joyful Villager Dance** | `figs, acts = villagers_dance_joy(actors)` | Staggered `bounce`, `armsUp`, `wave`, `expr="happy"` (**skips `crouch` on Golems**) |
| **Crowd Gasp & Scatter** | `figs, acts = crowd_gasp_and_scatter(actors, threat)` | Faces threat, `panicJump` + `shock`, then sprints clear |
| **Golem Fight & Bat Heal** | `g = golem_defend_and_heal(g_pos, e_pos, helper_id="bat", helper_from=...)` | Real `golemSmash` + `hurtFlash` + flying bat tossing `iron_ingot` + heal burst |
| **Slide Plate / Food** | `slide_item_across("cooked_cod", p0, p1, f=10)` | Physical item travel (fixes `STATIC_PROP_MISMATCH`) |
| **Bedroom Computer** | `dc = desk_computer_play(desk_top, actor_pos)` | Safe neutral screen (`Minecraft 1.21`, no Kai leak!) + `tap` + `click` |
| **StoryTime Media Card** | `storytime_media_overlay("clip.mp4", kind="video", ...)` | Auto-clamped top corner clearance + `durationSec` loop safety |
