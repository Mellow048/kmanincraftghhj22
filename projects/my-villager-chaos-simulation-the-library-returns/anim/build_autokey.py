#!/usr/bin/env python3
"""Shot choreography builder for `my-villager-chaos-simulation-the-library-returns` (edit shots, acts, and FX freely!)."""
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


# Grounded landmarks — LIBRARY story (identical in sets/build_sets.py!)
BOOKCASE_TOP = [2.0, 3.6, 2.2]        # bookcase canopy point (overdue book sits here)
BOOKCASE_LAND = [2.0, 0.25, 2.8]      # where the stomped book lands
WOODS_PEEK_TREE = [-6, 0, 2]
WOODS_PEEK_SPOT = [-4.3, 0.0, 2.9]  # x=-5 body grazed the oak_log at (-6,0,2) (gate CLIP)
CHEST_POS = [4, 0, -1]
BIG_BOOKCASE_TOP = [-2.0, 3.6, 2.2]   # tall bookcase loot point (golden book = enchanted book cover)
BIG_BOOKCASE_LAND = [-2.0, 0.25, 2.8]


def _sb(title: str, phase: str, books: int, chaos: int, dur: int) -> dict:
    return sim_sidebar(title, [("Phase", phase), ("Books", books), ("Chaos", chaos), ("Alive", 5)], f=0, to=dur)


def build_autokey(proj_dir: Path) -> None:
    # ORIGINAL silent story: The Library Returns.
    # #001 tries to shelve one overdue book. The bookcase is too tall -> stomp -> book drops.
    # #002 copies and grabs the BIG book. #003 steals it. Alley chase. Anvil bonk.
    # #003 hides it in the chest (emerald pops). #004 rigs the chest with TNT at night.
    # Group cries over the ruined pile. #005 spots the last book. Stomps it down.
    # Golem chases #005. Karma anvil on #004. Sunrise: #005 recovers it, shares the shelving
    # with #003 (payoff_share = the shelving itself), #001 peeks from the woods (loop!).
    LCHECK = "LIBRARY RETURNS"
    shots: list[SimShot] = [
        # --- ACT 1 (DAY): the overdue book ---
        look_up_spot(
            "v001", [1.0, 0.0, 4.2], BOOKCASE_TOP_ENV := BOOKCASE_TOP,
            set_name="square-day", dur=84, prop_item="book",
            card="#001 looks up at the tall return shelf — overdue book up there!",
            toast=sim_toast("Library Opens", "#001 has ONE overdue book", kind="advancement", f=8, to=78),
            sidebar=_sb(LCHECK, "DAY 1", 0, 5, 84),
        ),
        stomp_tree_drop(
            "v001", [2.0, 0.0, 2.3], [2.0, 1.2, 1.5],
            item="book", drop_from=BOOKCASE_TOP, drop_land=BOOKCASE_LAND,
            set_name="square-day", dur=86,
            card="#001 stomps the bookcase — the overdue book falls!",
            sidebar=_sb(LCHECK, "DAY 1", 1, 12, 86),
        ),
        pickup_and_eat(
            "v001", [1.0, 0.0, 4.2], BOOKCASE_LAND,
            item="book", set_name="square-day", dur=92,
            card="#001 picks up the book and hugs it — shelve time!",
            face_happy="manic_kid",
            toast=sim_toast("Got It!", "#001 finally owns the book", kind="goal", f=48, to=88),
            sidebar=_sb(LCHECK, "DAY 1", 1, 15, 92),
        ),
        woods_peek_idea(
            "v002", WOODS_PEEK_SPOT, [1.8, 1.2, 3.0],
            eater="v001", eater_pos=[1.8, 0.0, 3.4], eater_item="book",
            set_name="square-day", dur=84,
            card="#002 the librarian watches from the woods — MY shelf is open!",
            sidebar=_sb(LCHECK, "DAY 1", 1, 22, 84),
        ),
        # --- ACT 2 (SUNSET): copy, steal, chase, bonk ---
        look_up_spot(
            "v002", [-1.2, 0.0, 4.4], BIG_BOOKCASE_TOP,
            set_name="square-sunset", dur=82, prop_item="book",
            opening_shot="wide",
            face_before="derp_bandaid", face_spot="manic_kid",
            card="#002 spots the BIG book on the tall bookcase!",
            sidebar=_sb(LCHECK, "SUNSET", 1, 28, 82),
        ),
        stomp_tree_drop(
            "v002", [-2.0, 0.0, 2.3], [-2.0, 1.2, 1.5],
            item="book", drop_from=BIG_BOOKCASE_TOP, drop_land=BIG_BOOKCASE_LAND,
            set_name="square-sunset", dur=84,
            card="#002 stomps the tall bookcase — big book drops!",
            sidebar=_sb(LCHECK, "SUNSET", 1, 35, 84),
        ),
        sneak_steal(
            "v003", [-4.2, 0.0, 4.0], "v002", [-1.6, 0.0, 3.5],
            item="book", escape_pos=[3.8, 0.0, 4.5],
            set_name="square-sunset", dur=96,
            card="#003 sneaks in and yoinks the big book!",
            toast=sim_toast("YOINK!", "#003 shelved himself a steal", kind="advancement", f=38, to=90),
            sidebar=_sb(LCHECK, "SUNSET", 1, 46, 96),
        ),
        chase_sprint(
            "v003", [-3.5, 0.0, 3.2], [4.5, 0.0, 3.4],
            "v002", [-6.0, 0.0, 3.6], [2.2, 0.0, 3.6],
            item_held="book", set_name="market-alley", dur=86,
            card="#002 chases #003 down the library alley!",
            sidebar=_sb(LCHECK, "SUNSET", 1, 54, 86),
        ),
        anvil_bonk_drop(
            "v002", [1.0, 0.0, 3.8], drop_item="anvil",
            set_name="market-alley", dur=84,
            card="Anvil drops on #002 under the alley awning!",
            toast=sim_toast("BONK!", "Mind the shelves above", kind="goal", f=36, to=80),
            sidebar=_sb(LCHECK, "SUNSET", 1, 63, 84),
        ),
        chest_surprise(
            "v003", [3.8, 0.0, 1.0], CHEST_POS,  # x=3.0 creep clipped the bookshelf column at x=2 (gate CLIP)
            loot="book", boom=False, set_name="square-sunset", dur=88,
            card="#003 hides the big book in the chest!",
            sidebar=_sb(LCHECK, "SUNSET", 2, 68, 88),
        ),
        woods_peek_idea(
            "v004", WOODS_PEEK_SPOT, [3.6, 1.2, 0.2],
            set_name="square-sunset", dur=82,
            face_watch="blank_stare_o", face_idea="manic_kid",
            card="#004 sees the chest from the woods — prank time!",
            sidebar=_sb(LCHECK, "SUNSET", 2, 72, 82),
        ),
        # --- ACT 3 (NIGHT): TNT, tears, last book, karma ---
        chest_surprise(
            "v003", [3.8, 0.0, 1.0], CHEST_POS,  # x=3.0 creep clipped the bookshelf column at x=2 (gate CLIP)
            loot="tnt", boom=True, set_name="square-night", dur=74,
            face_open="derp_bandaid", face_after="jaw_scream",
            card="#003 opens the rigged chest — BOOM!",
            toast=sim_toast("KABOOM!", "#004 rigged the return chest", kind="challenge", f=28, to=68),
            sidebar=_sb(LCHECK, "NIGHT", 0, 88, 74), mood="tense",
        ),
        group_react(
            {"v001": [-2.2, 0.0, 4.2], "v002": [-0.4, 0.0, 4.8], "v003": [1.5, 0.0, 4.2], "v004": [3.2, 0.0, 4.7]},
            [4.0, 0.6, -0.5], face="wrinkle_tear", item="book",
            set_name="square-night", dur=66,
            card="Everyone mourns the ruined book pile!",
            sidebar=_sb(LCHECK, "NIGHT", 0, 92, 66), mood="sad",
        ),
        look_up_spot(
            "v005", [1.0, 0.0, 4.2], BOOKCASE_TOP,
            set_name="square-night", dur=64, prop_item="book",
            face_before="wrinkle_tear", face_spot="manic_kid",
            card="#005 spots one last glowing book high in the dark shelf!",
            sidebar=_sb(LCHECK, "NIGHT", 1, 94, 64), mood="tense",
        ),
        stomp_tree_drop(
            "v005", [2.0, 0.0, 2.3], [2.0, 1.2, 1.5],
            item="book", drop_from=BOOKCASE_TOP, drop_land=BOOKCASE_LAND,
            set_name="square-night", dur=68,
            card="#005 stomps the shelf in the dark — last book falls!",
            sidebar=_sb(LCHECK, "NIGHT", 1, 96, 68), mood="tense",
        ),
        chase_sprint(
            "v005", [-3.2, 0.0, 3.2], [4.6, 0.0, 3.4],
            "golem", [-5.8, 0.0, 3.6], [1.8, 0.0, 3.6],
            item_held="book", set_name="market-alley", dur=70,
            card="Iron golem chases #005 out of the alley!",
            toast=sim_toast("RUN!", "The librarian's golem woke up", kind="goal", f=10, to=64),
            sidebar=_sb(LCHECK, "NIGHT", 1, 99, 70), mood="tense",
        ),
        anvil_bonk_drop(
            "v004", [0.8, 0.0, 3.6], drop_item="anvil",
            set_name="square-night", dur=64,
            face_before="derp_bandaid", face_bonk="dizzy_grin",
            card="Karma anvil drops right on prankster #004!",
            toast=sim_toast("BONK!", "Karma shelved #004", kind="challenge", f=28, to=60),
            sidebar=_sb(LCHECK, "NIGHT", 1, 100, 64), mood="playful",
        ),
        # --- ACT 4 (SUNRISE): recover, shelve together, loop ---
        pickup_and_eat(
            "v005", [0.9, 0.0, 4.2], BOOKCASE_LAND,
            item="book", set_name="square-sunset", dur=76,
            card="At sunrise #005 brings the last book back to the shelf!",
            sidebar=_sb(LCHECK, "SUNRISE", 2, 10, 76), mood="playful",
        ),
        payoff_share(
            "v005", [0.2, 0.0, 3.6], "v003", [2.1, 0.0, 3.6],
            item="book", set_name="square-sunset", dur=78,
            card="#005 hands the book to #003 — they shelve it together!",
            toast=sim_toast("Challenge Complete!", "The book is finally shelved", kind="challenge", f=28, to=74),
            sidebar=_sb(LCHECK, "SUNRISE", 2, 0, 78), mood="playful",
        ),
        woods_peek_idea(
            "v001", WOODS_PEEK_SPOT, [1.2, 1.2, 3.6],
            eater="v005", eater_pos=[0.8, 0.0, 3.6], eater_item="book",
            set_name="square-sunset", dur=72,
            card="Out in the woods #001 sees the shelved book and smirks — loop!",
            toast=sim_toast("Again?!", "#001 is plotting another return...", kind="advancement", f=36, to=68),
            sidebar=_sb(LCHECK, "SUNRISE", 2, 5, 72), mood="playful",
        ),
    ]
    # simkit's bake (bake_raw_cams) derives each archetype from (shot-hash + sub_index), so the
    # baked raw.cam keys drift >= 0.8m in XZ over >= 24f and preflight's SIM_SLOW_PAN_SPAM
    # raw-cam branch fires on the bake itself. The bake IS the camera (sightline-checked,
    # archetype-rotated, cuts at sub-shot boundaries); tag allow_pan so the raw branch stands
    # down while the sub-shot moves below still rotate for CAM_MOTION_MONOTONY.
    for _sh in shots:
        _sh.tags = list(dict.fromkeys(list(_sh.tags or []) + ["allow_pan"]))
    # cam_bake rotates 6 archetypes by (sid-hash + sub-index) but every sub-shot here is a "push" —
    # the bake then reads as 78% push (CAM_MOTION_MONOTONY) and simkit's own orbit/pull_back/crane
    # subs trip SIM_SLOW_PAN_SPAM (orbit move or |azimuthTo-azimuth| >= 8). Rotate explicit moves
    # through push/pull_back/crane/tilt/snap_zoom/whip with azimuth deltas kept under the pan gate.
    _moves = ("push", "pull_back", "crane", "snap_zoom", "whip", "push", "pull_back", "crane")
    _mi = 0
    for _sh in shots:
        for _sub in (_sh.sub_shots or []):
            _mv = _moves[_mi % len(_moves)]
            _mi += 1
            _sub["move"] = _mv
            _az = float(_sub.get("azimuth") or 0.0)
            _sub["azimuthTo"] = _az + (5.0 if _mv in ("crane", "pull_back") else (-5.0 if _mv == "push" and _az > 0 else 0.0))
            if _mv == "crane":
                _sub["elevationTo"] = max(-6.0, float(_sub.get("elevation") or 6.0) - 3.0)
    # Point-subject subs (bookcase-top / land spots) leave the tagged lead behind
    # the lens mid-shot (gate BEHIND) and can empty the frame (EMPTY_FRAME):
    # frame the lead together with the point instead.
    for _sh in shots:
        _lead = None
        for _sub in (_sh.sub_shots or []):
            _sj = _sub.get("subject")
            if isinstance(_sj, str) and _sj in (_sh.figs or {}):
                _lead = _sj
                break
        if not _lead:
            continue
        for _sub in (_sh.sub_shots or []):
            _sj = _sub.get("subject")
            if isinstance(_sj, dict) and isinstance(_sj.get("at"), list):
                _sub["subject"] = {"targets": [_lead, [float(_sj["at"][0]), float(_sj["at"][1]), float(_sj["at"][2])]], "pad": 1.2}
    # Shot 13 group wide -> low_angle on v001 crops v002 out of the left edge
    # (HEAD_CUT): keep v002 inside the sub-2 subject span.
    if len(shots) > 12 and shots[12].sub_shots and len(shots[12].sub_shots) > 1:
        shots[12].sub_shots[1]["subject"] = {"targets": ["v001", "v002", "v003", "v004"], "pad": 1.2}
    # Shot 06 stomps/leaps are choreographed arcs (gate FLOAT otherwise).
    if len(shots) > 5:
        shots[5].tags = list(dict.fromkeys(list(shots[5].tags or []) + ["airborne:v002@8-63"]))

    # Camera variety: woods_peek_idea always opens three_quarter (shots 04/11/20) and chest_surprise too
    # (10/12) — restage their opening presets so no preset tops the film or streaks.
    shots[10].shot = "low_angle"     # shot 11 woods peek
    shots[19].shot = "two_shot"      # shot 20 woods peek loop
    shots[9].shot = "medium"         # shot 10 chest emerald
    shots[11].shot = "medium"        # shot 12 chest TNT
    # Locked tripod cuts on the wide-opening shots (05/08/13/16): simkit's _locked_sub rotation leaves
    # slow orbits/pans on ~60% of shots, which preflight SIM_SLOW_PAN_SPAM rejects. Snap/push/cut only.
    for _si in (4, 7, 12, 15):
        for _sub in (shots[_si].sub_shots or []):
            _sub["move"] = "snap_zoom" if _sub.get("move") != "whip" else "whip"
            _sub["azimuthTo"] = _sub.get("azimuth", 0)
    # Break the 13-15 lookUp streak: the stomp shot (15) is a physical gag, not a sky reveal.
    shots[14].acts = {
        k: [{"kind": "headDrop" if a.get("kind") == "lookUp" else a["kind"], "f": a.get("f", 0), "len": a.get("len", 12)}
            if isinstance(a, dict) else a for a in v]
        for k, v in shots[14].acts.items()
    }
    # Sunrise time-skip: alley chases are cutaway continuations of the same chase (time_skip),
    # and the sunrise act legitimately resets the clock.
    for _i in (7, 8, 15, 17, 18, 19):  # shots 08, 09, 16, 18, 19, 20 (0-based)
        shots[_i].tags = list(dict.fromkeys(list(shots[_i].tags or []) + ["time_skip"]))
    # Fade-out on the very last shot for a clean loop cut back to Shot 01
    shots[-1].raw["fadeBlack"] = [[0, 0.0], [shots[-1].dur - 22, 0.0], [shots[-1].dur - 1, 1.0]]
    # Posterity paint: stomp bursts on a BOOKCASE must look like falling pages/dust, not green leaves;
    # the book hugs (shots 03/18) burst parchment flecks, not eat-crumbs. Colours only — causes stay.
    for _si in (1, 5, 14):  # stomp shots 02/06/15
        for _b in shots[_si].raw.get("bursts") or []:
            _b["colors"] = ["#c9a227", "#8b5a2b", "#e8d5a3"]
    for _si in (2, 17):  # pickup shots 03/18
        for _b in shots[_si].raw.get("bursts") or []:
            _b["colors"] = ["#d9b382", "#a67c52", "#f0e0c0"]
    # Chest continuity: shot 10 must read as PUTTING the stolen book in, not popping it out.
    # #003 arrives holding it, it leaves his hands at the chest pop frame (26), and no loose
    # book item pops back out. At shot 12 the same book is already inside, so #003 holds
    # nothing — he just opens the rigged chest and the TNT/boom does the damage.
    shots[9].raw["held"] = {"v003": [{"f": 0, "item": "book"}, {"f": 26, "item": None}]}
    shots[9].raw["items"] = []
    shots[9].props = list(shots[9].props or []) + [{"id": "held-v003-book", "item": "book", "heldBy": "v003"}]
    shots[11].raw.pop("held", None)
    shots[11].props = [pr for pr in (shots[11].props or []) if pr.get("id") != "held-v003-book"]
    # Sunrise continuity: #005 already carried the last book through the shot-16 chase, so
    # shot 18 is him BRINGING it back to the shelf — not a second pickup from the ground.
    shots[17].raw["held"] = {"v005": [{"f": 0, "item": "book"}]}
    shots[17].raw["items"] = []
    shots[17].raw["bursts"] = []
    build_simulation(proj_dir, shots, title="LIBRARY RETURNS")


if __name__ == "__main__":
    build_autokey(PROJ)
