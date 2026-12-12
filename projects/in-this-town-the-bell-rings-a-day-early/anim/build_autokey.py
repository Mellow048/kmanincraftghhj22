#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-bell-rings-a-day-early` (44 shots, ~100 s).

The rule: a bell that rings a day early is a warning. The town replaced its stone bell
with a brass one that rings exactly on time, so when a storm swelled nine doors shut on
East Lane, the bell had nothing to say. A boy digs the old bell out of the frost and
rings it a day early, and the doors let go.

Blocking discipline (docs/retention + AGENTS.md, enforced by safecraft/preflight/mcq):
  - one set per block of <= 3 shots, and a set is never visited twice (15 blocks, 5 sets)
  - everyone from the previous shot inside a block is re-declared, framed or 'ignore'd
  - a figure who has to move > 0.9 m inside a block walks there; nothing teleports
  - whoever reaches at something has 'facing' derived from the target, never guessed
  - the narration names the thing, and the camera is on that thing (door, bell, frost)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402

CAST = {
    "hero": {"mob": "player", "skin": "wide/itt_kid", "h": 1.8},
    "sis": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
    "keeper": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
    "mayor": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "vil1": {"mob": "villager", "type": "plains", "prof": "butcher", "h": 1.95},
    "vil2": {"mob": "villager", "type": "plains", "prof": "farmer", "h": 1.95},
    "vil3": {"mob": "villager", "type": "plains", "prof": "librarian", "h": 1.95},
    "vil4": {"mob": "villager", "type": "plains", "prof": "cleric", "h": 1.95},
}


def main() -> None:
    spots = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
    anchors = json.loads((PROJ / "sets" / "anchors.json").read_text(encoding="utf-8"))
    shot_sets = anchors["shotSets"]

    bell_old = spots["bell"]            # stone bell, old belfry
    bell_night = spots["bell_night"]    # the same stone bell in the night square
    bell_new = spots["bell_new"]        # brass bell, reborn belfry
    bell_brass = spots["bell_brass"]    # brass bell at the festival
    shop = spots["shop_door"]           # the keeper's step (day square)
    shop_night = spots["shop_night"]
    her_door = spots["her_door"]        # [-6, 0, 2]
    doors = spots["doors"]
    cart = spots["cart"]
    stone_bell = spots["stone_bell"]    # where the frost left it
    stone_night = spots["stone_night"]
    post = spots["post"]
    mast = spots["mast"]          # the mast the stone bell is hung on again
    ring_at = spots["ring_at"]
    stone_bell_night = spots["stone_night"]
    alley = spots["alley"]

    sb = ShotBuilder("in-this-town", cast=CAST, default_set=shot_sets["01"])
    _add_shot = sb.add_shot

    # ---------------------------------------------------------------- tracking
    state: dict = {"block": None, "figs": (), "spirit": {}, "past_cast": set()}
    walk_end: dict = {}

    def tag(kw: dict, item: str) -> None:
        tags = kw.setdefault("raw", {}).setdefault("tags", [])
        if item not in tags:
            tags.append(item)

    def add_shot(sid: str, *, cast_to=None, **kw) -> None:
        set_name = shot_sets[sid]
        kw["set_name"] = set_name
        block = f"{sid}:{set_name}"
        same_block = state["block"] is not None and state["block"].endswith(f":{set_name}") \
            and sid_before(sid, state["block"])
        if not same_block and state["block"] is not None:
            # a brand new location: whoever is on screen is the cast of this block
            state["past_cast"] |= set(state["figs"])
            state["figs"] = ()
        state["block"] = block

        figs = kw.setdefault("figs", {})

        # everyone still on this location is visible. Unframed ones hold their mark.
        for fid in (state["figs"] if same_block else ()):
            if fid in figs:
                continue
            figs[fid] = {"at": "prev"}
            tag(kw, f"ignore:{fid}")

        # a walker who is only there for a moment must not be re-used from the shot before
        for fid, fig in figs.items():
            if fig.get("at") == "prev" and fid not in state["figs"]:
                raise SystemExit(f"shot {sid}: '{fid}' says prev but was not in the shot before")

        # position bookkeeping, then send anyone who jumped on foot instead
        if same_block:
            for fid, fig in figs.items():
                if "walk" in fig or fig.get("at") == "prev" or not isinstance(fig.get("at"), list):
                    continue
                prev_end = walk_end.get(fid)
                if isinstance(prev_end, list):
                    hop = math.hypot(fig["at"][0] - prev_end[0], fig["at"][2] - prev_end[2])
                    if hop > 0.9:
                        fig["walk"] = {"via": [prev_end, fig["at"]], "start": 0,
                                       "speed": round(min(0.22, max(0.06, hop / 46)), 3)}
                        del fig["at"]

        # a reach/point/knock at a thing means the body must face that thing
        for fid, fig in figs.items():
            pos = fig.get("at")
            if not isinstance(pos, list):
                pos = (fig.get("walk", {}).get("via") or [None])[-1] or walk_end.get(fid)
            if not isinstance(pos, list):
                continue
            for act in (kw.get("acts") or {}).get(fid, []):
                tgt = act.get("target")
                if not tgt or not isinstance(tgt, list):
                    continue
                fig["facing"] = round(math.degrees(math.atan2(-(tgt[0] - pos[0]), tgt[2] - pos[2])))
                break

        state["figs"] = tuple(figs)
        for fid, fig in figs.items():
            end = fig.get("at") or (fig.get("walk", {}).get("via") or [None])[-1]
            if isinstance(end, list):
                walk_end[fid] = end

        _add_shot(sid, **kw)

    def sid_before(sid: str, block: str) -> bool:
        return int(sid) == int(block.split(":")[0]) + 1

    def at(spot: list, dy: float = 0.0) -> list:
        return [float(spot[0]), float(spot[1]) + dy, float(spot[2])]

    def door_leaves(i: int, *, crack=0, hits=None, amount=0.0):
        """One wooden door on East Lane, in the frame its own house owns."""
        x, _, z = doors[i]
        return {"at": [x, 0, z], "hinge": "+x", "opens": "+z", "crack": crack,
                **({"hits": hits} if hits else {}), "open": [[0, amount]]}

    # ============================================================ 01-03  THE RULE
    # 01 — the rule, on screen in the first frame, under the bell that keeps it.
    add_shot(
        "01", subject={"at": bell_old, "h": 4.0, "w": 5.0},
        shot="wide", fov=50, azimuth=-12, azimuth_to=0, elevation=4, min_d=9.5,
        card="Purpose=the rule, frame 0 | Size=wide | Continuity=the square, morning",
        figs={
            "hero": {"at": [-4.0, 0.0, 8.2], "facing": 0, "look": "cam"},
            "keeper": {"at": [-1.6, 0.0, 9.0], "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 48}, {"kind": "point", "f": 20, "target": bell_old, "len": 18}],
            "keeper": [{"kind": "nod", "f": 42, "n": 2}],
        },
        raw={"bells": [{"at": bell_old, "rings": [34], "swing": 0.7}]},
    )

    # 02 — the rule has a reason, and the reason is weather.
    add_shot(
        "02", subject="hero", shot="face_closeup",
        fov=38, azimuth=-6, azimuth_to=4, elevation=2,
        card="Purpose=the consequence up front | Size=CU | Continuity=hero, tower behind",
        figs={
            "hero": {"at": "prev", "facing": 0, "look": "cam"},
            "keeper": {"at": "prev", "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 60}, {"kind": "expr", "f": 32, "expr": "worried"}],
            "keeper": [{"kind": "handsBehindBack", "f": 0, "len": 40}],
        },
        raw={"tags": ["ignore:keeper"],
              "storm": [[8, 0.3], [30, 0.55]]},
    )

    # 03 — the stakes: a warning nobody gets.
    add_shot(
        "03", subject="hero", shot="low_angle",
        fov=40, azimuth=8, azimuth_to=-4, elevation=-8,
        card="Purpose=the stakes named | Size=low CU | Continuity=his own words land on him",
        figs={
            "hero": {"at": "prev", "facing": 0, "look": "cam"},
            "keeper": {"at": "prev", "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 56}, {"kind": "headShake", "f": 40}],
        },
        raw={"tags": ["ignore:keeper"],
              "storm": [[0, 0.4], [30, 0.2]]},
    )

    # ============================================================ 04-06  THE NEW BELL
    # 04 — last spring, the mayor took the old bell down.
    add_shot(
        "04", subject={"at": [-1.0, 8.0, -2.0], "h": 4.0, "w": 4.0},
        shot="low_angle", fov=46, azimuth=-16, azimuth_to=-4, elevation=-14, min_d=8.5,
        card="Purpose=the change | Size=low insert | Continuity=rebuilt tower, empty belfry",
        figs={
            "mayor": {"at": [-2.0, 0.0, 7.4], "look": "cam"},
            "keeper": {"at": [-8.6, 0.0, 9.4], "look": "mayor"},
            "hero": {"at": [-6.0, 0.0, 10.2], "facing": -8, "look": "mayor"},
        },
        acts={
            "mayor": [{"kind": "talk", "f": 0, "len": 56}, {"kind": "armsUp", "f": 24}],
            "keeper": [{"kind": "headDrop", "f": 44, "len": 10}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={"tags": ["ignore:keeper", "ignore:hero"]},
    )

    # 05 — he hung a brass one so it would be on time.
    add_shot(
        "05", subject={"at": bell_new, "h": 2.4, "w": 2.4},
        shot="prop_closeup", fov=34, azimuth=14, azimuth_to=2, elevation=-6, min_d=5.5,
        card="Purpose=the brass bell | Size=insert | Continuity=it hangs where the stone one was",
        figs={
            "mayor": {"at": "prev", "look": "cam"},
            "keeper": {"at": "prev", "look": "cam"},
            "hero": {"at": "prev", "look": "cam"},
        },
        acts={
            "mayor": [{"kind": "point", "f": 4, "target": bell_new, "len": 22}, {"kind": "talk", "f": 0, "len": 54}],
            "hero": [{"kind": "lookUp", "f": 6}],
        },
        raw={"tags": ["ignore:keeper", "ignore:hero"],
              "glints": [{"actor": "mayor", "f": 22, "kind": "joy"}]},
    )

    # 06 — it was very shiny, and it rang exactly at noon.
    add_shot(
        "06", subject="mayor", shot="three_quarter",
        fov=40, azimuth=-12, azimuth_to=-2, elevation=4,
        card="Purpose=the proud man with the fake | Size=MS 3/4 | Continuity=in front of his hall",
        figs={
            "mayor": {"at": "prev", "facing": 0, "look": "cam"},
            "keeper": {"at": "prev", "look": "mayor"},
            "hero": {"at": "prev", "look": "mayor"},
        },
        acts={
            "mayor": [{"kind": "talk", "f": 0, "len": 56}, {"kind": "brushShoulder", "f": 36}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={"tags": ["ignore:keeper", "ignore:hero"],
              "bells": [{"at": bell_new, "rings": [42], "swing": 0.5}]},
    )

    # ============================================================ 07-09  THE KEEPER
    # 07 — the keeper tells him the rule on his shop step.
    add_shot(
        "07", subject="keeper", shot="over_shoulder",
        fov=44, azimuth=-14, azimuth_to=-2, elevation=8, min_d=4.2,
        card="Purpose=the rule gets its reason | Size=OTS | Continuity=keeper's step",
        figs={
            "keeper": {"at": [shop[0], 0.0, 4.2], "look": "hero"},
            "hero": {"at": [-4.6, 0.0, 7.8], "facing": 178, "look": "keeper"},
        },
        acts={
            "keeper": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "point", "f": 16, "target": bell_old, "len": 20}],
            "hero": [{"kind": "nod", "f": 36, "n": 2}],
        },
    )

    # 08 — a bell that is never early is only a clock.
    add_shot(
        "08", subject={"at": bell_old, "h": 3.0, "w": 4.0},
        shot="high_angle", fov=48, azimuth=18, azimuth_to=4, elevation=16, min_d=8.0,
        card="Purpose=the sentence that lands | Size=high wide | Continuity=bell over both of them",
        figs={
            "keeper": {"at": "prev", "look": "hero"},
            "hero": {"at": "prev", "facing": 178, "look": "cam"},
        },
        acts={
            "keeper": [{"kind": "talk", "f": 0, "len": 58}],
            "hero": [{"kind": "lookUp", "f": 32}, {"kind": "expr", "f": 46, "expr": "worried"}],
        },
    )

    # 09 — I was small then. I did not understand him.
    add_shot(
        "09", subject="hero", shot="reaction_closeup",
        fov=36, azimuth=4, azimuth_to=-4, elevation=2,
        card="Purpose=the boy before it matters | Size=CU | Continuity=same step",
        figs={
            "keeper": {"at": "prev", "look": "hero"},
            "hero": {"at": "prev", "facing": 178, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "headShake", "f": 40},
                     {"kind": "expr", "f": 0, "expr": "neutral"}],
            "keeper": [{"kind": "handsBehindBack", "f": 0, "len": 40}],
        },
        raw={"tags": ["ignore:keeper"]},
    )

    # ============================================================ 10-12  THE STORM
    # 10 — the storm comes on the day it said it would.
    add_shot(
        "10", subject={"at": [-6.0, 2.0, 2.0], "h": 4.0, "w": 12.0},
        shot="wide", fov=52, azimuth=-10, azimuth_to=2, elevation=6, min_d=10.0,
        card="Purpose=the storm is the villain | Size=wide | Continuity=East Lane, rain",
        figs={
            "hero": {"at": [-6.0, 0.0, 9.2], "facing": 0, "look": "cam"},
            "sis": {"at": [-4.6, 0.0, 8.6], "facing": -8, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "lookUp", "f": 12, "len": 28}],
            "sis": [{"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={"storm": {"keys": [[0, 0.6], [26, 1.0]]},
              "bolts": [{"f": 8, "to": [14.0, 5.0, 0.0]}]},
    )

    # 11 — nine doors swelled shut in the rain.
    add_shot(
        "11", subject={"at": [her_door[0], 1.2, her_door[2]], "h": 2.2, "w": 3.4},
        shot="medium", fov=42, azimuth=-14, azimuth_to=-2, elevation=4, min_d=5.0,
        card="Purpose=the door she is behind | Size=MS | Continuity=her door, swollen shut",
        figs={
            "hero": {"at": "prev", "look": "cam"},
            "sis": {"at": "prev", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 52},
                     {"kind": "press", "f": 22, "target": [her_door[0], 1.0, her_door[2]], "len": 14}],
            "sis": [{"kind": "headShake", "f": 32}],
        },
        raw={"storm": {"keys": [[0, 0.9]]},
              "doors": [door_leaves(1, crack=1)]},
    )

    # 12 — my sister was behind the fourth one.
    add_shot(
        "12", subject="sis", shot="low_angle",
        fov=38, azimuth=6, azimuth_to=-6, elevation=-8,
        card="Purpose=she is the stake | Size=low CU | Continuity=she is the one inside",
        figs={
            "hero": {"at": "prev", "look": "sis"},
            "sis": {"walk": {"via": [[-4.6, 0.0, 8.6], [-6.0, 0.0, 6.4]], "start": 0, "speed": 0.09},
                    "facing": 0, "look": "cam"},
        },
        acts={
            "sis": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "press", "f": 26, "target": [her_door[0], 1.0, her_door[2]], "len": 12}],
            "hero": [{"kind": "headDrop", "f": 36, "len": 10}],
        },
        raw={"tags": ["ignore:hero"],
              "storm": {"keys": [[0, 0.75]]},
              "doors": [door_leaves(1, crack=1)]},
    )

    # ============================================================ 13-15  ON TIME
    # 13 — the brass bell rang at noon, right on time.
    add_shot(
        "13", subject={"at": bell_new, "h": 2.6, "w": 2.6},
        shot="prop_closeup", fov=34, azimuth=-12, azimuth_to=-2, elevation=-4, min_d=6.0,
        card="Purpose=on time means on time | Size=insert | Continuity=the square at noon",
        figs={
            "hero": {"at": [-4.0, 0.0, 8.6], "facing": 0, "look": "cam"},
            "mayor": {"at": [3.0, 0.0, 9.2], "look": "cam"},
            "vil1": {"at": [-10.0, 0.0, 9.6], "look": "cam"},
        },
        acts={
            "hero": [{"kind": "lookUp", "f": 0, "len": 20}, {"kind": "expr", "f": 22, "expr": "worried"}],
            "mayor": [{"kind": "armsCrossed", "f": 0, "len": 40}],
        },
        raw={"tags": ["ignore:mayor", "ignore:vil1"],
              "bells": [{"at": bell_new, "rings": [2, 16], "swing": 1.2}]},
    )

    # 14 — the square was full, and nobody was ready.
    add_shot(
        "14", subject={"targets": [[-4.0, 0.0, 8.6], [3.0, 0.0, 9.2], [-10.0, 0.0, 9.6]]},
        shot="wide", fov=54, azimuth=12, azimuth_to=2, elevation=8, min_d=10.0,
        card="Purpose=the whole town, unprepared | Size=wide | Continuity=square at noon",
        figs={
            "hero": {"at": "prev", "look": "cam"},
            "mayor": {"at": "prev", "look": "cam"},
            "vil1": {"at": "prev", "look": "cam"},
            "vil2": {"at": [7.0, 0.0, 10.0], "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 54}],
            "mayor": [{"kind": "doubleTake", "f": 10}],
            "vil1": [{"kind": "shrug", "f": 22}],
            "vil2": [{"kind": "panicJump", "f": 6}],
        },
        raw={"tags": ["ignore:mayor", "ignore:vil1", "ignore:vil2"]},
    )

    # 15 — a bell on time tells you nothing at all.
    add_shot(
        "15", subject="hero", shot="face_closeup",
        fov=36, azimuth=-4, azimuth_to=4, elevation=2,
        card="Purpose=the thesis | Size=CU | Continuity=hero in the crowd",
        figs={
            "hero": {"at": "prev", "facing": 0, "look": "cam"},
            "mayor": {"at": "prev", "look": "hero"},
            "vil1": {"at": "prev", "look": "cam"},
            "vil2": {"at": "prev", "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 56}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"tags": ["ignore:mayor", "ignore:vil1", "ignore:vil2"]},
    )

    # ============================================================ 16-18  THE MAYOR
    # 16 — I ran to the mayor and told him his bell was late.
    add_shot(
        "16", subject="two:hero,mayor", shot="two_shot",
        fov=44, azimuth=-12, azimuth_to=-2, elevation=6, min_d=4.6,
        card="Purpose=he tries the man who owns the bell | Size=two shot | Continuity=the hall door",
        figs={
            "hero": {"walk": {"via": [[-4.0, 0.0, 8.6], [6.2, 0.0, 8.8]], "start": 0, "speed": 0.15},
                     "facing": 180, "look": "mayor"},
            "mayor": {"at": [9.5, 0.0, 9.4], "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "point", "f": 20, "target": bell_new, "len": 14}],
            "mayor": [{"kind": "expr", "f": 0, "expr": "neutral"}],
        },
        raw={"doors": [{"at": [9, 0, 0], "hinge": "+x", "opens": "+z", "open": [[0, 0.0]]}]},
    )

    # 17 — he said a bell cannot be late. Bells are never late.
    add_shot(
        "17", subject="mayor", shot="dutch",
        fov=40, azimuth=12, azimuth_to=4, elevation=8,
        card="Purpose=his refusal is literal | Size=MS dutch | Continuity=he turns to his door",
        figs={
            "mayor": {"at": "prev", "facing": -96, "look": "cam"},
            "hero": {"at": "prev", "look": "mayor"},
        },
        acts={
            "mayor": [{"kind": "talk", "f": 0, "len": 58}, {"kind": "headShake", "f": 26},
                      {"kind": "reach", "f": 44, "target": [9, 1.0, 0.4], "len": 10}],
            "hero": [{"kind": "expr", "f": 0, "expr": "angry"}],
        },
        raw={"tags": ["ignore:hero"],
              "doors": [{"at": [9, 0, 0], "hinge": "+x", "opens": "+z", "open": [[0, 0.0]]}]},
    )

    # 18 — then he went back into his hall.
    add_shot(
        "18", subject={"at": [9.0, 1.2, 0.4], "h": 2.4, "w": 2.4},
        shot="medium", fov=46, azimuth=8, azimuth_to=-2, elevation=6, min_d=6.0,
        card="Purpose=the door shuts on him | Size=MS | Continuity=the hall door",
        figs={
            "mayor": {"walk": {"via": [[9.5, 0.0, 9.4], [9.4, 0.0, 1.6]], "start": 0, "speed": 0.16},
                      "facing": 180, "look": "cam"},
            "hero": {"at": "prev", "look": "mayor"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 44}, {"kind": "headDrop", "f": 30, "len": 10}],
        },
        raw={"tags": ["ignore:hero"],
              "doors": [{"at": [9, 0, 0], "hinge": "+x", "opens": "+z",
                         "open": [[0, 0.0], [30, 0.0], [40, 0.85]]}]},
    )

    # ============================================================ 19-21  THE PLAN
    # 19 — the keeper on his step, holding the bell's post.
    add_shot(
        "19", subject="keeper", shot="two_shot",
        fov=44, azimuth=-10, azimuth_to=2, elevation=6, min_d=4.4,
        card="Purpose=the way back | Size=two shot | Continuity=keeper's step",
        figs={
            "keeper": {"at": [shop[0], 0.0, 4.2], "look": "hero"},
            "hero": {"at": [-5.2, 0.0, 7.6], "facing": 176, "look": "keeper"},
        },
        acts={
            "keeper": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "present", "f": 10, "len": 26}],
            "hero": [{"kind": "nod", "f": 34, "n": 2}],
        },
    )

    # 20 — the stone bell is still out past the frost.
    add_shot(
        "20", subject={"at": [-12.0, 0.0, -6.0], "h": 4.0, "w": 14.0},
        shot="high_angle", fov=50, azimuth=-6, azimuth_to=4, elevation=22, min_d=10.0,
        card="Purpose=where it is | Size=high wide | Continuity=the town's north edge",
        figs={
            "keeper": {"at": "prev", "look": "cam"},
            "hero": {"at": "prev", "look": "cam"},
        },
        acts={
            "keeper": [{"kind": "point", "f": 2, "target": [-12.0, 0.0, -6.0], "len": 28},
                       {"kind": "talk", "f": 0, "len": 56}],
            "hero": [{"kind": "lookUp", "f": 22}],
        },
        raw={"tags": ["ignore:hero"]},
    )

    # 21 — go and bring it back, and ring it one day early.
    add_shot(
        "21", subject="hero", shot="reaction_closeup",
        fov=36, azimuth=-2, azimuth_to=6, elevation=2,
        card="Purpose=the instruction he takes | Size=CU | Continuity=keeper's step",
        figs={
            "keeper": {"at": "prev", "look": "hero"},
            "hero": {"at": "prev", "facing": 176, "look": "cam"},
        },
        acts={
            "keeper": [{"kind": "talk", "f": 0, "len": 58}],
            "hero": [{"kind": "nod", "f": 16, "n": 2}, {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": 46, "expr": "angry"}],
        },
        raw={"tags": ["ignore:keeper"]},
    )

    # ============================================================ 22-24  THE PROMISE
    # 22 — I put my mouth to the crack in her door.
    add_shot(
        "22", subject={"at": [her_door[0], 1.2, her_door[2]], "h": 2.0, "w": 2.0},
        shot="medium", fov=42, azimuth=-12, azimuth_to=0, elevation=4, min_d=4.6,
        card="Purpose=the promise is made at a shut door | Size=MS | Continuity=storm easing",
        figs={"hero": {"at": [-6.0, 0.0, 6.2], "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 52},
                     {"kind": "reach", "f": 16, "target": [her_door[0], 1.2, her_door[2]], "len": 18}],
        },
        raw={"storm": {"keys": [[0, 0.4]]},
              "doors": [door_leaves(1, crack=1)]},
    )

    # 23 — I told her I would ring it before morning.
    add_shot(
        "23", subject="hero", shot="low_angle",
        fov=38, azimuth=6, azimuth_to=-4, elevation=-8,
        card="Purpose=the promise | Size=low CU | Continuity=his mouth at the crack",
        figs={"hero": {"at": "prev", "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "thumbsUp", "f": 36}],
        },
        raw={"storm": {"keys": [[0, 0.3]]},
              "doors": [door_leaves(1, crack=1)]},
    )

    # 24 — she said hurry; the next storm was one day out.
    add_shot(
        "24", subject={"at": [her_door[0], 1.2, her_door[2]], "h": 2.4, "w": 7.0},
        shot="wide", fov=48, azimuth=6, azimuth_to=-6, elevation=8, min_d=7.0,
        card="Purpose=the clock is a sky | Size=wide | Continuity=East Lane under cloud",
        figs={
            "hero": {"at": "prev", "look": "cam"},
            "sis": {"at": [-4.8, 0.0, 4.0], "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "lookUp", "f": 22}],
            "sis": [{"kind": "press", "f": 8, "target": [her_door[0], 1.2, her_door[2]], "len": 14}],
        },
        raw={"tags": ["ignore:sis"],
              "storm": {"keys": [[0, 0.5], [40, 0.8]]},
              "doors": [door_leaves(1, crack=1)]},
    )

    # ============================================================ 25-27  THE FROST
    # 25 — the frost past town was deep enough to keep a bell.
    add_shot(
        "25", subject={"at": [-12.0, 0.2, -6.0], "h": 3.0, "w": 12.0},
        shot="wide", fov=52, azimuth=-8, azimuth_to=6, elevation=8, min_d=10.0,
        card="Purpose=the journey costs something | Size=wide | Continuity=out past the town, dawn",
        figs={"hero": {"at": [-12.0, 0.0, 2.0], "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "lookUp", "f": 14, "len": 22}],
        },
        raw={"snowfall": True, "storm": {"keys": [[0, 0.5]]}},
    )

    # 26 — I dug it out with my hands and a fence post.
    add_shot(
        "26", subject={"at": [-12.0, 0.3, -6.0], "h": 1.6, "w": 6.0},
        shot="medium", fov=44, azimuth=-12, azimuth_to=0, elevation=-6, min_d=4.6,
        card="Purpose=the work | Size=MS low | Continuity=down in the drift",
        figs={"hero": {"at": "prev", "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "kneel", "f": 6, "len": 34},
                     {"kind": "mine", "f": 14, "len": 24}],
        },
        raw={"snowfall": True, "blockfx": [{"at": [-12.0, 0.0, -4.6]}]},
    )

    # 27 — it weighed more than the whole street.
    add_shot(
        "27", subject="hero", shot="low_angle",
        fov=40, azimuth=10, azimuth_to=0, elevation=-12,
        card="Purpose=the weight | Size=low CU | Continuity=he lifts it out of the drift",
        figs={"hero": {"at": "prev", "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 50}, {"kind": "lift", "f": 14, "len": 22},
                     {"kind": "expr", "f": 0, "expr": "angry"}],
        },
        raw={"snowfall": True,
              "speedlines": {"keys": [[10, 0.0], [26, 0.7], [46, 0.0]], "dir": "down"}},
    )

    # ============================================================ 28-30  DRAG
    # 28 — I dragged it through town on a rope and my back.
    add_shot(
        "28", subject="hero", shot="truck",
        fov=46, azimuth=-20, azimuth_to=0, elevation=6, min_d=4.6,
        card="Purpose=travel shot | Size=MS tracking | Continuity=East Lane, dawn",
        figs={
            "hero": {"walk": {"via": [[-13.0, 0.0, 8.2], [-6.0, 0.0, 8.2]], "start": 0, "speed": 0.14},
                     "facing": -90, "look": "cam"},
            "vil2": {"at": [-2.0, 0.0, 10.0], "look": "hero"},
        },
        acts={
            "hero": [{"kind": "hold", "f": 0, "len": 52, "item": "lead"},
                     {"kind": "expr", "f": 0, "expr": "angry"}],
            "vil2": [{"kind": "doubleTake", "f": 18}],
        },
        raw={"tags": ["ignore:vil2"],
              "held": {"hero": [{"f": 0, "item": "lead"}]}},
    )

    # 29 — the mayor shouted that I would break his bell.
    add_shot(
        "29", subject="two:mayor,hero", shot="two_shot",
        fov=42, azimuth=10, azimuth_to=0, elevation=4, min_d=4.6,
        card="Purpose=the obstacle | Size=two shot | Continuity=the hall step at dawn",
        figs={
            "mayor": {"at": [9.5, 0.0, 8.4], "look": "hero"},
            "hero": {"at": [3.2, 0.0, 8.8], "facing": -90, "look": "mayor"},
        },
        acts={
            "mayor": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "armsUp", "f": 32}],
            "hero": [{"kind": "headShake", "f": 36}],
        },
    )

    # 30 — I told him his bell was already broken.
    add_shot(
        "30", subject="hero", shot="face_closeup",
        fov=36, azimuth=-4, azimuth_to=4, elevation=2,
        card="Purpose=the reframe | Size=CU | Continuity=he does not stop walking",
        figs={
            "mayor": {"at": "prev", "look": "hero"},
            "hero": {"at": "prev", "facing": -90, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "expr", "f": 0, "expr": "angry"},
                     {"kind": "expr", "f": 38, "expr": "happy"}],
        },
        raw={"tags": ["ignore:mayor"]},
    )

    # ============================================================ 31-33  THE RING
    # 31 — I hung the stone bell and rang it, once.
    add_shot(
        "31", subject="hero", shot="medium",
        fov=44, azimuth=-14, azimuth_to=0, elevation=4, min_d=5.2,
        card="Purpose=the act | Size=MS | Continuity=the mast at the edge of the square",
        figs={"hero": {"at": [-1.0, 0.0, 8.4], "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 48}, {"kind": "reach", "f": 14, "target": ring_at, "len": 14},
                     {"kind": "hold", "f": 24, "len": 16, "item": "lead"}, {"kind": "swing", "f": 40, "len": 10}],
        },
        raw={"held": {"hero": [{"f": 0, "item": "lead"}]},
              "bells": [{"at": mast, "rings": [44], "swing": 2.2, "wave": "both", "radius": 8}]},
    )

    # 32 — it rang low and long, like an old man clearing his throat.
    add_shot(
        "32", subject={"at": mast, "h": 2.6, "w": 2.6},
        shot="prop_closeup", fov=34, azimuth=12, azimuth_to=0, elevation=-8, min_d=5.0,
        card="Purpose=the sound made visible | Size=insert | Continuity=the stone bell swinging",
        figs={"hero": {"at": "prev", "facing": 180, "look": "cam"}},
        acts={"hero": [{"kind": "talk", "f": 0, "len": 54}]},
        raw={"bells": [{"at": mast, "rings": [2, 20, 38], "swing": 1.6, "wave": "both", "radius": 9}],
              "waves": [{"cells": [[-2, 3, 6], [-2, 4, 6], [-1, 3, 6]], "f0": 4, "f1": 40,
                         "from": "base", "to": "air", "style": "ghost", "ghostColor": "#cfd6c4",
                         "ghostAlpha": 0.6}]},
    )

    # 33 — nine doors on East Lane came unstuck at once.
    add_shot(
        "33", subject={"at": [-6.0, 1.0, 1.0], "h": 3.0, "w": 16.0},
        shot="wide", fov=54, azimuth=-6, azimuth_to=2, elevation=8, min_d=11.0,
        card="Purpose=the payoff seen from here | Size=wide | Continuity=the lane, doors letting go",
        figs={"hero": {"at": "prev", "look": "cam"}},
        acts={"hero": [{"kind": "talk", "f": 0, "len": 48}]},
        raw={"bells": [{"at": bell_old, "rings": [2], "swing": 1.0, "wave": "both", "radius": 30}],
              "doors": [door_leaves(i, amount=0.0) for i in range(4)]},
    )

    # ============================================================ 34-36  HER DOOR
    # 34 — my sister came out and asked what I had done.
    add_shot(
        "34", subject="two:sis,hero", shot="two_shot",
        fov=44, azimuth=-10, azimuth_to=0, elevation=5, min_d=4.4,
        card="Purpose=the first one out | Size=two shot | Continuity=her door, open",
        figs={
            "sis": {"walk": {"via": [[-6.0, 0.0, 2.4], [-6.0, 0.0, 5.0]], "start": 0, "speed": 0.09},
                    "facing": 0, "look": "hero"},
            "hero": {"at": [-5.4, 0.0, 7.6], "facing": 176, "look": "sis"},
        },
        acts={
            "sis": [{"kind": "talk", "f": 0, "len": 52}, {"kind": "doubleTake", "f": 12}],
            "hero": [{"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"doors": [door_leaves(1, amount=0.9)]},
    )

    # 35 — I said I rang tomorrow's bell, one day early.
    add_shot(
        "35", subject="hero", shot="low_angle",
        fov=40, azimuth=4, azimuth_to=-4, elevation=-6,
        card="Purpose=the answer | Size=low CU | Continuity=the two of them",
        figs={
            "sis": {"at": "prev", "look": "hero"},
            "hero": {"at": "prev", "facing": 176, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 56}, {"kind": "thumbsUp", "f": 28}],
            "sis": [{"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"tags": ["ignore:sis"],
              "doors": [door_leaves(1, amount=0.9)]},
    )

    # 36 — she looked at the sky, and then she laughed.
    add_shot(
        "36", subject="sis", shot="reaction_closeup",
        fov=36, azimuth=-4, azimuth_to=4, elevation=2,
        card="Purpose=she forgives him | Size=CU | Continuity=the lane at dawn",
        figs={
            "sis": {"at": "prev", "facing": 0, "look": "cam"},
            "hero": {"at": "prev", "look": "sis"},
        },
        acts={
            "sis": [{"kind": "talk", "f": 0, "len": 48}, {"kind": "lookUp", "f": 8, "len": 14},
                    {"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "expr", "f": 32, "expr": "happy_tears"}],
        },
        raw={"tags": ["ignore:hero"],
              "glints": [{"actor": "sis", "f": 34, "kind": "joy"}],
              "doors": [door_leaves(1, amount=0.9)]},
    )

    # ============================================================ 37-39  THE TOWN
    # 37 — the keeper counted the hours out loud in the square.
    add_shot(
        "37", subject="keeper", shot="three_quarter",
        fov=42, azimuth=-12, azimuth_to=0, elevation=6, min_d=4.2,
        card="Purpose=the town gets its bell back | Size=MS 3/4 | Continuity=the square",
        figs={
            "keeper": {"at": [-4.0, 0.0, 6.4], "look": "cam"},
            "hero": {"at": [-1.4, 0.0, 9.0], "facing": 0, "look": "cam"},
            "vil1": {"at": [-8.4, 0.0, 9.8], "look": "cam"},
        },
        acts={
            "keeper": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "point", "f": 14, "target": bell_old, "len": 22}],
            "hero": [{"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"tags": ["ignore:hero", "ignore:vil1"]},
    )

    # 38 — the whole town stood in the rain and listened.
    add_shot(
        "38", subject={"targets": [[-4.0, 0.0, 6.4], [-8.4, 0.0, 9.8], [4.0, 0.0, 10.0]]},
        shot="wide", fov=54, azimuth=10, azimuth_to=0, elevation=10, min_d=9.5,
        card="Purpose=they chose to stand in it | Size=wide | Continuity=rain, still out",
        figs={
            "keeper": {"at": "prev", "look": "cam"},
            "hero": {"at": "prev", "look": "cam"},
            "vil1": {"at": "prev", "look": "cam"},
            "vil3": {"at": [4.0, 0.0, 10.0], "look": "cam"},
        },
        acts={
            "vil1": [{"kind": "lookUp", "f": 8}],
            "vil3": [{"kind": "nod", "f": 22, "n": 2}],
            "keeper": [{"kind": "talk", "f": 0, "len": 52}],
        },
        raw={"tags": ["ignore:keeper", "ignore:hero", "ignore:vil1", "ignore:vil3"],
              "storm": {"keys": [[0, 0.45]]}},
    )

    # 39 — nobody went home. They wanted to hear it again.
    add_shot(
        "39", subject={"at": bell_old, "h": 4.0, "w": 4.0},
        shot="high_angle", fov=48, azimuth=-4, azimuth_to=6, elevation=18, min_d=9.5,
        card="Purpose=the crowd stays | Size=high wide | Continuity=under the bell",
        figs={
            "keeper": {"at": "prev", "look": "cam"},
            "hero": {"at": "prev", "look": "cam"},
            "vil1": {"at": "prev", "look": "cam"},
            "vil3": {"at": "prev", "look": "cam"},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": 12}],
            "keeper": [{"kind": "talk", "f": 0, "len": 44}],
        },
        raw={"tags": ["ignore:keeper", "ignore:hero", "ignore:vil1", "ignore:vil3"],
              "bells": [{"at": bell_old, "rings": [10, 28], "swing": 1.4, "wave": "both", "radius": 12}],
              "storm": {"keys": [[0, 0.2]]}},
    )

    # ============================================================ 40-41  THE KEY
    # 40 — the mayor gave me a key to the tower that night.
    add_shot(
        "40", subject="two:mayor,hero", shot="two_shot",
        fov=44, azimuth=-12, azimuth_to=-2, elevation=6, min_d=4.6,
        card="Purpose=the apology is a key | Size=two shot | Continuity=festival, banners up",
        figs={
            "mayor": {"at": [-4.6, 0.0, 8.0], "look": "hero"},
            "hero": {"at": [-2.6, 0.0, 10.4], "facing": 190, "look": "mayor"},
            "vil2": {"at": [2.6, 0.0, 9.6], "look": "cam"},
        },
        acts={
            "mayor": [{"kind": "talk", "f": 0, "len": 50}, {"kind": "present", "f": 14, "len": 24}],
            "hero": [{"kind": "reach", "f": 32, "target": [-4.6, 1.0, 8.0], "len": 12}],
        },
        raw={"tags": ["ignore:vil2"]},
    )

    # 41 — we kept both bells. One for the hour, one for the day before.
    add_shot(
        "41", subject={"at": bell_brass, "h": 3.0, "w": 4.0},
        shot="low_angle", fov=50, azimuth=8, azimuth_to=-2, elevation=-18, min_d=9.0,
        card="Purpose=two bells, two jobs | Size=low wide | Continuity=both belfries, sunset",
        figs={
            "mayor": {"at": "prev", "look": "cam"},
            "hero": {"at": "prev", "look": "cam"},
            "vil2": {"at": "prev", "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 54}, {"kind": "armsUp", "f": 32}],
            "mayor": [{"kind": "nod", "f": 22, "n": 2}],
        },
        raw={"tags": ["ignore:mayor", "ignore:hero", "ignore:vil2"],
              "bells": [{"at": bell_brass, "rings": [14], "swing": 0.6}]},
    )

    # ============================================================ 42-44  THE CLOSE
    # 42 — I ring the stone bell on Friday, for the whole town.
    add_shot(
        "42", subject="hero", shot="medium",
        fov=44, azimuth=-12, azimuth_to=0, elevation=4, min_d=5.2,
        card="Purpose=the new job | Size=MS | Continuity=Friday, the mast at the square's edge",
        figs={"hero": {"at": [-1.0, 0.0, 8.4], "facing": 180, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 50}, {"kind": "hold", "f": 10, "len": 20, "item": "lead"},
                     {"kind": "swing", "f": 34, "len": 12}],
        },
        raw={"held": {"hero": [{"f": 0, "item": "lead"}]},
              "bells": [{"at": mast, "rings": [44], "swing": 1.6, "wave": "both", "radius": 9}]},
    )

    # 43 — and every week, I am never late.
    add_shot(
        "43", subject="hero", shot="face_closeup",
        fov=36, azimuth=6, azimuth_to=-2, elevation=2,
        card="Purpose=the last word on the rule | Size=CU | Continuity=under the stone bell",
        figs={
            "hero": {"at": "prev", "facing": 0, "look": "cam"},
            "sis": {"at": [-5.0, 0.0, 9.4], "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 46}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "sis": [{"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"tags": ["ignore:sis"]},
    )

    # 44 — the button, on the square where it started.
    add_shot(
        "44", subject={"at": bell_new, "h": 4.0, "w": 5.0},
        shot="low_angle", fov=52, azimuth=-12, azimuth_to=0, elevation=-10, min_d=10.0,
        card="Purpose=the button | Size=low wide | Continuity=same tower, new bell",
        figs={
            "hero": {"at": [-3.6, 0.0, 8.4], "facing": 0, "look": "cam"},
            "sis": {"at": [-5.4, 0.0, 9.0], "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 44}, {"kind": "wave", "f": 22, "len": 18}],
            "sis": [{"kind": "wave", "f": 26, "len": 16}],
        },
        raw={"tags": ["ignore:sis"],
              "bells": [{"at": bell_new, "rings": [28], "swing": 0.5}]},
    )

    out = sb.write(PROJ)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
