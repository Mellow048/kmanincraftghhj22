#!/usr/bin/env python3
"""Starter 2-minute silent 16:9 (`1920x1080`) Simulation example built with `scripts/simkit.py`.

IMPORTANT — DO NOT COPY THIS PLOT ("ORCHARD CHAOS")! `reference_gate.py` blocks clones (`SIM_TEMPLATE_CLONE`).
Invent an ORIGINAL 3-Question Visual Gimmick in PLAN.md first:
  1. WHY are they fighting / acting?   (clear physical trigger prop in Shots 01-02)
  2. WHAT is the goal?                 (clear prize/objective tracked on `sim_sidebar()`)
  3. WHY keep watching until the end?  (escalating stakes + faster climax + winner/payoff in final 3 shots!)

Every shot is a concrete physical CAUSE -> CONSEQUENCE -> REACTION -> WITNESS chain:
  - ZERO narration / zero TTS / zero `talk` acts (`captions.style = "none"`)
  - Varied LIVING camera techniques (push, pull_back, tilt, diag orbit, snap_zoom, whip — ban REPETITIVE holds/pans, NOT motion!)
  - Back half accelerates (shorter climax cuts + higher stakes/FX/toasts/booms than Act 1!)
  - Motivated `meme_face()` snap-swaps fired on the EXACT consequence frame + event-locked SFX!
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from prefabs import *  # noqa: F403
from safecraft import Stage, sim_sidebar, sim_toast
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

# Grounded set landmarks (shared identically between build_sets() and build_autokey()!)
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


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    # 1. Sunlit village orchard square (Acts 1 & 4)
    day_sq, _ = build_organic_village(fog_near=24, fog_far=62, sky="day")
    _plant_story_trees(day_sq)
    day_sq.set(CHEST_POS[0], 0, CHEST_POS[2], "oak_planks")
    day_sq.set(0, 0, -2, "crafting_table")
    day_sq.set(1, 0, -2, "barrel")
    day_sq.set(-1, 0, -2, "hay_block")
    Stage.write_variant(sets_dir, "square-day", day_sq.build_voxel("square-day"), backdrop_seed=21)

    # 2. Sunset escalation square (Act 2 — theft, anvil bonk, TNT chest)
    sun_sq, _ = build_organic_village(fog_near=22, fog_far=58, sky="sunset")
    _plant_story_trees(sun_sq)
    sun_sq.set(CHEST_POS[0], 0, CHEST_POS[2], "oak_planks")
    sun_sq.set(0, 0, -2, "furnace")
    sun_sq.set(1, 0, -2, "anvil")
    sun_sq.set(-1, 0, -2, "red_wool")
    Stage.write_variant(sets_dir, "square-sunset", sun_sq.build_voxel("square-sunset"), backdrop_seed=22)

    # 3. Night panic square (Act 3 — soul lanterns & high contrast)
    nt_sq, _ = build_organic_village(fog_near=16, fog_far=46, sky="night")
    _plant_story_trees(nt_sq)
    nt_sq.set(0, 0, -2, "obsidian")
    nt_sq.set(-4, 0, 5, "oak_log")
    nt_sq.set(-4, 1, 5, "soul_lantern")
    nt_sq.set(4, 0, 5, "oak_log")
    nt_sq.set(4, 1, 5, "soul_lantern")
    Stage.write_variant(sets_dir, "square-night", nt_sq.build_voxel("square-night"), backdrop_seed=23)

    # 4. Distinct 2nd base zone: forest market alley (prevents SINGLE_BASE_ZONE / ZONE_CAMP_STREAK)
    alley = Stage(sky="day", fog_near=20, fog_far=52)
    alley.set_ground(x0=-18, x1=18, z0=-18, z1=18, path_z=(1, 5), path_block="cobblestone")
    alley.add_house(-9, -6, w=6, d=5, wall="spruce_planks", roof="oak_planks")
    alley.add_house(3, -6, w=6, d=5, wall="oak_planks", roof="cobblestone")
    alley.set(-1, 0, -2, "anvil")
    alley.set(1, 0, -2, "crafting_table")
    alley.set(-3, 0, 6, "oak_log")
    alley.set(-3, 1, 6, "lantern")
    alley.set(3, 0, 6, "oak_log")
    alley.set(3, 1, 6, "lantern")
    alley.add_tree_ring(x0=-12, x1=12, z_back=-11, z_front=13)
    Stage.write_variant(sets_dir, "market-alley", alley.build_voxel("market-alley"), backdrop_seed=37)


def _sb(phase: str, apples: int, chaos: int, dur: int) -> dict:
    return sim_sidebar("ORCHARD CHAOS", [("Phase", phase), ("Apples", apples), ("Chaos", chaos), ("Alive", 5)], f=0, to=dur)


def build_autokey(proj_dir: Path) -> None:
    # A REAL silent visual story: every single shot causes the next shot!
    # Act 1 (DAY 1): #001 spots apple -> stomps tree -> apple drops -> eats happily -> #002 peeks from woods & gets sneaky idea!
    # Act 2 (SUNSET): #002 stomps bigger tree -> steals #001's apple -> alley chase -> iron golem arrives -> anvil bonk -> TNT chest!
    # Act 3 (NIGHT): everyone cries at lost apples -> #003 spots golden apple -> night chase -> chest boom chaos!
    # Act 4 (DAY 2): sunrise truce -> #001 shares apple with #002 -> #003 peeks from woods with sneaky idea (loop!)
    shots: list[SimShot] = [
        # --- ACT 1: The Apple Tree Discovery (unmistakable mute visual chain) ---
        look_up_spot(
            "v001", [1.0, 0.0, 4.2], APPLE_CANOPY_PT,
            set_name="square-day", dur=84, prop_item="apple",
            card="#001 looks up and spots an apple in the tree",
            toast=sim_toast("Day 1 Starts", "#001 spotted an apple!", kind="advancement", f=8, to=78),
            sidebar=_sb("DAY 1", 0, 5, 84),
        ),
        stomp_tree_drop(
            "v001", [2.0, 0.0, 2.3], [2.0, 1.2, 1.5],
            item="apple", drop_from=APPLE_CANOPY_PT, drop_land=APPLE_LAND_PT,
            set_name="square-day", dur=86,
            card="#001 stomps the tree and an apple falls",
            sidebar=_sb("DAY 1", 1, 12, 86),
        ),
        pickup_and_eat(
            "v001", [1.0, 0.0, 4.2], APPLE_LAND_PT,
            item="apple", set_name="square-day", dur=92,
            card="#001 picks up the apple and eats it happily",
            toast=sim_toast("Tasty!", "#001 loves free apples", kind="goal", f=48, to=88),
            sidebar=_sb("DAY 1", 1, 15, 92),
        ),
        woods_peek_idea(
            "v002", WOODS_PEEK_SPOT, [1.8, 1.2, 3.0],
            eater="v001", eater_pos=[1.8, 0.0, 3.4], eater_item="apple",
            set_name="square-day", dur=84,
            card="#002 watches from the woods — sneaky idea!",
            sidebar=_sb("DAY 1", 1, 22, 84),
        ),
        # --- ACT 2: Escalation (#002 copies & escalates, theft, chase, anvil bonk) ---
        look_up_spot(
            "v002", [-1.2, 0.0, 4.4], BIG_TREE_LOOT,
            set_name="square-day", dur=82, prop_item="golden_apple",
            opening_shot="wide",
            face_before="derp_bandaid", face_spot="manic_kid",
            card="#002 spots a golden apple in the bigger tree",
            sidebar=_sb("DAY 1", 1, 28, 82),
        ),
        stomp_tree_drop(
            "v002", [-2.0, 0.0, 2.3], [-2.0, 1.2, 1.5],
            item="golden_apple", drop_from=BIG_TREE_LOOT, drop_land=BIG_TREE_LAND,
            set_name="square-day", dur=84,
            card="#002 stomps the tree — golden apple drops!",
            sidebar=_sb("DAY 1", 2, 35, 84),
        ),
        sneak_steal(
            "v003", [-4.2, 0.0, 4.0], "v002", [-1.6, 0.0, 3.5],
            item="golden_apple", escape_pos=[3.8, 0.0, 4.5],
            set_name="square-sunset", dur=96,
            card="#003 sneaks in and steals #002's golden apple",
            toast=sim_toast("YOINK!", "#003 robbed #002", kind="advancement", f=38, to=90),
            sidebar=_sb("SUNSET", 2, 46, 96),
        ),
        chase_sprint(
            "v003", [-3.5, 0.0, 3.2], [4.5, 0.0, 3.4],
            "v002", [-6.0, 0.0, 3.6], [2.2, 0.0, 3.6],
            item_held="golden_apple", set_name="market-alley", dur=86,
            card="#002 chases #003 through the market alley",
            sidebar=_sb("SUNSET", 2, 54, 86),
        ),
        anvil_bonk_drop(
            "v002", [1.0, 0.0, 3.8], drop_item="anvil",
            set_name="market-alley", dur=84,
            card="Running under the awning drops an anvil on #002",
            toast=sim_toast("BONK!", "Watch out above", kind="goal", f=36, to=80),
            sidebar=_sb("SUNSET", 2, 63, 84),
        ),
        chest_surprise(
            "v003", [3.0, 0.0, 1.0], CHEST_POS,
            loot="emerald", boom=False, set_name="square-sunset", dur=88,
            card="#003 hides the loot in a chest — finds an emerald!",
            sidebar=_sb("SUNSET", 3, 68, 88),
        ),
        woods_peek_idea(
            "v004", WOODS_PEEK_SPOT, [3.6, 1.2, 0.2],
            set_name="square-sunset", dur=82,
            face_watch="blank_stare_o", face_idea="manic_kid",
            card="#004 sees the chest from the woods — prank time!",
            sidebar=_sb("SUNSET", 3, 72, 82),
        ),
        # --- ACT 3: Night Chaos (ACCELERATED pacing: 64-74f cuts + TNT chest boom + golem chase!) ---
        chest_surprise(
            "v003", [3.0, 0.0, 1.0], CHEST_POS,
            loot="tnt", boom=True, set_name="square-night", dur=74,
            face_open="derp_bandaid", face_after="jaw_scream",
            card="#003 opens the rigged chest — BOOM!",
            toast=sim_toast("KABOOM!", "#004 rigged the chest", kind="challenge", f=28, to=68),
            sidebar=_sb("NIGHT", 0, 88, 74), mood="tense",
        ),
        group_react(
            {"v001": [-2.2, 0.0, 4.2], "v002": [-0.4, 0.0, 4.8], "v003": [1.5, 0.0, 4.2], "v004": [3.2, 0.0, 4.7]},
            [4.0, 0.6, -0.5], face="wrinkle_tear", item="apple",
            set_name="square-night", dur=66,
            card="Everyone stares at the ruined apple pile in tears",
            sidebar=_sb("NIGHT", 0, 92, 66), mood="sad",
        ),
        look_up_spot(
            "v005", [1.0, 0.0, 4.2], APPLE_CANOPY_PT,
            set_name="square-night", dur=64, prop_item="golden_apple",
            face_before="wrinkle_tear", face_spot="manic_kid",
            card="#005 spots one last glowing apple high in the dark tree",
            sidebar=_sb("NIGHT", 1, 94, 64), mood="tense",
        ),
        stomp_tree_drop(
            "v005", [2.0, 0.0, 2.3], [2.0, 1.2, 1.5],
            item="golden_apple", drop_from=APPLE_CANOPY_PT, drop_land=APPLE_LAND_PT,
            set_name="square-night", dur=68,
            card="#005 stomps the tree in the dark — last apple falls!",
            sidebar=_sb("NIGHT", 1, 96, 68), mood="tense",
        ),
        chase_sprint(
            "v005", [-3.2, 0.0, 3.2], [4.6, 0.0, 3.4],
            "golem", [-5.8, 0.0, 3.6], [1.8, 0.0, 3.6],
            item_held="golden_apple", set_name="market-alley", dur=70,
            card="Iron golem chases #005 out of the alley!",
            toast=sim_toast("RUN!", "Golem woke up", kind="goal", f=10, to=64),
            sidebar=_sb("NIGHT", 1, 99, 70), mood="tense",
        ),
        anvil_bonk_drop(
            "v004", [0.8, 0.0, 3.6], drop_item="anvil",
            set_name="square-night", dur=64,
            face_before="derp_bandaid", face_bonk="dizzy_grin",
            card="Karma anvil drops right on prankster #004!",
            toast=sim_toast("BONK!", "Karma hit #004", kind="challenge", f=28, to=60),
            sidebar=_sb("NIGHT", 1, 100, 64), mood="playful",
        ),
        # --- ACT 4: Sunrise Payoff & Loop ---
        pickup_and_eat(
            "v001", [0.9, 0.0, 4.2], APPLE_LAND_PT,
            item="golden_apple", set_name="square-day", dur=76,
            card="At sunrise #001 recovers the golden apple",
            sidebar=_sb("DAY 2", 2, 10, 76), mood="playful",
        ),
        payoff_share(
            "v001", [0.2, 0.0, 3.6], "v002", [2.1, 0.0, 3.6],
            item="apple", set_name="square-day", dur=78,
            card="#001 shares an apple with #002 — truce!",
            toast=sim_toast("Challenge Complete!", "Shared the last apple", kind="challenge", f=28, to=74),
            sidebar=_sb("DAY 2", 2, 0, 78), mood="playful",
        ),
        woods_peek_idea(
            "v003", WOODS_PEEK_SPOT, [1.2, 1.2, 3.6],
            eater="v001", eater_pos=[0.8, 0.0, 3.6], eater_item="apple",
            set_name="square-day", dur=72,
            card="Out in the woods #003 sees it and smirks — loop!",
            toast=sim_toast("Again?!", "#003 is plotting...", kind="advancement", f=36, to=68),
            sidebar=_sb("DAY 2", 2, 5, 72), mood="playful",
        ),
    ]
    # Add fade-out on the very last shot for a clean loop cut back to Shot 01
    shots[-1].raw["fadeBlack"] = [[0, 0.0], [shots[-1].dur - 22, 0.0], [shots[-1].dur - 1, 1.0]]
    build_simulation(proj_dir, shots, title="ORCHARD CHAOS")


if __name__ == "__main__":
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "projects" / "_sim_preview"
    build_sets(p)
    build_autokey(p)
