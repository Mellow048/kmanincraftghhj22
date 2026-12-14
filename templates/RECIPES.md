# Reusable Templates & Prefabs Guide (`templates/RECIPES.md`)

> **Stop hand-building skins, straight ruler towns, chest jumps, crowd dances, or `DeskComputer` math from scratch.** Import battle-tested presets from [`prefabs.py`](../scripts/prefabs.py) (re-exporting [`templates/reusable/`](reusable/__init__.py)) — already available in every project's `build_sets.py` & `build_autokey.py`!

---

## 1. Verified Skins & Mobs (`cast_preset` / `build_cast`)

Zero guessing of mojibake texture keys or vanilla lore violations:

```python
from prefabs import build_cast, cast_preset

cast = build_cast({
    "kid": "vampire_kid",       # Pale uneven vampire villager kid (use makeupTints / sunHats / bat!)
    "mum": "vampire_mom",       # Pale vampire villager mom (cleric robe)
    "bat": "bat",               # Flying bat form
    "elder": "elder_hiss",      # Bearded wise Creeper elder (`beard=True`)
    "cat": "cat_red",           # Red tabby cat (also cat_tabby, cat_black, cat_calico, cat_siamese, cat_white)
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
    build_organic_village,    # Curving dirt/cobble street, central well, staggered Z cottages, optional mud_pen=True
    build_house_interior,     # Bedroom + dining kitchen table w/ stove & plates + automatic interior subfloor!
    build_cavern_village,     # Vaulted terraced cave + waterfall + lavafall + glowing ore veins + homes
    build_storytime_bedroom,  # 16:9 bedroom w/ gaming desk + window trees + bookshelf
    build_smp_spawn_plaza,    # Bright cobblestone crossroads + staggered cottages + cabin down the trail
)

st, spots = build_organic_village(mud_pen=True)
Stage.write_variant(sets_dir, "town", st.build_voxel("town"), backdrop_seed=19)
```

---

## 3. Ready-Made Motion & Acting (`walk`, `run`, `jump`, `chest`, `dance`)

| Situation | 1-Liner Helper | Why It Passes Every Gate |
|---|---|---|
| **Carry / Slide a Chest** | `chest_carry_slide("box", [(0, p0), (30, p1)])` | Real 3D chest moving across shots — **NEVER substitute `item='barrel'` when narration says chest!** |
| **Creeper Fleeing a Cat** | `fig, acts = creeper_flee_cat(cr_pos, cat_pos)` | Authentic vanilla `panicJump` + `shock` + sprint retreat away from unhidden cat! |
| **Interactive 3D Chest** | `open_chest_prop("box", [x, y, z], open_at=4)` | Schema-valid 3D chest prop (`chest=True`) — **NEVER swap a chest for `barrel`!** |
| **Creeper Fleeing a Cat** | `fig, acts = creeper_flee_cat(cr_pos, cat_pos)` | Authentic vanilla `panicJump` + `shock` + sprint retreat away from unhidden cat! |
| **Walk / Run cleanly** | `walk_path([pos0, pos1], speed=0.075)` / `run_path(...)` | Auto-computes heading `facing` along path (never left at `0` sideways!) |
| **Vault / Leap arc** | `jump_arc(frm, to, peak_h=1.25, f0=0, f1=22)` | Smooth 5-point parabolic `keys` with airborne lift |
| **Jump into Open Chest** | `c = chest_open_jump(chest_at, start, land)` | Opens `raw["chests"]` lid AND climbs OUTSIDE `±0.55m` wood rim (**zero `CHEST_PHASE`!**) |
| **Knock & Open Door** | `d = door_open_peek(door_at, actor_pos)` | Pairs `raw["doors"]` swing with `knock` + `reach` + `peek` acts |
| **Joyful Villager Dance** | `figs, acts = villagers_dance_joy(actors)` | Staggered `bounce`, `armsUp`, `wave`, `expr="happy"` (**skips `crouch` on Golems**) |
| **Crowd Gasp & Scatter** | `figs, acts = crowd_gasp_and_scatter(actors, threat)` | Faces threat, `panicJump` + `shock`, then sprints clear |
| **Golem Fight & Bat Heal** | `g = golem_defend_and_heal(g_pos, e_pos, helper_id="bat", helper_from=...)` | Real `golemSmash` + `hurtFlash` + flying bat tossing `iron_ingot` + heal burst |
| **Slide Plate / Food** | `slide_item_across("cooked_cod", p0, p1, f=10)` | Physical item travel (fixes `STATIC_PROP_MISMATCH`) |
| **Bedroom Computer** | `dc = desk_computer_play(desk_top, actor_pos)` | Safe neutral screen (`Minecraft 1.21`, no Kai leak!) + `tap` + `click` |
| **StoryTime Media Card** | `storytime_media_overlay("clip.mp4", kind="video", ...)` | Auto-clamped top corner clearance + `durationSec` loop safety |
