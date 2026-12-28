#!/usr/bin/env python3
"""NO-JUMP RUN choreography (original shots). Shot choreography builder for `i-tried-to-beat-minecraft-without-ever-jumping` (edit shots, acts, and FX freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder, MEME_FACES, meme_face, sim_toast, sim_sidebar
from prefabs import *  # noqa: F403

from simkit import (
    SimShot, anvil_bonk_drop, build_simulation, chase_sprint, chest_surprise,
    group_react, look_up_spot, payoff_share, pickup_and_eat, sneak_steal,
    stomp_tree_drop, woods_peek_idea,
)


APPLE_TREE_TRUNK = [2, 0, 1]

APPLE_CANOPY_PT = [2.0, 3.6, 2.2]

APPLE_LAND_PT = [2.0, 0.25, 2.8]

WOODS_PEEK_TREE = [-6, 0, 2]

WOODS_PEEK_SPOT = [-5.0, 0.0, 2.9]

CHEST_POS = [4, 0, -1]

BIG_TREE_TRUNK = [-2, 0, 1]

BIG_TREE_LOOT = [-2.0, 3.6, 2.2]

BIG_TREE_LAND = [-2.0, 0.25, 2.8]

def _plant_story_trees(st: Stage) -> None:
    """Plant the actual oak apple tree and woods cover tree referenced by simkit coordinates."""
    # Hero apple tree at (2, 0, 1) — low visible trunk + overhang canopy at y=4..6
    st.add_shade_tree(APPLE_TREE_TRUNK[0], APPLE_TREE_TRUNK[2], h=4, overhang_dx=0, overhang_dz=0, radius=2)
    # Second bigger tree for Act 2 escalation
    st.add_shade_tree(BIG_TREE_TRUNK[0], BIG_TREE_TRUNK[2], h=4, overhang_dx=0, overhang_dz=0, radius=2)
    # Woods peeking oak tree for #002 sneaky idea beat
    st.add_shade_tree(WOODS_PEEK_TREE[0], WOODS_PEEK_TREE[2], h=5, overhang_dx=0, overhang_dz=0, radius=2)

def _sb(phase: str, apples: int, chaos: int, dur: int) -> dict:
    return sim_sidebar("NO JUMP RUN", [("Phase", phase), ("Jumps", 0), ("Height", apples), ("Chaos", chaos)], f=0, to=dur)

def build_autokey(proj_dir: Path) -> None:
    # ORIGINAL silent chain — "I Tried to Beat Minecraft Without Ever Jumping"
    # 3-Question Gimmick (see PLAN.md): WHY fight? v001 bet the village he can reach the tower bell
    # with ZERO jumps. GOAL: touch the bell emerald at the top. WHY WATCH: every obstacle begs for a
    # jump; the 2-block wall is impossible until the crew builds dirt stairs (auto-step = no jump).
    # Sky is MONOTONIC day -> sunset -> night -> sunrise(time_skip tag) to pass common-sense gates.
    shots: list[SimShot] = [
        # --- ACT 1 (DAY): the bet, the dirt, the auto-step discovery ---
        look_up_spot(
            "v001", [1.0, 0.0, 4.2], APPLE_CANOPY_PT,
            set_name="square-day", dur=88, prop_item="emerald", opening_shot="low_angle",
            face_spot="manic_kid",
            card="#001 spots the bell emerald high on the tower",
            toast=sim_toast("NO JUMP RUN", "#001 bet the whole village", kind="challenge", f=8, to=80),
            sidebar=_sb("DAY 1", 0, 5, 88),
        ),
        woods_peek_idea(
            "v002", WOODS_PEEK_SPOT, [1.8, 1.2, 3.0],
            eater="v001", eater_pos=[1.8, 0.0, 3.4], eater_item="emerald",
            set_name="square-day", dur=84,
            card="#002 watches from the woods — he does NOT believe it",
            sidebar=_sb("DAY 1", 0, 14, 84),
        ),
        pickup_and_eat(
            "v001", [1.0, 0.0, 4.2], APPLE_LAND_PT,
            item="dirt", set_name="market-alley", dur=90,
            card="#001 digs up dirt blocks for stair duty",
            toast=sim_toast("Dirt Duty", "#001 grabbed building dirt", kind="goal", f=44, to=86),
            sidebar=_sb("DAY 1", 0, 20, 90),
        ),
        chase_sprint(
            "v001", [-3.5, 0.0, 3.2], [4.5, 0.0, 3.4],
            "v002", [-6.0, 0.0, 3.6], [2.2, 0.0, 3.6],
            item_held="dirt", set_name="market-alley", dur=88,
            card="#001 sprints the course — auto-steps up without jumping!",
            toast=sim_toast("AUTO-STEP!", "One block high needs no jump", kind="goal", f=12, to=82),
            sidebar=_sb("DAY 1", 1, 32, 88),
        ),
        look_up_spot(
            "v001", [-1.2, 0.0, 4.4], BIG_TREE_LOOT,
            set_name="square-day", dur=84, prop_item="emerald", opening_shot="face_closeup",
            face_before="blank_stare_o", face_spot="wrinkle_tear",
            card="#001 hits the TWO-block wall — stuck, no jump allowed",
            sidebar=_sb("DAY 1", 1, 40, 84), mood="sad",
        ),
        # --- ACT 2 (SUNSET): doubt, shortcut, teamwork ---
        group_react(
            {"v001": [-2.2, 0.0, 4.2], "v002": [-0.4, 0.0, 4.8], "v003": [1.5, 0.0, 4.2], "v004": [3.2, 0.0, 4.7]},
            [0.5, 1.65, 6.8], face="blank_stare_o", item="dirt",
            set_name="square-sunset", dur=80,
            card="The whole crew stares at the impossible wall",
            sidebar=_sb("SUNSET", 1, 52, 80), mood="sad",
        ),
        sneak_steal(
            "v003", [-4.2, 0.0, 4.0], "v001", [-1.6, 0.0, 3.5],
            item="dirt", escape_pos=[-5.2, 0.0, 4.6],
            set_name="square-sunset", dur=92,
            card="#003 sneaks around the side hunting a shortcut",
            toast=sim_toast("Shortcut?", "#003 found a side chest", kind="advancement", f=36, to=88),
            sidebar=_sb("SUNSET", 1, 60, 92),
        ),
        chest_surprise(
            "v003", [0.6, 0.0, 3.8], [2, 0, 3],
            loot="emerald", boom=False, set_name="square-sunset", dur=88,
            face_open="derp_bandaid", face_after="manic_kid",
            card="#003 opens the chest — EMERALDS! Trade for blocks!",
            sidebar=_sb("SUNSET", 2, 66, 88),
        ),
        payoff_share(
            "v001", [0.2, 0.0, 3.6], "v002", [2.1, 0.0, 3.6],
            item="dirt", set_name="square-sunset", dur=86,
            card="#001 and #002 split the blocks — build time!",
            toast=sim_toast("Teamwork!", "Stairs need two carriers", kind="goal", f=28, to=82),
            sidebar=_sb("SUNSET", 2, 70, 86), mood="playful",
        ),
        # --- ACT 3 (NIGHT): bonk, haul, last step ---
        anvil_bonk_drop(
            "v003", [1.0, 0.0, 3.8], drop_item="anvil",
            set_name="square-night", dur=82,
            face_before="derp_bandaid", face_bonk="dizzy_grin",
            card="Karma anvil bonks block-carrier #003",
            toast=sim_toast("BONK!", "Watch your head, #003", kind="challenge", f=32, to=78),
            sidebar=_sb("NIGHT", 2, 80, 82), mood="tense",
        ),
        chase_sprint(
            "v001", [4.6, 0.0, 3.4], [-2.6, 0.0, 3.4],
            "v002", [1.8, 0.0, 3.6], [-5.4, 0.0, 3.6],
            item_held="dirt", set_name="square-night", dur=80,
            card="#001 and #002 haul dirt up the hill at night",
            toast=sim_toast("Haul!", "Zero jumps so far", kind="goal", f=10, to=74),
            sidebar=_sb("NIGHT", 3, 86, 80), mood="tense",
        ),
        look_up_spot(
            "v001", [1.7, 0.0, 4.8], [2.6, 3.6, 2.6],
            set_name="square-night", dur=78, prop_item="emerald", opening_shot="high_angle",
            face_before="wrinkle_tear", face_spot="manic_kid",
            card="#001 places the last dirt step — emerald right there",
            sidebar=_sb("NIGHT", 4, 92, 78), mood="tense",
        ),
        pickup_and_eat(
            "v001", [0.9, 0.0, 4.2], APPLE_LAND_PT,
            item="emerald", set_name="square-night", dur=82,
            card="#001 grabs the bell emerald — ZERO jumps used!",
            toast=sim_toast("NO JUMPS!", "#001 reached the top — 0 jumps", kind="challenge", f=30, to=78),
            sidebar=_sb("NIGHT", 4, 96, 82), mood="playful",
        ),
        payoff_share(
            "v001", [-0.5, 0.0, 3.3], "v003", [1.5, 0.0, 4.0],
            item="emerald", set_name="square-night", dur=76,
            card="The crew cheers — emerald passed hand to hand",
            toast=sim_toast("ZERO JUMPS!", "The bet is won", kind="goal", f=24, to=72),
            sidebar=_sb("NIGHT", 4, 88, 76), mood="playful",
        ),
        # --- ACT 4 (SUNRISE, tagged skip): payoff + loop ---
        payoff_share(
            "v001", [-0.6, 0.0, 3.2], "v002", [1.4, 0.0, 3.9],
            item="emerald", set_name="square-day", dur=84,
            card="Next morning at sunrise #001 shares the winning emerald — bet settled",
            toast=sim_toast("Challenge Complete!", "Beat it with zero jumps", kind="challenge", f=28, to=80),
            sidebar=_sb("DAY 2", 4, 4, 84), mood="playful",
        ),
        woods_peek_idea(
            "v003", [-4.4, 0.0, 3.6], [0.7, 1.2, 4.1],
            eater="v001", eater_pos=[0.3, 0.0, 3.2], eater_item="emerald",
            set_name="square-day", dur=80,
            card="From the woods #003 smirks — next run: no walking?",
            toast=sim_toast("Again?!", "#003 is plotting a rematch", kind="advancement", f=36, to=76),
            sidebar=_sb("DAY 2", 4, 6, 80), mood="playful",
        ),
    ]
    # Sunrise after night needs an explicit time-skip tag (common-sense gate), then fade to loop.
    shots[14].raw.setdefault("tags", []).append("time_skip")
    shots[-1].raw["fadeBlack"] = [[0, 0.0], [shots[-1].dur - 22, 0.0], [shots[-1].dur - 1, 1.0]]
    build_simulation(proj_dir, shots, title="NO JUMP RUN")


if __name__ == "__main__":
    build_autokey(PROJ)
