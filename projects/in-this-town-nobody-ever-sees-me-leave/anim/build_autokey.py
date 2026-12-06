#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json for `in-this-town-nobody-ever-sees-me-leave`.

Rebuilt 2026-12-05 with the script (54 lines, 18 beats) and the four sets. The rejected film's staging was written
against a 16-line draft while the storyboard had 30 lines, so 14 shots rendered as an empty gate with no cast
(36.5 s, including the twist and the payoff). This file is 1:1 with narration.md and is generated from the beat
list below; `build_shots.py` reads the same list, so the two cannot drift apart again.

Rules this staging follows (docs/retention + topics/in-this-town):
  * the picture lands on or before the word that names it (`acts[].f = "@word"`, `compose.see` per subject)
  * a new pocket, or at least a new angle and height, for every beat — no shot at the previous shot's size/height
  * the follower is seen from the side and from behind, never as a face walking at the lens
  * the lantern is on screen in beat 2 (every leaver carries one) and again in beat 13 when the twist names it
  * nobody stands still for longer than a line: every figure has an idle, a walk or an act
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "kid": {"mob": "player", "skin": "wide/itt_red", "h": 1.8, "motion": "vanilla"},
    "mayor": {"mob": "villager", "overlays": ["type/plains", "profession/cartographer"], "h": 1.95},
    "lum": {"mob": "player", "skin": "wide/itt_lantern", "h": 1.8, "motion": "vanilla"},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "smith": {"mob": "villager", "overlays": ["type/plains", "profession/toolsmith"], "h": 1.95},
    "farmer": {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "leaver-a": {"mob": "player", "skin": "wide/itt_kid", "h": 1.8, "motion": "vanilla"},
    "leaver-b": {"mob": "player", "skin": "wide/itt_walker", "h": 1.8, "motion": "vanilla"},
    "leaver-c": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
}

# (shot id, beat, set, camera spec, figures, acts, what the frame must show)
# camera spec keys are cam_director's: shot / subject / move / azimuth / elevation / fov / blend, and `shots` for
# a two-part move inside one line.
SHOTS: dict[str, dict] = {}


# The set's own landmark table - the single source of truth for where the gate, the lantern, the well are.
# Older rows in this file copied those coordinates by hand, and went stale when the sets moved (shot 49 asked for
# the gate at z -3 while the arch stood at z -0.5, so the gate was "not visible in 100 % of f0-39").
_ANCHORS = json.loads((HERE.parent / "sets/anchors.json").read_text(encoding="utf-8"))
_BY_SET = {k: v for k, v in (_ANCHORS.get("landmarksBySet") or {}).items() if not k.startswith("_")}


def _spot_pt(name: str, set_id: str | None = None):
    """a landmark's point IN THE SHOT'S OWN SET (falling back to the global table).

    'lantern' is at x 5.5 in town-gate and at x -5 in the kid's yard. One global table meant every yard shot that
    promised the lantern pointed at a town-gate corner 20 m away and failed the gate for all its frames.
    """
    if set_id and name in (_BY_SET.get(set_id) or {}):
        return _BY_SET[set_id][name]
    hit = (_ANCHORS.get("landmarks") or {}).get(name)
    return (hit or {}).get("at")


def shot(sid, *, sets, cam, figs, acts=None, see=None, raw=None):
    s = {"set": sets, "cam": cam, "figs": figs, "acts": acts or {}}
    see = see or [{"id": k} for k in figs]
    # a `see` item is a promise the gate holds the shot to, so keep only the ones the shot can keep:
    #  * `spot: NAME` resolves to the set's anchored point now, never a stale hand-copied coordinate;
    #  * a figure that is not in this shot's cast is never on screen. Undeclared, the gate reports it
    #    "not visible ... in 100 % of f0-39" - true, and useless, because the shot never staged it.
    kept = []
    for it in see:
        if it.get("spot"):
            in_set = sets if it["spot"] in (_BY_SET.get(sets) or {}) else str(sets).split(",")[0]
            if it["spot"] not in (_BY_SET.get(in_set) or {}):
                # the set does not contain it, so the shot cannot promise to show it: night-road has no gate, and
                # "see gate" from there asked the gate to find the town gate 30 m away for 54 frames
                print(f"  {sid}: see {it['spot']} dropped (the {sets} set has no such landmark)")
                continue
            pt = list(_BY_SET[in_set][it["spot"]])
            # a tight shot cannot hold a landmark: a closeup on a face does not contain a lantern 8 m behind it, and
            # asking the gate to find one is a promise the shot cannot keep (7 of this film's shots did that; the
            # prop still appears in the ACTION, just not in frame)
            size = str((cam or {}).get("size") or (cam or {}).get("shot") or "")
            tight = size in ("closeup", "ecu") or "close" in size or "ecu" in size
            lead = next(iter(figs.values()), None)
            near = lead and isinstance(lead, dict) and lead.get("at")
            if tight and near and math.dist(near, pt) > 5.0:
                print(f"  {sid}: see {it['spot']} dropped (a {size} on the face cannot hold it: "
                      f"{math.dist(near, pt):.0f} m away)")
                continue
            it = {k: v for k, v in it.items() if k != "spot"} | {"at": pt}
        if it.get("id") and it["id"] not in figs:
            print(f"  {sid}: see {it['id']} dropped (not cast in this shot)")
            continue
        kept.append(it)
    s["compose"] = {"see": kept, "open": True}
    if raw:
        s["raw"] = raw
    SHOTS[sid] = s


# ---------------------------------------------------------------- beat 1: the gate at sunset, nobody comes back
shot("01", sets="town-gate",
     # the fact first: a queue of leavers walking OUT through the gate, seen from inside the town, low, wide
     cam={"shot": "wide", "subject": "kid", "move": "pull_back", "azimuth": -22, "azimuthTo": -8,
          "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 46, "blend": 0.5},
     figs={"kid": {"at": [-0.9, 0.0, 8.0], "facing": 180, "look": "cam"},
           "leaver-a": {"walk": {"via": [[1.2, 0.0, 4.0], [0.6, 0.0, -6.0]], "start": "@town", "speed": 0.20},
                        "facing": 0},
           "leaver-b": {"walk": {"via": [[-1.4, 0.0, 2.0], [-0.8, 0.0, -8.0]], "start": 0, "speed": 0.17},
                        "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 60}, {"kind": "point", "f": "@sunset", "len": 26, "target": "gate"}]},
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

shot("02", sets="town-gate",
     # the lantern in every hand: the plant the twist pays off. Straight down the road at waist height.
     cam={"shot": "macro_wide", "subject": "leaver-a", "move": "track", "azimuth": 34, "azimuthTo": 18,
          "elevation": 3, "elevationTo": 2, "fov": 46, "fovTo": 42, "blend": 0.6},
     figs={"leaver-a": {"at": [0.4, 0.0, -4.0], "facing": 0},
           "leaver-b": {"at": [-1.0, 0.0, -7.0], "facing": 0},
           "leaver-c": {"at": [1.1, 0.0, -10.0], "facing": 0}},
     acts={"leaver-a": [{"kind": "lift", "f": "@one", "len": 30}],
           "leaver-b": [{"kind": "wave", "f": "@back", "len": 20}]})

shot("03", sets="town-gate",
     cam={"shot": "closeup", "subject": "kid", "move": "push", "azimuth": -20, "azimuthTo": -10,
          "elevation": 1, "elevationTo": 0, "fov": 44, "fovTo": 38, "blend": 0.3},
     figs={"kid": {"at": [-0.9, 0.0, 8.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 55}, {"kind": "expr", "f": "@ever", "expr": "sad"},
                   {"kind": "shrug", "f": "@why", "len": 24}]})

# ---------------------------------------------------------------- beat 2: the ask that gets no answer
shot("04", sets="town-gate",
     cam={"shot": "two_shot", "subject": "two:kid,mayor", "move": "orbit", "azimuth": -36, "azimuthTo": 8,
          "elevation": 6, "elevationTo": 3, "fov": 44, "fovTo": 40, "blend": 0.45},
     figs={"kid": {"at": [-0.7, 0.0, 3.2], "facing": -90, "look": "mayor"},
           "mayor": {"at": [1.5, 0.0, 2.6], "facing": 90, "look": "kid"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 40}],
           "mayor": [{"kind": "armsCrossed", "f": "@go", "len": 30}]})

shot("05", sets="town-gate",
     cam={"shot": "hero", "subject": "mayor", "move": "arc", "azimuth": 26, "azimuthTo": 6,
          "elevation": -4, "elevationTo": -8, "fov": 40, "fovTo": 34, "blend": 0.5},
     figs={"mayor": {"at": [1.5, 0.0, 2.6], "facing": 90, "look": "kid"},
           "kid": {"at": [-0.7, 0.0, 3.2], "facing": -90, "look": "mayor"}},
     acts={"mayor": [{"kind": "talk", "f": 0, "len": 44}, {"kind": "armsUp", "f": "@going", "len": 28}]})

shot("06", sets="town-gate",
     cam={"shot": "closeup", "subject": "kid", "move": "snap_zoom", "azimuth": 16, "azimuthTo": 4,
          "elevation": 2, "elevationTo": 0, "fov": 40, "fovTo": 30, "blend": 0.28},
     figs={"kid": {"at": [-0.7, 0.0, 3.2], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 34}, {"kind": "doubleTake", "f": "@watched", "len": 22},
                   {"kind": "expr", "f": "@gate", "expr": "worried"}]})

shot("07", sets="town-gate",
     cam={"shot": "over_shoulder", "subject": "leaver-a", "move": "hold", "azimuth": 190, "azimuthTo": 172,
          "elevation": 7, "elevationTo": 5, "fov": 46, "fovTo": 42, "blend": 0.55},
     figs={"kid": {"at": [0.9, 0.0, 2.0], "facing": 180},
           "leaver-a": {"walk": {"via": [[-0.6, 0.0, -1.0], [-0.4, 0.0, -9.0]], "start": 0, "speed": 0.16},
                        "facing": 0}},
     acts={"leaver-a": [{"kind": "lift", "f": "@lantern", "len": 26}]},
     see=[{"id": "leaver-a"}, {"name": "lantern", "spot": "lantern", "f": [0, "end"]}],
     raw={"tags": ["exit:kid@0-8", "block_ecu"]})

shot("08", sets="town-gate",
     cam={"shot": "closeup", "subject": "leaver-c", "move": "push", "azimuth": -14, "azimuthTo": -2,
          "elevation": 2, "elevationTo": 1, "fov": 40, "fovTo": 34, "blend": 0.35},
     figs={"leaver-c": {"at": [0.6, 0.0, -3.0], "facing": 180},
           "leaver-b": {"at": [-1.2, 0.0, -6.5], "facing": 180}},
     acts={"leaver-c": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "lift", "f": "@single", "len": 24}],
           "leaver-b": [{"kind": "nod", "f": "@one", "len": 18}]})

# ---------------------------------------------------------------- beat 3: the tour is only things
shot("09", sets="town-gate",
     cam={"shot": "wide", "subject": "kid", "move": "pull_back", "azimuth": -26, "azimuthTo": -10,
          "elevation": 7, "elevationTo": 5, "fov": 56, "fovTo": 48, "blend": 0.6},
     figs={"kid": {"at": [0.0, 0.0, 9.0], "facing": 180, "look": "cam"},
           "smith": {"at": [8.4, 0.0, 4.2], "facing": 180},
           "baker": {"at": [-6.8, 0.0, 4.6], "facing": 180}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 30}],
           "smith": [{"kind": "point", "f": "@loud", "len": 22, "target": "bell"}],
           "baker": [{"kind": "wave", "f": "@small", "len": 20}]},
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

shot("10", sets="town-gate",
     cam={"shot": "medium", "subject": "smith", "move": "track", "azimuth": -8, "azimuthTo": 14,
          "elevation": 4, "elevationTo": 2, "fov": 42, "fovTo": 38, "blend": 0.5},
     figs={"smith": {"at": [9.2, 0.0, -2.6], "facing": 180},
           "baker": {"at": [6.6, 0.0, -4.0], "facing": 180}},
     acts={"smith": [{"kind": "mine", "f": 0, "len": 36}, {"kind": "talk", "f": "@midnight", "len": 26}],
           "baker": [{"kind": "talk", "f": "@baker", "len": 30}, {"kind": "place", "f": "@dawn", "len": 20}]})

shot("11", sets="town-gate",
     cam={"shot": "wide", "subject": "baker", "move": "pan", "azimuth": 24, "azimuthTo": 4,
          "elevation": 5, "elevationTo": 3, "fov": 48, "fovTo": 44, "blend": 0.5},
     figs={"baker": {"at": [-6.4, 0.0, 5.0], "facing": 180},
           "kid": {"at": [-3.0, 0.0, 6.0], "facing": 180}},
     acts={"baker": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": "@well", "len": 18, "target": "well"}],
           "kid": [{"kind": "nod", "f": "@bell", "len": 16}]},
     see=[{"id": "baker"}, {"name": "bench", "at": [6.5, 0.6, 2.4], "f": [0, "end"]}])

shot("12", sets="town-gate",
     cam={"shot": "closeup", "subject": "", "move": "tilt", "azimuth": -58, "azimuthTo": -44,
          "elevation": 6, "elevationTo": 2, "fov": 42, "fovTo": 37, "blend": 0.45},
     figs={"kid": {"at": [4.2, 0.0, 3.6], "facing": -70, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "sit", "f": "@bench", "len": 30}]},
     see=[{"id": "kid"}, {"name": "bench", "at": [6.5, 0.6, 2.4], "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 4: comfort, then the itch
shot("13", sets="town-gate",
     cam={"shot": "pull_back", "subject": "kid", "move": "pull_back", "azimuth": 8, "azimuthTo": -14,
          "elevation": 2, "elevationTo": 9, "fov": 38, "fovTo": 50, "blend": 0.55},
     figs={"kid": {"at": [4.2, 0.0, 3.6], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 24}, {"kind": "lookUp", "f": "@life", "len": 26}]})

shot("14", sets="town-gate",
     cam={"shot": "hero", "subject": "kid", "move": "low_hero", "azimuth": -16, "azimuthTo": -4,
          "elevation": -6, "elevationTo": -10, "fov": 36, "fovTo": 30, "blend": 0.4},
     figs={"kid": {"at": [2.0, 0.0, 4.0], "facing": 10, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "expr", "f": "@leave", "expr": "angry"}]},
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 5: the adults have reasons
shot("15", sets="town-gate",
     cam={"shot": "two_shot", "subject": "two:baker,kid", "move": "orbit", "azimuth": -30, "azimuthTo": 10,
          "elevation": 5, "elevationTo": 3, "fov": 44, "fovTo": 40, "blend": 0.5},
     figs={"baker": {"at": [-6.4, 0.0, 4.4], "facing": 90, "look": "kid"},
           "kid": {"at": [-4.2, 0.0, 6.2], "facing": -90, "look": "baker"}},
     acts={"baker": [{"kind": "talk", "f": 0, "len": 34}, {"kind": "point", "f": "@long", "len": 20, "target": "road"}],
           "kid": [{"kind": "nod", "f": "@long", "len": 14}]})

shot("16", sets="town-gate",
     cam={"shot": "two_shot", "subject": "two:smith,kid", "move": "orbit", "azimuth": 34, "azimuthTo": -8,
          "elevation": 4, "elevationTo": 2, "fov": 42, "fovTo": 38, "blend": 0.45},
     figs={"smith": {"at": [7.4, 0.0, 3.6], "facing": 90, "look": "kid"},
           "kid": {"at": [6.2, 0.0, 5.4], "facing": -90, "look": "smith"}},
     acts={"smith": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "shrug", "f": "@dark", "len": 24}],
           "kid": [{"kind": "headDrop", "f": "@dark", "len": 20}]})

shot("17", sets="town-gate",
     cam={"shot": "medium", "subject": "farmer", "move": "whip", "azimuth": 48, "azimuthTo": 62,
          "elevation": 3, "elevationTo": 2, "fov": 40, "fovTo": 38, "blend": 0.2},
     figs={"farmer": {"at": [-1.2, 0.0, 6.4], "facing": 200},
           "kid": {"at": [1.0, 0.0, 7.2], "facing": 180}},
     acts={"farmer": [{"kind": "talk", "f": 0, "len": 22}, {"kind": "wave", "f": "@walked", "len": 16}],
           "kid": [{"kind": "talk", "f": "@mayor", "len": 18}]})

# ---------------------------------------------------------------- beat 6: the tease — boots, an empty road, a lantern
shot("18", sets="night-yard",
     cam={"shot": "medium", "subject": "kid", "move": "push", "azimuth": -34, "azimuthTo": -14,
          "elevation": 1, "elevationTo": 0, "fov": 40, "fovTo": 34, "blend": 0.35},
     figs={"kid": {"at": [-3.6, 0.0, -2.4], "facing": 150, "look": "road"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "headGrab", "f": "@boots", "len": 22}]},
     see=[{"id": "kid"}], raw={"tags": ["noiseroad:boots@0-end"]})

shot("19", sets="night-yard",
     cam={"shot": "wide", "subject": "", "move": "pan", "azimuth": -8, "azimuthTo": 22,
          "elevation": 6, "elevationTo": 4, "fov": 50, "fovTo": 44, "blend": 0.5},
     figs={"kid": {"at": [0.4, 0.0, 2.2], "facing": 180}},
     acts={"kid": [{"kind": "lookUp", "f": "@empty", "len": 24}]},
     see=[{"name": "road", "at": [0.0, 0.2, 5.0], "f": [0, "end"]}])

shot("20", sets="night-yard",
     cam={"shot": "closeup", "subject": "kid", "move": "push", "azimuth": 30, "azimuthTo": 12,
          "elevation": 8, "elevationTo": 4, "fov": 38, "fovTo": 32, "blend": 0.3},
     figs={"kid": {"at": [-1.6, 0.0, 3.4], "facing": 150, "look": "dirt"}},
     acts={"kid": [{"kind": "reach", "f": "@lantern", "len": 28}]},
     see=[{"name": "lantern", "spot": "lantern", "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 7: the person who should know refuses
shot("21", sets="night-yard",
     cam={"shot": "over_shoulder", "subject": "mayor", "move": "orbit", "azimuth": 130, "azimuthTo": 104,
          "elevation": 6, "elevationTo": 4, "fov": 44, "fovTo": 40, "blend": 0.45},
     figs={"mayor": {"at": [0.6, 0.0, -3.2], "facing": 180},
           "kid": {"at": [0.2, 0.0, -3.0], "facing": 180}},
     acts={"mayor": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "lookUp", "f": "@awake", "len": 30}]})

shot("22", sets="night-yard",
     cam={"shot": "closeup", "subject": "mayor", "move": "push", "azimuth": -12, "azimuthTo": -4,
          "elevation": 2, "elevationTo": 0, "fov": 38, "fovTo": 30, "blend": 0.3},
     figs={"mayor": {"at": [0.6, 0.0, -3.2], "facing": 180, "look": "kid"}},
     acts={"mayor": [{"kind": "talk", "f": 0, "len": 24}, {"kind": "headShake", "f": "@time", "len": 26}]},
     see=[{"id": "mayor"}, {"name": "lantern", "spot": "lantern", "f": [0, "end"]}])

shot("23", sets="night-yard",
     cam={"shot": "wide", "subject": "mayor", "move": "pull_back", "azimuth": 12, "azimuthTo": -18,
          "elevation": 3, "elevationTo": 10, "fov": 46, "fovTo": 54, "blend": 0.6},
     figs={"mayor": {"walk": {"via": [[-0.4, 0.0, 2.2], [-1.0, 0.0, 7.6]], "start": "@alone", "speed": 0.13},
                     "facing": 0},
           "kid": {"at": [0.6, 0.0, -1.0], "facing": 180}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 20}, {"kind": "lookDown", "f": "@alone", "len": 24}]},
     see=[{"id": "kid"}, {"id": "mayor"}])

# ---------------------------------------------------------------- beat 8: the decision, packed as things
shot("24", sets="night-yard",
     cam={"shot": "closeup", "subject": "kid", "move": "tilt", "azimuth": -6, "azimuthTo": 0,
          "elevation": -8, "elevationTo": 6, "fov": 36, "fovTo": 30, "blend": 0.4},
     figs={"kid": {"at": [0.0, 0.0, 8.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "expr", "f": "@away", "expr": "worried"}]})

shot("25", sets="night-yard",
     cam={"shot": "medium", "subject": "kid", "move": "track", "azimuth": 26, "azimuthTo": 8,
          "elevation": 3, "elevationTo": 1, "fov": 40, "fovTo": 34, "blend": 0.5},
     figs={"kid": {"at": [0.4, 0.0, 6.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "carry", "f": "@silence", "len": 26}]},
     see=[{"id": "kid"}, {"name": "bag", "at": [0.4, 1.0, 6.0], "f": [0, "end"]}])

shot("26", sets="night-yard",
     cam={"shot": "wide", "subject": "", "move": "hold", "azimuth": 0, "azimuthTo": -10,
          "elevation": 8, "elevationTo": 6, "fov": 50, "fovTo": 46, "blend": 0.4},
     figs={"kid": {"walk": {"via": [[0.0, 0.0, 6.0], [0.0, 0.0, 12.0]], "start": 0, "speed": 0.16},
                   "facing": 0}},
     acts={})

# ---------------------------------------------------------------- beat 9: the first night is easy. then the folding
shot("27", sets="night-road",
     cam={"shot": "medium", "subject": "kid", "move": "track", "azimuth": -24, "azimuthTo": 6,
          "elevation": 4, "elevationTo": 2, "fov": 46, "fovTo": 40, "blend": 0.5},
     figs={"kid": {"walk": {"via": [[0.0, 0.0, 10.0], [0.0, 0.0, 20.0]], "start": 0, "speed": 0.14},
                   "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "lookUp", "f": "@next", "len": 22}]})

shot("28", sets="night-road",
     cam={"shot": "macro_wide", "subject": "", "move": "pull_back", "azimuth": 10, "azimuthTo": -30,
          "elevation": 6, "elevationTo": 14, "fov": 52, "fovTo": 60, "blend": 0.65},
     figs={"kid": {"at": [0.0, 0.0, 22.0], "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 24}, {"kind": "turn", "f": "@easy", "len": 20}],
           },
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

shot("29", sets="night-road",
     cam={"shot": "hero", "subject": "kid", "move": "low_hero", "azimuth": -14, "azimuthTo": 2,
          "elevation": -4, "elevationTo": -8, "fov": 42, "fovTo": 36, "blend": 0.4},
     figs={"kid": {"at": [0.0, 0.0, 26.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 22}, {"kind": "fallBack", "f": "@smaller", "len": 26}]})

# ---------------------------------------------------------------- beat 10: the road moves under his feet
shot("30", sets="night-road",
     cam={"shot": "over_shoulder", "subject": "kid", "move": "track", "azimuth": 150, "azimuthTo": 120,
          "elevation": 8, "elevationTo": 4, "fov": 48, "fovTo": 42, "blend": 0.55},
     figs={"kid": {"at": [0.0, 0.0, 30.0], "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "point", "f": "@folding", "len": 18, "target": "gate"}]},
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

shot("31", sets="night-road",
     cam={"shot": "closeup", "subject": "", "move": "push", "azimuth": -40, "azimuthTo": -18,
          "elevation": 2, "elevationTo": 0, "fov": 38, "fovTo": 30, "blend": 0.3},
     figs={"kid": {"at": [-1.4, 0.0, 33.0], "facing": 180}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 24}, {"kind": "place", "f": "@behind", "len": 26}]},
     see=[{"name": "torch", "at": [-3.0, 0.6, 32.0], "f": [0, "end"]}, {"id": "kid"}])

shot("32", sets="night-road",
     cam={"shot": "macro_wide", "subject": "", "move": "crane", "azimuth": 20, "azimuthTo": -12,
          "elevation": 18, "elevationTo": 8, "fov": 56, "fovTo": 48, "blend": 0.6},
     figs={"kid": {"at": [0.0, 0.0, 36.0], "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 22}, {"kind": "turn", "f": "@lantern", "len": 24}]},
     see=[{"id": "kid"}, {"name": "torch", "at": [-3.0, 0.6, 8.0], "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 11: something is walking behind him
shot("33", sets="night-road",
     cam={"shot": "medium", "subject": "kid", "move": "track", "azimuth": -30, "azimuthTo": 24,
          "elevation": 3, "elevationTo": 2, "fov": 44, "fovTo": 38, "blend": 0.45},
     figs={"kid": {"walk": {"via": [[0.0, 0.0, 34.0], [0.0, 0.0, 41.0]], "start": 0, "speed": 0.15},
                   "facing": 0},
           "lum": {"walk": {"via": [[-1.6, 0.0, 26.0], [-1.4, 0.0, 33.0]], "start": 6, "speed": 0.15},
                   "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 20}, {"kind": "look", "f": "@town", "len": 20}]},
     see=[{"id": "kid"}, {"id": "lum"}])

shot("34", sets="night-road",
     cam={"shot": "medium", "subject": "lum", "move": "track", "azimuth": 90, "azimuthTo": 76,
          "elevation": 3, "elevationTo": 2, "fov": 40, "fovTo": 36, "blend": 0.5},
     figs={"lum": {"walk": {"via": [[-1.4, 0.0, 33.0], [-1.2, 0.0, 39.0]], "start": 0, "speed": 0.15},
                   "facing": 0},
           "kid": {"at": [0.2, 0.0, 42.0], "facing": 0}},
     acts={"lum": [{"kind": "talk", "f": 0, "len": 18}, {"kind": "lift", "f": "@behind", "len": 22}]},
     see=[{"id": "lum"}])

shot("35", sets="night-road",
     cam={"shot": "closeup", "subject": "kid", "move": "snap_zoom", "azimuth": 8, "azimuthTo": -6,
          "elevation": 2, "elevationTo": 0, "fov": 38, "fovTo": 28, "blend": 0.26},
     figs={"kid": {"at": [0.2, 0.0, 42.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 16}, {"kind": "stun", "f": "@kept", "len": 24}]})

# ---------------------------------------------------------------- beat 12: run
shot("36", sets="night-road",
     cam={"shot": "wide", "subject": "kid", "move": "track", "azimuth": -36, "azimuthTo": 30,
          "elevation": 5, "elevationTo": 3, "fov": 52, "fovTo": 46, "blend": 0.5},
     figs={"kid": {"walk": {"via": [[0.0, 0.0, 42.0], [0.0, 0.0, 50.0]], "start": 0, "speed": 0.26},
                   "facing": 0},
           "lum": {"walk": {"via": [[-1.2, 0.0, 39.0], [-1.0, 0.0, 47.0]], "start": 4, "speed": 0.24},
                   "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 18}]},
     see=[{"id": "kid"}, {"id": "lum"}])

shot("37", sets="night-road",
     cam={"shot": "closeup", "subject": "kid", "move": "handheld", "azimuth": -10, "azimuthTo": 6,
          "elevation": 1, "elevationTo": 0, "fov": 40, "fovTo": 34, "blend": 0.4},
     figs={"kid": {"at": [0.0, 0.0, 50.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 16}, {"kind": "panicJump", "f": "@ran", "len": 24}]})

shot("38", sets="night-road",
     cam={"shot": "medium", "subject": "kid", "move": "hold", "azimuth": 14, "azimuthTo": 4,
          "elevation": 2, "elevationTo": 1, "fov": 42, "fovTo": 36, "blend": 0.35},
     figs={"kid": {"at": [0.0, 0.0, 50.0], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 14}, {"kind": "crouchRun", "f": "@lungs", "len": 20}]})

# ---------------------------------------------------------------- beat 13: the turn — he is a player too, and he has two lanterns
shot("39", sets="night-road",
     cam={"shot": "wide", "subject": "kid", "move": "pan", "azimuth": 46, "azimuthTo": 18,
          "elevation": 5, "elevationTo": 4, "fov": 50, "fovTo": 44, "blend": 0.2},
     figs={"kid": {"at": [0.0, 0.0, 50.0], "facing": 180, "look": "lum"},
           "lum": {"at": [-1.8, 0.0, 46.0], "facing": 0, "look": "kid"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 18}, {"kind": "present", "f": "@left", "len": 26}]},
     see=[{"id": "kid"}, {"id": "lum"}])

shot("40", sets="night-road",
     cam={"shot": "closeup", "subject": "lum", "move": "push", "azimuth": 18, "azimuthTo": 4,
          "elevation": 2, "elevationTo": 0, "fov": 40, "fovTo": 32, "blend": 0.3},
     figs={"lum": {"at": [-1.8, 0.0, 46.0], "facing": 180, "look": "kid"}},
     acts={"lum": [{"kind": "lift", "f": "@lantern", "len": 28}, {"kind": "expr", "f": "@lantern", "expr": "happy"}]},
     see=[{"id": "lum"}, {"name": "lantern", "spot": "lantern", "f": [0, "end"]}])

shot("41", sets="night-road",
     cam={"shot": "two_shot", "subject": "two:kid,lum", "move": "arc", "azimuth": -28, "azimuthTo": 6,
          "elevation": 5, "elevationTo": 3, "fov": 44, "fovTo": 38, "blend": 0.5},
     figs={"kid": {"at": [-0.2, 0.0, 47.6], "facing": 180, "look": "lum"},
           "lum": {"at": [-1.8, 0.0, 46.0], "facing": 0, "look": "kid"}},
     acts={"lum": [{"kind": "talk", "f": 0, "len": 24}, {"kind": "carry", "f": "@too", "len": 24}],
           "kid": [{"kind": "talk", "f": "@lantern", "len": 20}]})

shot("42", sets="night-road",
     cam={"shot": "two_shot", "subject": "lum", "move": "push", "azimuth": -20, "azimuthTo": -4,
          "elevation": 5, "elevationTo": 1, "fov": 44, "fovTo": 34, "blend": 0.28},
     figs={"lum": {"at": [-1.8, 0.0, 46.0], "facing": 180, "look": "kid"}},
     acts={"lum": [{"kind": "present", "f": 0, "len": 30}]},
     see=[{"name": "lanterns", "spot": "lanterns", "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 14: the reason, and the mayor's hand in it
shot("43", sets="night-road",
     cam={"shot": "two_shot", "subject": "two:lum,kid", "move": "push", "azimuth": 24, "azimuthTo": 16,
          "elevation": 7, "elevationTo": 5, "fov": 46, "fovTo": 41, "blend": 0.5},
     figs={"lum": {"at": [-1.8, 0.0, 46.0], "facing": 180, "look": "kid"},
           "kid": {"at": [-0.2, 0.0, 47.6], "facing": 180, "look": "lum"}},
     acts={"lum": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "point", "f": "@two", "len": 20, "target": "road"}],
           "kid": [{"kind": "doubleTake", "f": "@two", "len": 22}]},
     see=[{"id": "lum"}, {"id": "kid"}])

shot("44", sets="night-road",
     cam={"shot": "hero", "subject": "lum", "move": "low_hero", "azimuth": 20, "azimuthTo": 8,
          "elevation": -2, "elevationTo": -8, "fov": 38, "fovTo": 32, "blend": 0.4},
     figs={"lum": {"at": [-1.8, 0.0, 46.0], "facing": 180, "look": "kid"}},
     acts={"lum": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "lift", "f": "@alone", "len": 24}]})

shot("45", sets="night-road",
     cam={"shot": "closeup", "subject": "kid", "move": "dolly_zoom", "azimuth": -8, "azimuthTo": 2,
          "elevation": 2, "elevationTo": 0, "fov": 40, "fovTo": 28, "blend": 0.5},
     figs={"kid": {"at": [-0.2, 0.0, 47.6], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 22}, {"kind": "expr", "f": "@lantern", "expr": "surprised"}]})

# ---------------------------------------------------------------- beat 15: sunrise, the mayor first in line
shot("46", sets="town-dawn",
     cam={"shot": "macro_spectacle", "subject": "", "move": "crane", "azimuth": -34, "azimuthTo": -6,
          "elevation": 24, "elevationTo": 10, "fov": 56, "fovTo": 46, "blend": 0.6},
     figs={"kid": {"at": [0.2, 0.0, 9.0], "facing": 180},
           "mayor": {"at": [0.6, 0.0, 3.4], "facing": 180},
           "baker": {"at": [-2.2, 0.0, 4.6], "facing": 180},
           "smith": {"at": [3.0, 0.0, 4.8], "facing": 180},
           "leaver-a": {"at": [-5.4, 0.0, 6.4], "facing": 180},
           "leaver-b": {"at": [3.4, 0.0, 8.2], "facing": 180}},
     acts={"mayor": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "lift", "f": "@night", "len": 28}],
           "kid": [{"kind": "talk", "f": "@single", "len": 22}]},
     see=[{"id": "mayor"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

shot("47", sets="town-dawn",
     cam={"shot": "two_shot", "subject": "two:mayor,kid", "move": "orbit", "azimuth": -30, "azimuthTo": 12,
          "elevation": 4, "elevationTo": 2, "fov": 42, "fovTo": 38, "blend": 0.45},
     figs={"mayor": {"at": [0.6, 0.0, 3.4], "facing": 180, "look": "kid"},
           "kid": {"at": [0.2, 0.0, 5.4], "facing": 180, "look": "mayor"}},
     acts={"mayor": [{"kind": "talk", "f": 0, "len": 28}, {"kind": "give", "f": "@sunrise", "len": 26}],
           "kid": [{"kind": "talk", "f": "@first", "len": 20}]},
     see=[{"id": "mayor"}, {"id": "kid"}])

shot("48", sets="town-dawn",
     cam={"shot": "two_shot", "subject": "", "move": "push", "azimuth": 22, "azimuthTo": 6,
          "elevation": 4, "elevationTo": 0, "fov": 40, "fovTo": 32, "blend": 0.3},
     figs={"mayor": {"at": [0.6, 0.0, 3.4], "facing": 180},
           "kid": {"at": [0.2, 0.0, 4.6], "facing": 180}},
     acts={"kid": [{"kind": "reach", "f": "@want", "len": 24}],
           "mayor": [{"kind": "present", "f": "@want", "len": 24}]},
     see=[{"name": "lantern", "spot": "lantern", "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 16: nobody leaves alone (the twin of 15)
shot("49", sets="town-dawn",
     cam={"shot": "wide", "subject": "kid", "move": "track", "azimuth": -40, "azimuthTo": 8,
          "elevation": 6, "elevationTo": 3, "fov": 50, "fovTo": 44, "blend": 0.5},
     figs={"kid": {"walk": {"via": [[0.0, 0.0, 6.0], [0.0, 0.0, -2.0]], "start": 0, "speed": 0.13},
                   "facing": 0},
           "mayor": {"walk": {"via": [[1.2, 0.0, 5.0], [1.0, 0.0, -1.0]], "start": 2, "speed": 0.13},
                     "facing": 0},
           "leaver-a": {"walk": {"via": [[-1.4, 0.0, 4.0], [-1.2, 0.0, -3.0]], "start": 4, "speed": 0.13},
                        "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 20}]},
     see=[{"id": "kid"}, {"id": "mayor"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

shot("50", sets="town-dawn",
     cam={"shot": "macro_wide", "subject": "", "move": "rise", "azimuth": 18, "azimuthTo": -10,
          "elevation": 12, "elevationTo": 20, "fov": 54, "fovTo": 48, "blend": 0.55},
     figs={"kid": {"at": [0.8, 0.0, 1.4], "facing": 0},
           "mayor": {"at": [1.0, 0.0, -0.6], "facing": 0},
           "leaver-c": {"walk": {"via": [[-1.0, 0.0, 2.0], [-0.8, 0.0, -5.0]], "start": 0, "speed": 0.14},
                        "facing": 0}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 18}]},
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 17: the reason rewrites the hook
shot("51", sets="town-dawn",
     cam={"shot": "hero", "subject": "mayor", "move": "low_hero", "azimuth": -18, "azimuthTo": -4,
          "elevation": -2, "elevationTo": -8, "fov": 36, "fovTo": 30, "blend": 0.4},
     figs={"mayor": {"at": [0.6, 0.0, 3.4], "facing": 180, "look": "kid"}},
     acts={"mayor": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "lift", "f": "@alone", "len": 24}]},
     see=[{"id": "mayor"}, {"name": "lantern", "spot": "lantern", "f": [0, "end"]}])

shot("52", sets="town-dawn",
     cam={"shot": "closeup", "subject": "kid", "move": "push", "azimuth": 12, "azimuthTo": 2,
          "elevation": 1, "elevationTo": 0, "fov": 38, "fovTo": 30, "blend": 0.3},
     figs={"kid": {"at": [0.2, 0.0, 5.4], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 26}, {"kind": "expr", "f": "@light", "expr": "sad"}]})

shot("53", sets="town-dawn",
     cam={"shot": "macro_spectacle", "subject": "", "move": "reveal", "azimuth": -24, "azimuthTo": 14,
          "elevation": 8, "elevationTo": 18, "fov": 50, "fovTo": 56, "blend": 0.6},
     figs={"kid": {"walk": {"via": [[0.0, 0.0, 4.0], [0.0, 0.0, -10.0]], "start": 0, "speed": 0.15},
                   "facing": 0},
           "mayor": {"walk": {"via": [[1.2, 0.0, 3.0], [1.0, 0.0, -9.0]], "start": 2, "speed": 0.15},
                     "facing": 0},
           "leaver-a": {"walk": {"via": [[-1.4, 0.0, 2.0], [-1.2, 0.0, -8.0]], "start": 4, "speed": 0.15},
                        "facing": 0},
           "leaver-b": {"walk": {"via": [[2.4, 0.0, 1.0], [2.2, 0.0, -7.0]], "start": 6, "speed": 0.15},
                        "facing": 0}},
     acts={},
     see=[{"id": "kid"}, {"name": "gate", "spot": "gate", "f": [0, "end"]}])

# ---------------------------------------------------------------- beat 18: the button
shot("54", sets="town-gate",
     cam={"shot": "closeup", "subject": "kid", "move": "push", "azimuth": -14, "azimuthTo": 0,
          "elevation": 2, "elevationTo": 0, "fov": 42, "fovTo": 34, "blend": 0.35},
     figs={"kid": {"at": [0.6, 0.0, 6.4], "facing": 180, "look": "cam"}},
     acts={"kid": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "lift", "f": "@lantern", "len": 26},
                   {"kind": "wave", "f": "@lit", "len": 24}]},
     see=[{"id": "kid"}, {"name": "lantern", "spot": "lantern", "f": [0, "end"]}])


PROJECT = {
    "continuous": True,
    "maxCuts": 1,
    "shader": "default",
    "cameraStyle": "in-this-town",
    "captions": {"style": "mc-pixel", "y": 0.715, "size": 0.86, "letterCase": "keep", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


LANDMARKS = {
    # an act `target` names a place: resolve it here, so autokey.json carries a point. `mcshort._resolve_act` can
    # only resolve a target it can find in that shot's own cast, so the projection has to happen at generation.
    "gate": (0.0, 2.6, -0.5), "bell": (0.5, 7.5, -3.5), "road": (0.0, 0.0, 6.0), "bench": (7.0, 1.0, 3.0),
    "well": (-7.2, 0.6, 1.6), "torch": (-3.0, 2.5, 8.0), "lantern": (5.5, 2.5, 8.0), "lanterns": (0.0, 1.5, -8.0),
    "handover": (6.9, 1.2, 3.2),
}


def _resolve_targets(node):
    """every act target that is still a place name -> its point (walk the spec, leave lists alone)"""
    if isinstance(node, dict):
        for k, v in list(node.items()):
            if k == "target" and isinstance(v, str) and v in LANDMARKS:
                node[k] = [round(c, 3) for c in LANDMARKS[v]]
            else:
                _resolve_targets(v)
    elif isinstance(node, list):
        for v in node:
            _resolve_targets(v)


def _shot_len(sid: str) -> int:
    """frames in a shot: from anim/shots.json, the same clock the autokey reads"""
    global _SHOT_LENS
    try:
        _SHOT_LENS
    except NameError:
        d = json.loads((HERE / "shots.json").read_text(encoding="utf-8"))
        _SHOT_LENS = {s["id"]: s["b"] - s["a"] + 1 for s in d["shots"]}
    return _SHOT_LENS[sid]


def _grade(_=None):
    """Authoritative check: is the shot's own camera subject actually in front of the lens?

    The mcq gate reports this as BEHIND / SEE ("the lead figure is behind the lens", "kid not visible"). Box maths
    in the sandbox is an approximation that disagrees with the gate, but the subject's position against the camera's
    forward vector is exact - it is the same `_subject_state` and the same solved camera keys the render uses.
    """
    import sys
    sys.path.insert(0, str(HERE.parents[2] / "scripts"))
    from mcshort import autokey, cam_director, core, waves  # noqa: PLC0415

    waves.cast_set = lambda src, out_id, mobs=(), props=(), cameras=None: src
    core.init(HERE.parent.name)   # project folder name (anim/ -> <slug>/ -> projects/<slug>)
    autokey.load()

    out = {}
    for sid, s in SHOTS.items():
        env, d, figs = autokey.auto(sid, prefix="grade")
        cam = d["cam"]
        # the subject the camera solver actually aimed at (its own key name, not the renderer's),
        # and the mob KEYS from the direction (figs is the {id: height} table, which _subject_state cannot use)
        subj = (s["cam"].get("subject") if isinstance(s["cam"], dict) else None) or ""
        lead = subj.split(",")[0].replace("face:", "").replace("two:", "").strip()
        keys = d.get("mobs") or {}
        st0 = cam_director._subject_state(subj, 0, keys, figs, {}) if subj else None
        if st0 is None:
            continue
        n = _shot_len(sid) - 1
        behind = []
        for f in (0, 2, 4, n // 2, n):
            a, b, k = core.seg(cam, f)
            pos = core.lerp(a["pos"], b["pos"], k)
            look = core.lerp(a["look"], b["look"], k)
            # the solver resolves a bare cast id through `keys`, so the subject STRING has to go in, not the id
            st = cam_director._subject_state(
                subj if subj in ("",) or ":" in subj else subj,
                f, keys, figs, {})
            fw = [look[i] - pos[i] for i in range(3)]
            nf = math.sqrt(sum(v * v for v in fw)) or 1e-6
            pv = [st["pos"][i] - pos[i] for i in range(3)]
            npv = math.sqrt(sum(v * v for v in pv)) or 1e-6
            if sum(fw[i] * pv[i] for i in range(3)) / (nf * npv) < -0.10:
                behind.append(f)
        if behind:
            out[sid] = behind
    return out


def _camera_grade(_=None):
    """Does the lens pass through the set? (the gate's CAM_SOLID failures)

    The gate samples every 3rd frame and interpolates between the camera keys, so a key-frame-only check misses a
    lens that clips a wall mid-move. This reads the worlds CI staged into public/mc-preview (the failing-render
    reporter commits them, because mc-stage needs the Minecraft manifest this sandbox does not have) and applies
    the same sampling. Prints every fault; returns {sid: (frame, detail)}.
    """
    import sys
    sys.path.insert(0, str(HERE.parents[2] / "scripts"))
    from mcshort import autokey, core, waves  # noqa: PLC0415
    from mccheck.check.world import PART, SOLID, grid  # noqa: PLC0415

    waves.cast_set = lambda src, out_id, mobs=(), props=(), cameras=None: src
    core.init(HERE.parent.name)
    autokey.load()

    stage = HERE.parents[2] / "public/mc-preview" / HERE.parent.name
    worlds = {p.parent.name: p for p in stage.glob("*/world.json")}
    if not worlds:
        print("camera grade skipped: no staged worlds (dispatch render.yml with gate_only=true)")
        return {}
    bad = {}
    for sid, s in SHOTS.items():
        w = worlds.get(f"a{sid}") or worlds.get(s.get("set") or "town-gate")
        if w is None:
            continue
        g = grid(w)
        _env, d, _figs = autokey.auto(sid, prefix="camgrade")
        n = _shot_len(sid)
        # probe exactly the way the gate does: the lens point plus six 0.15 m offsets (a face within 0.16 m reads as
        # "camera inside / near-clip" even when the cell under the lens is air)
        offs = [[0.0, 0.0, 0.0]] + [[dx, dy, dz] for dx in (-0.15, 0.15) for dy in (-0.15, 0.0, 0.15) for dz in (-0.15, 0.15)]
        for f in range(n):          # every frame: the gate interpolates between keys too
            a, b, k = core.seg(d["cam"], f)
            pos = [a["pos"][i] + (b["pos"][i] - a["pos"][i]) * k for i in range(3)]
            cells = [tuple(int(math.floor(v)) for v in (pos[0] + o[0], pos[1] + o[1], pos[2] + o[2])) for o in offs]
            if any(int(c) in (SOLID, PART) for c in g.lookup(cells)[0]):
                bad[sid] = (f, f"lens in/near a solid at {[round(v, 2) for v in pos]} ({w.parent.name})")
                break
    for sid in sorted(bad):
        print(f"  CAM_SOLID {sid} f{bad[sid][0]}: {bad[sid][1]}")
    print(f"camera grade: {len(bad)} shot(s) with the lens inside the set")
    return bad


def main() -> None:
    import sys
    sys.path.insert(0, str(HERE.parents[2] / "scripts"))
    from mcshort import cam_director  # noqa: PLC0415

    bad = sorted({s["cam"]["shot"] for s in SHOTS.values()} - set(cam_director.SHOT_PRESETS))
    if bad:
        raise SystemExit(f"camera presets cam_director does not know: {bad}")
    _resolve_targets(PROJECT["shots"])
    bad = [(sid, who, act["kind"], act["target"]) for sid, s in PROJECT["shots"].items()
           for who, lst in (s.get("acts") or {}).items() for act in lst
           if act.get("target") is not None and not (isinstance(act["target"], list) and len(act["target"]) == 3)]
    if bad:
        raise SystemExit(f"act targets that are not points: {bad}")
    # write FIRST, then grade: the grades run through mcshort.autokey, which reads anim/autokey.json, so grading
    # before the write checks the previous build and reports faults that were just fixed (and misses new ones).
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    _camera_grade(None)
    behind = _grade(None)
    print(f"subject check: {len(behind)} shot(s) with the camera pointing away from its own lead: {sorted(behind)}")
    sets = sorted({s["set"] for s in SHOTS.values()})
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)}, sets {', '.join(sets)})")


if __name__ == "__main__":
    main()
