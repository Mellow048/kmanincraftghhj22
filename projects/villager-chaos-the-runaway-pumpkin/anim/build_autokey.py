#!/usr/bin/env python3
"""Villager Chaos: The Runaway Pumpkin — original silent sim chain (simkit).

NOT the orchard template plot. Chain:
  Act 1 DAY: chest pops the mega pumpkin (01) -> bigger roof pumpkin spotted (02)
             -> #003 peeks + yoinks it (03-04).
  Act 2 SUNSET: alley chase + anvil bonk (05-06) -> #004 prank-watches (07)
             -> #001 bumps his own pumpkin off the stall and BITES it (08-09)
             -> #004 rigs the chest (10).
  Act 3 NIGHT: TNT chest BOOM (11) -> group tears (12) -> last pumpkin yoinked (13-14)
             -> golem chase (15) -> karma anvil on #004 (16).
  Act 4 SUNRISE: #001 recovers + SHARES the pumpkin (17-18) -> #003 smirks (19)
             -> fresh roof pumpkin spotted + bitten (20-21, loop!).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import sim_sidebar, sim_toast
from simkit import (
    SimShot,
    anvil_bonk_drop,
    build_simulation,
    chase_sprint,
    chest_surprise,
    group_react,
    look_up_spot,
    payoff_share,
    pickup_and_eat,
    sneak_steal,
    stomp_tree_drop,
    woods_peek_idea,
)

WOODS_PEEK_SPOT = [-5.0, 0.0, 2.9]
CHEST_POS = [3, 0, -1]
STALL_TOP = [0.0, 4.05, -2.0]
COUNTER_TOP = [0.0, 1.8, -2.0]
DROP_LAND = [1.2, 0.9, 1.5]
PATCH_PT = [-0.6, 0.9, 1.5]


def _sb(phase: str, pumpkins: int, chaos: int, dur: int) -> dict:
    return sim_sidebar(
        "PUMPKIN CHAOS",
        [("Phase", phase), ("Pumpkins", pumpkins), ("Chaos", chaos), ("IQ", -(chaos // 7))],
        f=0,
        to=dur,
    )


def _sanitize_cams(proj_dir: Path) -> None:
    """Lock every 'cut' sub onto its end framing (true tripod) + nudge keys out of solids.

    The simkit compiler tracks moving subjects inside a sub, which bakes a slow
    drift into raw.cam (SIM_SLOW_PAN_SPAM). The locked-tripod grammar wants a
    static camera per cut sub, so freeze pos/look/fov to the sub-end key.
    snap_zoom / whip subs are left untouched.
    """
    import json as _json
    import math as _math
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
    from reference_gate import _raw_voxel_grid  # noqa: E402

    def _sub_ranges(sp: dict) -> list[tuple[int, int | None, str]]:
        subs = ((sp.get("cam") or {}).get("shots") or [])
        starts: list[int] = []
        for s_ in subs:
            try:
                starts.append(int(s_.get("start", 0)))
            except Exception:
                starts.append(0)
        out = []
        for i, s_ in enumerate(subs):
            hi = starts[i + 1] if i + 1 < len(starts) else None
            out.append((starts[i], hi, str(s_.get("move") or "")))
        return out

    def _freeze(cam: list, ranges: list) -> None:
        """Lock XZ to the sub-end key (no horizontal pan) but keep the compiler's
        vertical / look / fov life inside the sub (BAKED_CAM_FROZEN wants motion;
        SIM_SLOW_PAN_SPAM only bans horizontal drift)."""
        if not cam:
            return
        last_f = max(float(k.get("f", 0)) for k in cam if isinstance(k, dict))
        for lo, hi, mv in ranges:
            if mv in ("snap_zoom", "whip"):
                continue
            hi_f = float(hi) if hi is not None else last_f + 1.0
            keys = [k for k in cam if isinstance(k, dict) and lo <= float(k.get("f", 0)) < hi_f]
            if not keys:
                continue
            end_key = keys[-1]
            ex, ez = float(end_key["pos"][0]), float(end_key["pos"][2])
            for k in keys:
                if isinstance(k.get("pos"), list) and len(k["pos"]) >= 3:
                    k["pos"] = [ex, float(k["pos"][1]), ez]

    grids: dict[str, dict] = {}
    for fname in ("autokey.json", "shots.json"):
        fpath = proj_dir / "anim" / fname
        if not fpath.exists():
            continue
        data = _json.loads(fpath.read_text())
        shotmap = data.get("shots")
        items = shotmap.items() if isinstance(shotmap, dict) else enumerate(shotmap or [])
        changed = False
        for _sid, sp in items:
            if not isinstance(sp, dict):
                continue
            cam = (sp.get("raw") or {}).get("cam") or []
            if cam:
                _freeze(cam, _sub_ranges(sp))
                changed = True
            set_name = sp.get("set") or ""
            if set_name not in grids:
                vpath = proj_dir / "sets" / f"{set_name}.voxel.json"
                grids[set_name] = _raw_voxel_grid(vpath) if vpath.exists() else {}
            grid = grids[set_name]
            if not grid or not cam:
                continue
            for key in cam:
                if not isinstance(key, dict) or not isinstance(key.get("pos"), list):
                    continue
                orig = [float(key["pos"][0]), float(key["pos"][1]), float(key["pos"][2])]
                pos = list(orig)
                for _try in range(10):
                    cell = (int(_math.floor(pos[0])), int(_math.floor(pos[1])), int(_math.floor(pos[2])))
                    if cell not in grid:
                        break
                    pos[1] += 0.45
                    pos[2] += 0.75
                if pos != orig:
                    key["pos"] = [round(x, 3) for x in pos]
                    changed = True
            if cam:
                _freeze(cam, _sub_ranges(sp))
        if changed:
            fpath.write_text(_json.dumps(data, indent=1))
            print(f"cam-sanitized {fname}")

def build_autokey(proj_dir: Path) -> None:
    s17 = pickup_and_eat(
        "v001", [0.9, 0.0, 4.2], PATCH_PT,
        item="pumpkin", set_name="square-dawn", dur=108,
        card="At sunrise #001 recovers the mega pumpkin from the patch!",
        sidebar=_sb("DAY 2", 1, 20, 108),
    )
    s17.tags = ["time_skip"]  # night -> sunrise is a new morning, not a backward jump

    shots: list[SimShot] = [
        # --- ACT 1 (DAY): the prize appears, bigger prize spotted, yoinked ---
        chest_surprise(
            "v001", [2.4, 0.0, 1.2], CHEST_POS,
            loot="pumpkin", boom=False, set_name="square-day", dur=108,
            card="#001 opens the market chest — JACKPOT pumpkin!",
            toast=sim_toast("JACKPOT!", "#001 found the mega pumpkin", kind="goal", f=20, to=100),
            sidebar=_sb("DAY 1", 1, 5, 108),
        ),
        look_up_spot(
            "v002", [-1.2, 0.0, 4.4], STALL_TOP,
            set_name="square-day", dur=102, prop_item="pumpkin", opening_shot="low_angle",
            card="#002 spots a BIGGER pumpkin on the stall roof!",
            sidebar=_sb("DAY 1", 1, 12, 102),
        ),
        woods_peek_idea(
            "v003", WOODS_PEEK_SPOT, [0.5, 1.2, -1.5],
            eater="v001", eater_pos=[1.2, 0.0, 3.2], eater_item="pumpkin",
            set_name="square-day", dur=102,
            card="#003 watches the pumpkins from the woods — sneaky idea!",
            sidebar=_sb("DAY 1", 1, 18, 102),
        ),
        sneak_steal(
            "v003", [3.8, 0.0, 3.8], "v002", [-0.6, 0.0, 5.2],
            item="pumpkin", escape_pos=[4.8, 0.0, 3.2],
            set_name="square-day", dur=112,
            card="#003 yoinks the stall-roof pumpkin!",
            toast=sim_toast("YOINK!", "#003 robbed the stall", kind="advancement", f=40, to=104),
            sidebar=_sb("DAY 1", 1, 26, 112),
        ),
        # --- ACT 2 (SUNSET): chase, bonk, prank setup, bump + bite ---
        chase_sprint(
            "v003", [-3.5, 0.0, 3.2], [4.5, 0.0, 3.4],
            "v002", [-6.0, 0.0, 3.6], [2.2, 0.0, 3.6],
            item_held="pumpkin", set_name="market-alley-sunset", dur=108,
            card="#002 chases #003 through the market alley!",
            sidebar=_sb("SUNSET", 1, 34, 108), mood="tense",
        ),
        anvil_bonk_drop(
            "v002", [1.0, 0.0, 3.8],
            set_name="market-alley-sunset", dur=102,
            card="An anvil bonks #002 mid-chase!",
            toast=sim_toast("BONK!", "Watch out above", kind="goal", f=36, to=94),
            sidebar=_sb("SUNSET", 1, 42, 102),
        ),
        woods_peek_idea(
            "v004", WOODS_PEEK_SPOT, [1.0, 1.2, 3.4],
            eater="v001", eater_pos=[1.0, 0.0, 3.6], eater_item="pumpkin",
            set_name="square-sunset", dur=98, face_idea="manic_kid",
            card="#004 sees the chase from the woods — prank time!",
            sidebar=_sb("SUNSET", 1, 48, 98),
        ),
        stomp_tree_drop(
            "v001", [1.2, 0.0, 1.5], [0, 1.2, -2],
            item="pumpkin", drop_from=COUNTER_TOP, drop_land=DROP_LAND,
            set_name="square-sunset", dur=108,
            card="#001 bumps the stall — his mega pumpkin drops!",
            sidebar=_sb("SUNSET", 1, 55, 108),
        ),
        pickup_and_eat(
            "v001", [1.2, 0.0, 3.4], DROP_LAND,
            item="pumpkin", set_name="square-sunset", dur=112,
            face_grab="wojak_grimace", face_happy="manic_kid",
            card="#001 wrestles the pumpkin... and BITES it!",
            toast=sim_toast("CRUNCH!", "#001 vs the mega pumpkin", kind="goal", f=48, to=104),
            sidebar=_sb("SUNSET", 1, 62, 112),
        ),
        woods_peek_idea(
            "v004", WOODS_PEEK_SPOT, [0.5, 1.2, 2.5],
            eater="v001", eater_pos=[0.5, 0.0, 3.4], eater_item="pumpkin",
            set_name="square-sunset", dur=92,
            card="#004 watches #001 munch pumpkin — rigging something...",
            sidebar=_sb("SUNSET", 1, 66, 92),
        ),
        # --- ACT 3 (NIGHT): boom, tears, last pumpkin, golem chase, karma ---
        chest_surprise(
            "v003", [3.0, 0.0, 1.0], CHEST_POS,
            loot="tnt", boom=True, set_name="square-night", dur=92,
            face_open="derp_bandaid", face_after="jaw_scream",
            card="#003 opens the rigged chest — BOOM!",
            toast=sim_toast("KABOOM!", "#004 rigged the chest", kind="challenge", f=28, to=86),
            sidebar=_sb("NIGHT", 0, 80, 92), mood="tense",
        ),
        group_react(
            {"v001": [-2.2, 0.0, 4.2], "v002": [-0.4, 0.0, 4.8], "v003": [1.5, 0.0, 4.2], "v004": [3.2, 0.0, 4.7]},
            [0.5, 0.9, 6.5], face="wrinkle_tear", item="pumpkin",
            set_name="square-night", dur=88,
            card="Everyone stares at the smoking pumpkin bits!",
            sidebar=_sb("NIGHT", 0, 86, 88), mood="sad",
        ),
        look_up_spot(
            "v005", [1.0, 0.0, 4.2], STALL_TOP,
            set_name="square-night", dur=90, prop_item="pumpkin",
            opening_shot="low_angle", face_before="wrinkle_tear", face_spot="manic_kid",
            card="#005 spots ONE last pumpkin glowing on the stall!",
            sidebar=_sb("NIGHT", 0, 90, 90), mood="tense",
        ),
        sneak_steal(
            "v005", [-4.2, 0.0, 4.0], "v002", [-1.2, 0.0, 4.4],
            item="pumpkin", escape_pos=[3.8, 0.0, 4.5],
            set_name="square-night", dur=98, face_thief="manic_kid",
            card="#005 yoinks the last pumpkin from under #002's nose!",
            sidebar=_sb("NIGHT", 1, 94, 98), mood="tense",
        ),
        chase_sprint(
            "v005", [-3.2, 0.0, 3.2], [4.6, 0.0, 3.4],
            "golem", [-5.8, 0.0, 3.6], [1.8, 0.0, 3.6],
            item_held="pumpkin", set_name="market-alley-night", dur=98,
            card="The golem chases #005 out of the alley!",
            toast=sim_toast("RUN!", "Golem woke up", kind="goal", f=10, to=92),
            sidebar=_sb("NIGHT", 1, 97, 98), mood="tense",
        ),
        anvil_bonk_drop(
            "v004", [0.8, 0.0, 3.6],
            set_name="square-night", dur=90,
            face_before="derp_bandaid", face_bonk="dizzy_grin",
            card="Karma anvil bonks prankster #004!",
            toast=sim_toast("BONK!", "Karma hit #004", kind="challenge", f=28, to=84),
            sidebar=_sb("NIGHT", 1, 99, 90),
        ),
        # --- ACT 4 (SUNRISE): recover, share, loop bite ---
        s17,
        payoff_share(
            "v001", [0.2, 0.0, 3.6], "v002", [2.1, 0.0, 3.6],
            item="pumpkin", set_name="square-dawn", dur=112,
            card="#001 shares pumpkin slices with #002 — truce!",
            toast=sim_toast("Challenge Complete!", "Shared the mega pumpkin", kind="challenge", f=28, to=104),
            sidebar=_sb("DAY 2", 2, 5, 112),
        ),
        woods_peek_idea(
            "v003", WOODS_PEEK_SPOT, [1.2, 1.2, 3.6],
            eater="v001", eater_pos=[0.8, 0.0, 3.6], eater_item="pumpkin",
            set_name="square-dawn", dur=98,
            face_watch="wrinkle_tear", face_idea="derp_bandaid",
            card="From the woods #003 sees the truce... and smirks",
            toast=sim_toast("Again?!", "#003 is plotting...", kind="advancement", f=36, to=90),
            sidebar=_sb("DAY 2", 2, 10, 98),
        ),
        look_up_spot(
            "v004", [1.0, 0.0, 4.2], STALL_TOP,
            set_name="square-dawn", dur=98, prop_item="pumpkin", opening_shot="low_angle",
            face_before="derp_bandaid", face_spot="manic_kid",
            card="#004 spots a FRESH pumpkin on the stall roof!",
            sidebar=_sb("DAY 2", 2, 16, 98),
        ),
        pickup_and_eat(
            "v004", [1.2, 0.0, 4.2], DROP_LAND,
            item="pumpkin", set_name="square-dawn", dur=98,
            face_grab="derp_bandaid", face_happy="dizzy_grin",
            card="#004 grabs it and BITES — here we go again!",
            toast=sim_toast("Here we go again!", "The pumpkin loop restarts", kind="goal", f=36, to=92),
            sidebar=_sb("DAY 2", 2, 22, 98),
        ),
    ]
    # camera grammar pass: simkit drift subs stay; XZ is locked in _sanitize_cams
    # shot variety: chest_surprise hardcodes three_quarter -> shot 11 low_angle
    _s11 = shots[10]
    assert "rigged chest" in (_s11.card or ""), _s11.card
    _s11.shot = "low_angle"
    if _s11.sub_shots:
        _s11.sub_shots[0]["shot"] = "low_angle"
        _s11.sub_shots[0]["elevation"] = -4.0
        if "elevationTo" in _s11.sub_shots[0]:
            _s11.sub_shots[0]["elevationTo"] = -4.0
    # shot 21 bite closer: high_angle finish (pickup helper opens medium)
    _s21 = shots[20]
    assert "here we go again" in (_s21.card or ""), _s21.card
    _s21.shot = "high_angle"
    if _s21.sub_shots:
        _s21.sub_shots[0]["shot"] = "high_angle"
        _s21.sub_shots[0]["elevation"] = 18.0
        if "elevationTo" in _s21.sub_shots[0]:
            _s21.sub_shots[0]["elevationTo"] = 18.0
    shots[-1].raw["fadeBlack"] = [[0, 0.0], [shots[-1].dur - 22, 0.0], [shots[-1].dur - 1, 1.0]]
    build_simulation(proj_dir, shots, title="THE RUNAWAY PUMPKIN")
    _sanitize_cams(proj_dir)


PROJ = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    build_autokey(PROJ)
