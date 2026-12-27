# Simulation Visual Grammar (`meme_face()`, `sim_toast()`, `sim_sidebar()`)

All 9 villager meme face decals are **extracted directly from the real reference frames** of `New Topic Potential.mp4` (`scripts/build_meme_faces.py` → `assets/faces/meme/*.png`, `128×128` RGBA, synced to `mc-assets/custom/faces/meme/` by `setup_assets.py` and embedded into standalone `tester-*.html` copies by `tester.py`).

## The 9 Real Villager Meme Face Templates (`MEME_FACES`)
| Face Name | Actual Reference Look | Best Slapstick Beat | Pair With Real SFX (`assets/sfx/`) |
| --- | --- | --- | --- |
| `derp_bandaid` | `#001` sketchy wrinkled brow band-aid, side-eye smirk, buck tooth, blue drool | Scheming, dumb confidence, stealing loot | `heheheha_laugh`, `mouth_pop`, `ha_goteem` |
| `wrinkle_shock` | `#007` 3 heavy forehead wrinkles, shaded uneven eyes, wide red frown lips | Caught red-handed, sudden disaster, synchronized group panic | `vine_boom`, `metal_boom`, `record_scratch` |
| `wrinkle_tear` | `#009` same wrinkled shock face with vertical blue tear streak | Fake tragedy, losing emeralds, blaming someone | `boo_womp`, `sad_trombone`, `disappointed` |
| `melting_derp` | `#005` giant overlapping bulging eyeballs (blue-green iris), crooked line nose, drool | Brain empty, staring at cursed contraption | `cartoon_boing`, `win_error`, `bruh` |
| `jaw_scream` | Back-right villager thin-line giant vertical screaming mouth, teeth, pink tongue | Ambush, explosion, anvil drop, golem chase | `scream_sheep`, `inception_horn`, `metal_pipe` |
| `wojak_grimace` | `#001` dense sketchy Wojak wrinkles, crying squinted eyes, clenched toothy smirk | Suffering through punishment / holding it in | `voice_whyyy`, `mc_oof`, `wrong_buzzer` |
| `manic_kid` | `#002` wide lopsided crazy grin, pink tongue, cheek band-aid | Hyperactive sabotage, pulling the lever | `anime_wow`, `yeet`, `squeak` |
| `dizzy_grin` | `#001` goofy eyes rolling straight up toward stars, tiny smile | Bonked dizzy, knocked out, stunned | `cartoon_boing`, `rimshot`, `wink_sparkle` |
| `blank_stare_o` | Minimalist uneven round white eyes, pinhole pupils, tiny `"o"` mouth | Awkward deadpan beat right before chaos erupts | `bruh`, `nope`, `mouth_pop` |

## Usage in `build_autokey.py`
```python
from safecraft import meme_face, sim_toast, sim_sidebar

sb.add_shot(
    "04", set_name="square-day", card="Gag: emerald theft",
    subject="v001", shot="reaction_closeup",
    figs={"v001": {"at": [0.0, 0.0, 3.6], "facing": 0}},
    acts={"v001": [{"kind": "panicJump", "f": 4, "len": 20}]},
    raw={
        "dur": 78,
        "memeFaces": [
            meme_face("v001", "blank_stare_o", f=0, length=18),
            meme_face("v001", "wrinkle_shock", f=18, length=30),
            meme_face("v001", "jaw_scream", f=48, length=30),
        ],
        "simToasts": [sim_toast("Emerald Yoinked!", "#001 has no shame", kind="advancement", f=20, to=76)],
        "simSidebar": sim_sidebar("DAY 1 CHAOS", [("Emeralds", 1), ("Villagers", 5), ("IQ", -4)]),
    },
)
```
> **Also seen in the reference video:** synchronized **group reactions** (put the same `wrinkle_shock` / `wrinkle_tear` on 4–5 villagers at once!), **in-world 3D LED scoreboard/countdown signs** (`TOYS 0/1000`, `TIME 23:59:57`), and **auto-hiding the 3D villager nose** while a `memeFace` decal is active (automatic in both Remotion and `tester.html`).

## Camera & Cause → Effect Rules (16:9 `1920×1080`)
- **Zero narration, zero talking (`SIM_DIALOGUE_ACT_FORBIDDEN`):** Never emit `"talk"` acts in silent simulations and never stage villagers walking up to each other just to flip faces (`SIM_FACE_SWAP_NO_ACTION`).
- **Locked comedic cuts — NO slow panning (`SIM_SLOW_PAN_SPAM`):** Use `move: "cut"` (locked tripod framing), crisp `snap_zoom` (`expoOut`, ~8f punch-in then hold), `tilt_up`/`tilt_drop` vertical reveals, and `whip_pan` transitions. Never repeat lazy 4-second orbit drifts!
- **Cause → Consequence → Reaction → Witness (`scripts/simkit.py`):** Example chain: `look_up_spot` (wide -> tree apple -> reaction snap) → `stomp_tree_drop` (crouch/stomp -> shake + leaves + falling apple) → `pickup_and_eat` (walk -> reach -> hold -> eat + crumbs + happy face) → `woods_peek_idea` (cut to woods -> crouch peek -> `snap_zoom` sneaky `derp_bandaid` face + `ding_meme`!).
- **Decal Orientation:** `memeFaceDecal` sits at `z = -4.16` with **`rotation.x = Math.PI`** (NOT `rotation.y`) in both `src/minecraft/mobs/Mob.tsx` and `tools/tester/tester.html` so faces render right-side-up and un-mirrored in Y-down Minecraft head space.
- Headroom is tighter (`0.12`) because there are **zero captions** blocking the bottom third.
- Keep lighting dynamic across the episode: **Day** (act 1 slapstick) → **Sunset** (escalation) → **Night** (panic / golem / creeper threat) → **Day** (aftermath / loop punchline).
