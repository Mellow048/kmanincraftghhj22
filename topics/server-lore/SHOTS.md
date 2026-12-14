# Server Lore Directing & Camera Playbook (`SHOTS.md`)

> Built on `ShotBuilder("server-lore")` (`scripts/safecraft.py`) + `Stage` (`templates/reusable/`) + `cam_director.py` (`cameraStyle: "server-lore"`, `shader: "server-shaders"`). Matches [`ServerLoreReference.mp4`](REFERENCE-SCRIPTS.md) 1:1.

---

## 1. Visual Rules That Keep Viewers Locked

1. **Frame-0 Habit Inside the Plaza (`<= 8m`):** Open `Shot 01` tightly (`three_quarter`) on the protagonist performing the strange habit right inside a dressed SMP spawn plaza (`build_smp_spawn_plaza(...)`) with 3D `tag` nametags and live `raw.chatHud`.
2. **Real Physical Motion & Readable Clues:**
   - Every walk inside a set uses `figs["hero"] = {"walk": {"via": ["prev", [x, y, z]], ...}}` or `walk_path(...)` (`>= 0.30m` displacement — never `cut`-less teleports `> 1.0m` or `0.05m` snaps).
   - Never leave non-closeup shots with only `expr`/`badge`: pair emotions with physical acting (`crouch`, `wave`, `point`, `nod`, `headDrop`, `wipeBrow`, `thumbsUp`, `villagers_dance_joy`).
   - *"Opened a chest"* MUST animate `raw["chests"]` (`chest_open_jump` or `open`); *"put a sign"* MUST place `raw["signs"]` cleanly visible in frame; *"crouch"* MUST animate `{"kind": "crouch", "f": ..., "len": ..., "n": 2}`.
   - If the story has an IRL gamer desk moment, use `desk_computer_play(...)` (built-in 3D `DeskComputer` + configurable `chatUser`/`chatText` or neutral screen).
3. **Face Reaction Closeups Safely (`dist <= 2.2m`):** On `shot="reaction_closeup"` (`subject="face:hero"`), if `hero` looks at another actor (`look="owner"`), keep `owner` within **`2.2m`** (or use `two_shot` / `over_shoulder`!) so preflight never flags far side-glancing.

---

## 2. Exact `ShotBuilder("server-lore")` Beat Pattern

```python
from safecraft import ShotBuilder, Stage
from reusable import build_smp_spawn_plaza, villagers_dance_joy

# Staggered colorful SMP cottages + cobble plaza + trees:
st, spots = build_smp_spawn_plaza()
Stage.write_variant(sets_dir, "spawn", st.build_voxel("spawn"), backdrop_seed=77)

# Spoken beat with chatHud, sign proof, and genuine emotions:
sb.add_shot(
    "03",
    set_name="spawn",
    cut=True,
    subject="owner",
    shot="over_shoulder",
    elevation=6,
    figs={
        "owner": {"at": [11.2, 0.0, 4.6], "facing": 0, "tag": "Owner", "look": [12.4, 1.2, 1.2]},
        "hero": {"at": [12.8, 0.0, 4.8], "facing": 40, "tag": "Mateo", "look": "owner"},
    },
    acts={
        "owner": [{"kind": "badge", "f": 14, "len": 36, "badge": "!"}, {"kind": "expr", "f": 18, "expr": "shock"}],
        "hero": [{"kind": "expr", "f": 8, "expr": "sad"}],
    },
    raw={
        "signs": [{"at": [12.4, 0.0, 1.2], "facing": 0, "text": "Mi casa", "w": 1.9, "h": 0.9, "post": 1.4, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
        "chatHud": {"lines": [{"f": 10, "sender": "Owner", "senderColor": "#ffd84d", "text": "he only speaks Spanish!"}]},
    },
)
```

---

## 3. Clean Ending & Incremental Patching

- Close warmly with group reunion (`villagers_dance_joy` or synced `crouch`/`wave`/`thumbsUp`) + `raw={"endToast": {"f": 16, "text": "Subscribed"}}` — never spam `Subscribed` early in the middle of conflict!
- Starter template: [`templates/server_lore_template.py`](../../templates/server_lore_template.py) · Copy-paste presets: [`templates/RECIPES.md`](../../templates/RECIPES.md).
- To fix specific timestamps after cloud render without re-rendering untouched footage, pass `frames` (`0-1694,2102-2317`) to `.github/workflows/render.yml` and splice via [`scripts/patch_glue.py`](../../scripts/patch_glue.py).
