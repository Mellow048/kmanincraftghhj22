# Explainer Directing & Camera Playbook (`SHOTS.md`)

> Built on `ShotBuilder("explainer")` (`scripts/safecraft.py`) + `Stage` (`scripts/prefabs.py` / `templates/reusable/`) + `cam_director.py` (`cameraStyle: "explainer"`). Matches [`InflationReference.mp4`](REFERENCE-STUDY.md) 1:1.

---

## 1. Visual Rules That Keep Viewers Locked

1. **Rock-Steady Level Framing (`roll=0` enforced):** `ShotBuilder("explainer")` + `cam_director.py` force zero `dutch` rolls and smooth `inOut` pushes/tracks/orbits across 2+ distinct bright daylight sets (`Stage(sky="day")`, e.g., `market` and `capitol`).
2. **Visual Proof Every `2.2–3.8s`:** Pair every narration beat with concrete world UI or physical props (`raw.worldMarks`, `raw.signs`, `raw.texts`, `raw.items`, `raw.chests`, `raw.tradeGui`, `raw.hud`, `props`). **Zero unshown "trust me bro" claims.**
3. **Sub-Shot Beat Splitting (`> 3.8s` cues):** If a cue runs longer than `3.8s`, split the visual cleanly with `sub_shots=[...]` or split the narration cue into two lines — never hold a single camera angle past `4.0s`.
4. **Natural Eyelines (`look`):** Actors look at partners (`"look": "builder"`), props/signs (`[x, y, z]`), or moving chests. Only use `"look": "cam"` briefly on direct fourth-wall explanations (preflight enforces `<= 50%` non-closeup `look="cam"`).

---

## 2. Exact `ShotBuilder("explainer")` Beat Pattern

```python
from safecraft import ShotBuilder, Stage
from reusable import villagers_dance_joy, walk_path

# Use distinct bright sets (e.g. "market" and "capitol") + cut=True on set swaps:
sb.add_shot(
    "03",
    set_name="capitol",
    cut=True,
    subject="colead",
    shot="three_quarter",
    elevation=7,
    figs={
        "colead": {"at": [21.0, 0.0, 4.5], "facing": 15, "tag": "MOD"},
        "builder": {"at": [23.6, 0.0, 4.6], "facing": 30, "look": "colead"},
    },
    acts={
        "colead": [{"kind": "point", "f": 10, "target": [22.0, 1.6, -2.5], "len": 32}],
        "builder": [{"kind": "nod", "f": 16, "n": 2}],
    },
    raw={
        "texts": [{"at": [22.0, 2.6, -2.8], "face": "+z", "text": "/give @mods emerald 1000", "color": "#4ade80"}],
        "items": [{"item": "emerald", "from": [22.0, 1.2, 0.0], "land": [22.0, 0.3, 2.2], "f": 14, "toss": 12}],
        "worldMarks": [{"at": [22.0, 2.4, 0.4], "text": "+1000", "color": "#22c55e", "scale": 1.3, "from": 16}],
    },
)
```

---

## 3. Loop Matching Rule (First Shot == Final Shot)

- Shot `01` Frame `0` and the final shot (`last`) share the **exact same `set_name` (`market`), camera framing (`three_quarter`), actors (`Paul` holding the key prop), and price sign (`BREAD 10 -> 20`)** so looping back to `0:00` feels seamless!
- Starter template: [`templates/explainer_template.py`](../../templates/explainer_template.py) · Copy-paste presets: [`templates/RECIPES.md`](../../templates/RECIPES.md).
- For localized fixes after CI render, pass `frames` (`0-269`) to `.github/workflows/render.yml` and splice via [`scripts/patch_glue.py`](../../scripts/patch_glue.py).
