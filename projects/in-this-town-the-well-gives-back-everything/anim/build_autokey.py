#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-well-gives-back-everything`.

39 shots, one per narration cue:
  01-04  day   the rule at the well: the baker's bread comes back
  05-09  day   Lina's red scarf, the gift at the east doorstep
  10-16  night the fight, the first throw, the quiet water
  17-19  day   dawn: the scarf on the stones, wrung out
  20-22  night/day  thrown again, hidden in his coat
  23-25  night/day  the third throw; laughing, then small
  26-33  night the fourth night: Lina finds him, the scarf goes round his neck
  34-37  day   that winter: worn daily, past the well, the baker waving
  38-39  day   the closing wide + the apology said out loud (fadeBlack)

Every named thing is on screen at its word: scarf/bread are real held/resting
props, throws/drops/pickups/handoffs use ShotBuilder `actions` (real reach +
item flight + held switches). Well shots use apology-style manual south-side
camera keys (raw.cam) so the camera never sits inside the well posts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import build_cast, face_yaw  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))

WATER = S["well_water"]          # [1.5, 0.55, -0.5]
RIM = S["well_rim"]              # [1.5, 1.06, 0.5] south rim top, where things come back
HERO_E = S["well_east"]          # [3.4, 0, 0.9] east of the well, facing west into it
HERO_W = S["well_west"]          # [-1.6, 0, 2.2]
HERO_W2 = [-1.2, 0.0, 1.9]       # west kneel spot for dawn pickups
SOUTH_A = S["well_south_a"]      # [0.6, 0, 2.6]
SOUTH_B = S["well_south_b"]      # [2.4, 0, 2.6]
BAKER_SPOT = S["baker"]          # [-8.5, 0, 4.8]
EAST_STEP = S["east_doorstep"]   # [12.2, 0, 2.4]
HERO_GIFT = [10.7, 0.0, 2.9]

F2 = face_yaw


def cam2(n, p0, l0, fov0, p1, l1, fov1):
    """two exact camera keys (start / end) for a shot the auto-director cannot place safely"""
    return [{"f": 0, "pos": p0, "look": l0, "fov": fov0, "ease": "inOut"},
            {"f": n, "pos": p1, "look": l1, "fov": fov1, "ease": "inOut"}]


def dust(f, at, colors=("#9ecfff", "#ffffff", "#6b7f9a"), n=10, speed=1.8):
    return {"f": f, "at": at, "colors": list(colors), "n": n, "speed": speed}


SCARF_HERO = [{"id": "scarf", "item": "red_wool", "heldBy": "hero"}]
SCARF_FRIEND = [{"id": "scarf", "item": "red_wool", "heldBy": "friend"}]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_hero",
        "friend": "itt_girl",
        "baker": "villager_butcher",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)

    # ================================================================ 01 hook: the rule at the well
    sb.add_shot(
        "01", set_name="scene-day", subject="two:hero,baker", shot="three_quarter",
        card="Hook: hero presents the well on '@well' | Size=3/4 wide on the square, SW camera",
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, RIM), "look": RIM},
            "friend": {"at": SOUTH_A, "facing": 0, "look": "cam"},
            "baker": {"at": HERO_W, "facing": -90, "look": WATER},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "present", "f": 8, "len": 24, "target": RIM}],
            "friend": [{"kind": "wave", "f": 18, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "baker": [{"kind": "present", "f": 30, "len": 24, "target": WATER},
                      {"kind": "expr", "f": 34, "expr": "happy"}],
        },
        props=[{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"cam": cam2(80, [-5.0, 2.6, 11.5], [1.2, 1.0, 1.0], 54, [-5.3, 2.5, 11.2], [1.2, 1.0, 1.0], 50)},
    )

    # ================================================================ 02 whatever you threw in...
    sb.add_shot(
        "02", set_name="scene-day", subject="two:baker,hero", shot="two_shot",
        card="Rule stated over the baker at the well rim | Size=two-shot, baker foreground",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, RIM), "look": RIM},
            "friend": {"at": "prev", "facing": F2(SOUTH_A, HERO_W), "look": "baker"},
            "baker": {"at": "prev", "facing": -90, "look": WATER},
        },
        acts={
            "baker": [{"kind": "present", "f": 6, "len": 24, "target": WATER},
                      {"kind": "expr", "f": 14, "expr": "happy"}],
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "nod", "f": 26, "n": 2}],
        },
        props=[{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"cam": cam2(80, [-4.4, 2.2, 10.8], [0.9, 1.0, 1.1], 50, [-4.7, 2.1, 10.5], [0.9, 1.0, 1.1], 47)},
    )

    # ================================================================ 03 the baker throws stale bread in
    sb.add_shot(
        "03", set_name="scene-day", subject="two:baker,hero", shot="medium",
        card="Baker drops the bread into the well on '@threw' | Size=medium profile pair",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, RIM), "look": RIM},
            "friend": {"at": "prev", "facing": F2(SOUTH_A, HERO_W), "look": "baker"},
            "baker": {"at": "prev", "facing": -90, "look": WATER},
        },
        acts={
            "baker": [{"kind": "throw", "f": "@threw-6", "target": WATER},
                      {"kind": "expr", "f": "@bread", "expr": "happy"}],
            "hero": [{"kind": "talk", "f": 0, "len": 9999}],
        },
        props=[{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"held": {"baker": [{"f": 0, "item": "loaf"}]},
             "cam": cam2(80, [-4.0, 2.0, 10.2], [0.9, 1.0, 1.1], 50, [-4.3, 1.95, 9.9], [0.9, 1.0, 1.1], 47)},
        actions=[{"do": "drop_prop", "who": "baker", "item": "bread",
                  "from": [-1.0, 1.05, 1.7], "to": WATER, "f": "@threw", "toss": 4}],
    )

    # ================================================================ 04 next dawn, bread back on top
    sb.add_shot(
        "04", set_name="scene-day", subject="two:baker,hero", shot="hero",
        card="Bread rests on the rim from f0; baker picks it up on '@bread' | Size=hero 3/4",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, RIM), "look": RIM},
            "friend": {"at": "prev", "facing": 0, "look": "cam"},
            "baker": {"walk": {"via": ["prev", [0.2, 0.0, 1.5]], "speed": 0.06},
                      "facing": F2([0.2, 0.0, 1.5], RIM), "look": RIM},
        },
        acts={
            "baker": [{"kind": "expr", "f": "@bread", "expr": "happy"},
                      {"kind": "nod", "f": "@bread+12", "n": 2}],
            "hero": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
            "friend": [{"kind": "bounce", "f": "@bread", "len": 22}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
        },
        raw={"cam": cam2(80, [4.6, 2.2, 9.8], [1.0, 1.0, 1.1], 50, [4.3, 2.1, 9.5], [1.0, 1.0, 1.1], 47),
             "bursts": [dust("@bread", [RIM[0], 1.3, RIM[2]], ("#ffd9a0", "#ffffff", "#c98f4e"), 10, 1.6)]},
        actions=[{"do": "pickup", "who": "baker", "item": "bread", "from": RIM, "f": "@bread"}],
    )

    # ================================================================ 05 the gift: Lina presents the scarf
    sb.add_shot(
        "05", set_name="scene-day", cut=True, subject="two:friend,hero", shot="two_shot",
        card="NEW SCENE (east doorstep): Lina presents the red scarf on '@scarf' | Size=two-shot profile",
        figs={
            "friend": {"at": EAST_STEP, "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
            "hero": {"at": HERO_GIFT, "facing": F2(HERO_GIFT, EAST_STEP), "look": "friend"},
        },
        acts={
            "friend": [{"kind": "present", "f": "@scarf-6", "len": 26, "target": [11.0, 1.1, 2.8]},
                       {"kind": "expr", "f": 8, "expr": "happy"}],
            "hero": [{"kind": "reach", "f": "@scarf-2", "len": 20, "target": [12.0, 1.1, 2.5]},
                     {"kind": "expr", "f": "@scarf", "expr": "happy"}],
        },
        props=SCARF_FRIEND,
        raw={"tags": ["_scene"],
             "cam": cam2(80, [13.5, 2.0, 10.5], [11.2, 1.05, 2.4], 50, [13.2, 1.9, 10.2], [11.2, 1.05, 2.4], 47)},
    )

    # ================================================================ 06 folded neat, handed over
    sb.add_shot(
        "06", set_name="scene-day", subject="two:friend,hero", shot="three_quarter",
        card="Scarf folds in her hands then handoff on '@handed' | Size=3/4 pair",
        figs={
            "friend": {"at": "prev", "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
            "hero": {"at": "prev", "facing": F2(HERO_GIFT, EAST_STEP), "look": "friend"},
        },
        acts={
            "friend": [{"kind": "lookHands", "f": 2, "len": 30}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 30, "n": 2}],
        },
        raw={"cam": cam2(80, [13.2, 1.9, 10.2], [11.2, 1.05, 2.4], 50, [12.9, 1.85, 9.9], [11.2, 1.05, 2.4], 47)},
        actions=[{"do": "handoff", "from": "friend", "to": "hero", "item": "red_wool", "f": "@handed"}],
    )

    # ================================================================ 07 bright red in the sun
    sb.add_shot(
        "07", set_name="scene-day", subject="hero", shot="hero",
        card="Hero holds the scarf up on '@red' | Size=low hero 3/4",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_GIFT, EAST_STEP), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "present", "f": "@red", "len": 30, "target": [11.6, 1.5, 2.4]},
                     {"kind": "expr", "f": "@red", "expr": "happy"}],
            "friend": [{"kind": "nod", "f": "@red+10", "n": 2}, {"kind": "expr", "f": 8, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [12.6, 1.7, 9.2], [11.0, 1.1, 2.6], 48, [12.3, 1.65, 8.9], [11.0, 1.1, 2.6], 45)},
    )

    # ================================================================ 08 carried it everywhere: walk west
    sb.add_shot(
        "08", set_name="scene-day", subject="hero", shot="medium",
        card="Hero walks west along the street carrying the scarf | Size=medium tracking profile",
        figs={
            "hero": {"walk": {"via": ["prev", [6.0, 0.0, 4.4]], "speed": 0.075}},
            "friend": {"at": "prev", "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}],
            "friend": [{"kind": "wave", "f": 8, "len": 26}, {"kind": "expr", "f": 8, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [10.5, 2.2, 11.5], [8.6, 1.0, 3.2], 52, [8.0, 2.1, 11.0], [7.6, 1.0, 3.4], 50)},
    )

    # ================================================================ 09 wore it down to the well
    sb.add_shot(
        "09", set_name="scene-day", subject="hero", shot="wide",
        card="Hero arrives at the well still holding the scarf, looks in | Size=wide approach",
        figs={
            "hero": {"walk": {"via": ["prev", [3.6, 0.0, 1.6]], "speed": 0.075}, "look": WATER},
            "friend": {"at": "prev", "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "point", "f": "@well-6", "len": 20, "target": WATER}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [5.5, 2.6, 11.0], [3.2, 1.0, 1.6], 54, [4.6, 2.4, 10.4], [2.8, 1.0, 1.4], 51)},
    )

    # ================================================================ 10 cold night: Lina hums by the well
    sb.add_shot(
        "10", set_name="scene-night", cut=True, subject="two:hero,friend", shot="two_shot",
        card="Night well, Lina humming (sway) on '@hummed' | Size=wide two-shot across the rim",
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, HERO_W), "look": "friend"},
            "friend": {"at": HERO_W, "facing": F2(HERO_W, HERO_E), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "bounce", "f": "@hummed", "len": 48}, {"kind": "expr", "f": 8, "expr": "happy"}],
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 14, "expr": "happy"}],
        },
        raw={"cam": cam2(80, [0.8, 2.2, 11.5], [1.2, 1.0, 1.2], 52, [0.6, 2.1, 11.9], [1.2, 1.0, 1.2], 50)},
    )

    # ================================================================ 11 mocked the tune, too loud
    sb.add_shot(
        "11", set_name="scene-night", subject="two:hero,friend", shot="three_quarter",
        card="Hero blurts the mockery on '@mocked'; Lina recoils | Size=3/4 pair push",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, HERO_W), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(HERO_W, HERO_E), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": "@mocked-4", "len": 60},
                     {"kind": "point", "f": "@mocked", "len": 22, "target": HERO_W}],
            "friend": [{"kind": "doubleTake", "f": "@mocked"}, {"kind": "expr", "f": "@mocked", "expr": "shock"},
                       {"kind": "headDrop", "f": "@mocked+18", "len": 28}, {"kind": "expr", "f": "@mocked+20", "expr": "sad"}],
        },
        raw={"cam": cam2(80, [0.6, 2.0, 10.2], [1.2, 1.05, 1.3], 50, [0.4, 1.9, 9.8], [1.2, 1.05, 1.3], 47)},
    )

    # ================================================================ 12 the fight: she turns away first
    sb.add_shot(
        "12", set_name="scene-night", subject="two:hero,friend", shot="medium",
        card="Lina walks away east into the dark street on '@away' | Size=medium, exit declared",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, HERO_W), "look": "friend"},
            "friend": {"walk": {"via": ["prev", [9.5, 0.0, 4.6]], "speed": 0.08}},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": "@away", "len": 30}, {"kind": "expr", "f": "@away", "expr": "sad"}],
            "friend": [{"kind": "armsCrossed", "f": 4, "len": 26}, {"kind": "expr", "f": 6, "expr": "angry"}],
        },
        raw={"tags": ["exit:friend@52-end"],
             "cam": cam2(80, [2.2, 2.1, 11.0], [2.2, 1.0, 1.8], 52, [3.4, 2.0, 11.4], [3.0, 1.0, 2.2], 50)},
    )

    # ================================================================ 13 alone holding her scarf
    sb.add_shot(
        "13", set_name="scene-night", cut=True, subject="hero", shot="hero",
        card="NEW SCENE: hero alone at the well holding the scarf | Size=hero 3/4",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 2, "len": 60},
                     {"kind": "headDrop", "f": 24, "len": 34}, {"kind": "expr", "f": 10, "expr": "sad"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"],
             "cam": cam2(80, [0.2, 1.9, 8.8], [2.6, 1.0, 0.9], 48, [0.0, 1.85, 8.5], [2.6, 1.0, 0.9], 45)},
    )

    # ================================================================ 14 so I threw it in
    sb.add_shot(
        "14", set_name="scene-night", subject="hero", shot="low_angle",
        card="Scarf drops into the well water on '@threw' | Size=low 3/4, throw gesture",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "throw", "f": "@threw-6", "target": WATER},
                     {"kind": "expr", "f": "@threw", "expr": "sad"}],
        },
        props=SCARF_HERO,
        raw={"held": {"hero": [{"f": 0, "item": "scarf"}]},
             "cam": cam2(80, [0.0, 1.7, 8.5], [2.6, 1.0, 0.9], 48, [-0.2, 1.65, 8.2], [2.6, 1.0, 0.9], 45),
             "bursts": [dust("@threw+8", WATER, ("#9ecfff", "#ffffff", "#5f7fa6"), 12, 2.0)]},
        actions=[{"do": "drop_prop", "who": "hero", "item": "red_wool",
                  "from": [2.9, 1.05, 0.3], "to": WATER, "f": "@threw", "toss": 4}],
    )

    # ================================================================ 15 waited, listened for a splash
    sb.add_shot(
        "15", set_name="scene-night", subject="hero", shot="three_quarter",
        card="Hero steps back south and listens toward the well on '@splash' | Size=3/4, well behind",
        figs={
            "hero": {"walk": {"via": ["prev", [3.6, 0.0, 5.4]], "speed": 0.07},
                     "facing": F2([3.6, 0.0, 5.4], WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": "@splash-6", "len": 40}, {"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={"cam": cam2(80, [-0.6, 1.8, 9.8], [2.8, 1.0, 2.0], 49, [0.0, 1.75, 10.1], [3.0, 1.0, 2.4], 46),
             "bursts": [dust("@splash", [WATER[0], 0.8, WATER[2]], ("#9ecfff", "#ffffff"), 6, 1.2)]},
    )

    # ================================================================ 16 the water stayed quiet and dark
    sb.add_shot(
        "16", set_name="scene-night", subject={"at": WATER}, shot="high_angle",
        card="High angle: hero kneels south listening, dark well water centre on '@quiet' | Size=high",
        figs={
            "hero": {"at": "prev", "facing": F2([3.6, 0.0, 5.4], WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 6, "len": 50}],
        },
        raw={"cam": cam2(80, [2.8, 3.6, 11.0], [2.4, 0.9, 1.6], 52, [2.6, 3.4, 10.7], [2.4, 0.9, 1.6], 49)},
    )

    # ================================================================ 17 dawn: the scarf lay on the stones
    sb.add_shot(
        "17", set_name="scene-day", cut=True, subject={"at": RIM}, shot="medium",
        card="Scarf rests on the rim from f0; hero reacts on '@scarf' | Size=medium SE camera",
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@scarf"}, {"kind": "expr", "f": "@scarf", "expr": "shock"},
                     {"kind": "kneel", "f": "@scarf+10", "len": 40}],
        },
        raw={"cam": cam2(80, [5.0, 2.2, 9.0], [0.6, 1.0, 0.9], 50, [4.7, 2.1, 8.7], [0.6, 1.0, 0.9], 47),
             "bursts": [dust("@scarf", [RIM[0], 1.3, RIM[2]], ("#ff6b5a", "#ffffff", "#9ecfff"), 8, 1.4)]},
        actions=[{"do": "pickup", "who": "hero", "item": "red_wool", "from": RIM, "f": "@scarf+14"}],
    )

    # ================================================================ 18 wet, cold, still red: he holds it
    sb.add_shot(
        "18", set_name="scene-day", subject="hero", shot="hero",
        card="Hero holds the wet scarf, droplets burst on '@wet' | Size=hero 3/4",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_W2, RIM), "look": "cam"},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 2, "len": 60},
                     {"kind": "expr", "f": "@wet", "expr": "sad"}, {"kind": "headDrop", "f": "@cold+6", "len": 26}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [3.0, 1.8, 7.2], [-0.6, 1.05, 1.7], 46, [2.8, 1.75, 6.9], [-0.6, 1.05, 1.7], 43),
             "bursts": [dust("@wet+2", [-0.5, 1.1, 1.6], ("#9ecfff", "#ffffff"), 8, 1.6),
                        dust("@red+8", [-0.5, 1.1, 1.6], ("#ff6b5a", "#ffb0a0"), 6, 1.4)]},
    )

    # ================================================================ 19 wrung the water out twice
    sb.add_shot(
        "19", set_name="scene-day", subject="hero", shot="three_quarter",
        card="Two wringing waves on '@twice' framing; droplet bursts | Size=3/4",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_W2, RIM), "look": "cam"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 6, "len": 20}, {"kind": "wave", "f": 40, "len": 20},
                     {"kind": "lookHands", "f": 4, "len": 60}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [2.6, 1.8, 7.0], [-0.7, 1.05, 1.7], 47, [2.4, 1.75, 6.8], [-0.7, 1.05, 1.7], 44),
             "bursts": [dust(14, [-0.5, 1.1, 1.6], ("#9ecfff", "#ffffff"), 10, 1.8),
                        dust(48, [-0.5, 1.1, 1.6], ("#9ecfff", "#ffffff"), 10, 1.8)]},
    )

    # ================================================================ 20 that night, thrown again
    sb.add_shot(
        "20", set_name="scene-night", cut=True, subject="hero", shot="low_angle",
        card="Night: scarf drops in again on '@threw' | Size=low 3/4 SW camera",
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "throw", "f": "@threw-6", "target": WATER},
                     {"kind": "expr", "f": "@threw", "expr": "angry"}],
        },
        props=SCARF_HERO,
        raw={"held": {"hero": [{"f": 0, "item": "scarf"}]},
             "cam": cam2(80, [-0.4, 1.8, 8.4], [2.5, 1.0, 0.6], 48, [-0.6, 1.75, 8.1], [2.5, 1.0, 0.6], 45),
             "bursts": [dust("@threw+8", WATER, ("#9ecfff", "#ffffff", "#5f7fa6"), 12, 2.0)]},
        actions=[{"do": "drop_prop", "who": "hero", "item": "red_wool",
                  "from": [2.9, 1.05, 0.3], "to": WATER, "f": "@threw", "toss": 5}],
    )

    # ================================================================ 21 dawn: it lay there again
    sb.add_shot(
        "21", set_name="scene-day", cut=True, subject={"at": RIM}, shot="two_shot",
        card="Dawn again from f0 on the rim; pickup on '@lay' | Size=two-shot high SE",
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@lay"}, {"kind": "expr", "f": "@lay", "expr": "shock"},
                     {"kind": "shrug", "f": "@again-4", "len": 24}],
        },
        raw={"cam": cam2(80, [5.4, 2.5, 9.4], [0.5, 1.0, 0.9], 52, [5.1, 2.4, 9.1], [0.5, 1.0, 0.9], 49)},
        actions=[{"do": "pickup", "who": "hero", "item": "red_wool", "from": RIM, "f": "@lay+16"}],
    )

    # ================================================================ 22 hid it under his coat: walk west
    sb.add_shot(
        "22", set_name="scene-day", subject="hero", shot="medium",
        card="Hero walks west hugging the scarf to his chest on '@coat' | Size=medium street profile",
        figs={
            "hero": {"walk": {"via": ["prev", [-1.6, 0.0, 4.8], [-7.0, 0.0, 4.5]], "speed": 0.08}},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "patChest", "f": "@coat-4", "len": 30}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [-2.5, 2.2, 11.5], [-3.6, 1.0, 3.2], 52, [-4.2, 2.1, 11.0], [-4.8, 1.0, 3.6], 50)},
    )

    # ================================================================ 23 the third night, thrown harder
    sb.add_shot(
        "23", set_name="scene-night", cut=True, subject="hero", shot="hero",
        card="Hard throw on '@threw' with camera shake | Size=hero low 3/4",
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "throw", "f": "@threw-8", "target": WATER},
                     {"kind": "expr", "f": "@threw", "expr": "angry"}],
        },
        props=SCARF_HERO,
        raw={"held": {"hero": [{"f": 0, "item": "scarf"}]},
             "cam": cam2(80, [0.2, 1.7, 8.2], [2.5, 1.0, 0.7], 47, [0.0, 1.6, 7.9], [2.5, 1.0, 0.7], 44),
             "bursts": [dust("@threw+8", WATER, ("#9ecfff", "#ffffff", "#5f7fa6"), 16, 2.4)]},
        actions=[{"do": "drop_prop", "who": "hero", "item": "red_wool",
                  "from": [2.9, 1.05, 0.3], "to": WATER, "f": "@threw", "toss": 6}],
        shake=[["@threw", 0.1], ["@threw+12", 0.0]],
    )

    # ================================================================ 24 still, at dawn, it came back
    sb.add_shot(
        "24", set_name="scene-day", cut=True, subject={"at": RIM}, shot="high_angle",
        card="Third dawn: scarf on the rim from f0, pickup on '@came' | Size=high SE",
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@scarf"}, {"kind": "expr", "f": "@scarf", "expr": "shock"}],
        },
        raw={"cam": cam2(80, [4.6, 2.7, 9.2], [0.5, 1.0, 0.9], 52, [4.3, 2.6, 8.9], [0.5, 1.0, 0.9], 49),
             "bursts": [dust("@came", [RIM[0], 1.3, RIM[2]], ("#ff6b5a", "#ffffff", "#9ecfff"), 8, 1.4)]},
        actions=[{"do": "pickup", "who": "hero", "item": "red_wool", "from": RIM, "f": "@came"}],
    )

    # ================================================================ 25 laughed once, then felt small
    sb.add_shot(
        "25", set_name="scene-day", subject="hero", shot="three_quarter",
        card="Short laugh bounce on '@laughed', then head drop sad | Size=3/4 portrait",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_W2, RIM), "look": "cam"},
        },
        acts={
            "hero": [{"kind": "bounce", "f": "@laughed", "len": 16}, {"kind": "expr", "f": "@laughed", "expr": "happy"},
                     {"kind": "headDrop", "f": "@small-4", "len": 34}, {"kind": "expr", "f": "@small", "expr": "sad"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [2.8, 1.8, 6.9], [-0.7, 1.05, 1.7], 45, [2.6, 1.75, 6.7], [-0.7, 1.05, 1.7], 42)},
    )

    # ================================================================ 26 fourth night: Lina finds him
    sb.add_shot(
        "26", set_name="scene-night", cut=True, subject="two:hero,friend", shot="wide",
        card="Lina walks in from the east street to the south rim on '@found' | Size=wide pair",
        figs={
            "hero": {"at": SOUTH_A, "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"walk": {"via": [[8.0, 0.0, 4.2], [4.5, 0.0, 3.2], SOUTH_B], "speed": 0.08}, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 2, "len": 60}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "friend": [{"kind": "expr", "f": "@found", "expr": "worried"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [1.5, 2.3, 11.2], [1.8, 1.0, 2.2], 53, [1.4, 2.2, 10.9], [1.7, 1.0, 2.2], 50)},
    )

    # ================================================================ 27 "You keep throwing my scarf away"
    sb.add_shot(
        "27", set_name="scene-night", subject="two:friend,hero", shot="two_shot",
        card="Lina's line: talk + point at hero on '@away' in front of the well | Size=two-shot profile",
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999},
                       {"kind": "point", "f": "@away-8", "len": 24, "target": [SOUTH_A[0], 1.2, SOUTH_A[2]]},
                       {"kind": "expr", "f": 10, "expr": "sad"}],
            "hero": [{"kind": "headDrop", "f": "@scarf+8", "len": 30}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [1.5, 1.95, 9.6], [1.5, 1.05, 2.0], 49, [1.3, 1.9, 9.3], [1.5, 1.05, 2.0], 46)},
    )

    # ================================================================ 28 "I was scared you hated me"
    sb.add_shot(
        "28", set_name="scene-night", subject="two:hero,friend", shot="hero",
        card="Hero's line: talk with head drop; Lina softens | Size=hero 3/4 pair",
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": "@hated", "len": 30}, {"kind": "expr", "f": "@hated", "expr": "sad"}],
            "friend": [{"kind": "expr", "f": "@hated", "expr": "sad"}, {"kind": "nod", "f": "@hated+16", "n": 2}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [1.3, 1.9, 9.3], [1.5, 1.05, 2.0], 49, [1.1, 1.85, 9.0], [1.5, 1.05, 2.0], 46)},
    )

    # ================================================================ 29 still held the wet red scarf
    sb.add_shot(
        "29", set_name="scene-night", subject="two:hero,friend", shot="medium",
        card="Hero presents the wet scarf; Lina reaches for it on '@scarf' | Size=medium pair",
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "present", "f": "@scarf-4", "len": 30, "target": [2.0, 1.1, SOUTH_B[2]]},
                     {"kind": "lookHands", "f": 2, "len": 34}],
            "friend": [{"kind": "reach", "f": "@scarf", "len": 26, "target": [1.0, 1.1, SOUTH_A[2]]},
                       {"kind": "expr", "f": 12, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [1.1, 1.85, 9.0], [1.5, 1.05, 2.1], 48, [0.9, 1.8, 8.8], [1.5, 1.05, 2.1], 45),
             "bursts": [dust("@wet", [1.2, 1.1, 2.5], ("#9ecfff", "#ff6b5a"), 8, 1.4)]},
    )

    # ================================================================ 30 she took the scarf from my hands
    # (pair relocated to Lina's east street for the turn — a declared scene cut, zone change)
    HERO_T = [12.6, 0.0, 3.4]
    FRIEND_T = [14.0, 0.0, 3.4]
    sb.add_shot(
        "30", set_name="scene-night", cut=True, subject="two:hero,friend", shot="three_quarter",
        card="NEW SCENE (east street): handoff hero->Lina on '@took' | Size=3/4 pair",
        figs={
            "hero": {"at": HERO_T, "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": FRIEND_T, "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "nod", "f": "@scarf+10", "n": 2}],
            "friend": [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
        raw={"tags": ["_scene"],
             "cam": cam2(80, [13.3, 1.9, 11.0], [13.3, 1.05, 3.2], 48, [13.1, 1.85, 10.7], [13.3, 1.05, 3.2], 45)},
        actions=[{"do": "handoff", "from": "hero", "to": "friend", "item": "red_wool", "f": "@took"}],
    )

    # ================================================================ 31 wrapped it round my neck
    sb.add_shot(
        "31", set_name="scene-night", subject="two:friend,hero", shot="two_shot",
        card="Scarf flies to hero's neck on '@wrapped'; friend reach, hero happy tears | Size=two-shot",
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "reach", "f": "@wrapped", "len": 30, "target": [HERO_T[0], 1.45, HERO_T[2]]},
                       {"kind": "expr", "f": "@neck", "expr": "happy"}],
            "hero": [{"kind": "expr", "f": "@neck", "expr": "happy_tears"}, {"kind": "nod", "f": "@neck+8", "n": 2}],
        },
        raw={"held": {"friend": [{"f": 0, "item": "red_wool"}, {"f": "@wrapped+12", "item": None}],
                      "hero": [{"f": "@wrapped+12", "item": "red_wool"}]},
             "items": [{"item": "red_wool", "from": [13.8, 1.3, FRIEND_T[2]], "land": [12.7, 1.4, HERO_T[2]],
                        "f": "@wrapped", "dur": 12}],
             "cam": cam2(80, [13.0, 1.8, 10.6], [13.3, 1.1, 3.2], 48, [12.8, 1.75, 10.3], [13.3, 1.1, 3.2], 45)},
    )

    # ================================================================ 32 "Then stop throwing it away"
    sb.add_shot(
        "32", set_name="scene-night", subject="two:friend,hero", shot="hero",
        card="Lina's line with scarf now on hero; hero nods warmth | Size=hero 3/4 pair",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": "@throwing+6", "n": 2}, {"kind": "expr", "f": "@throwing", "expr": "happy_tears"},
                     {"kind": "patChest", "f": "@away-6", "len": 24}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [12.8, 1.75, 10.3], [13.3, 1.1, 3.2], 47, [12.6, 1.7, 10.0], [13.3, 1.1, 3.2], 44)},
    )

    # ================================================================ 33 pulled the wool close
    sb.add_shot(
        "33", set_name="scene-night", subject="two:hero,friend", shot="medium",
        card="Hero pulls the scarf close on '@close'; both happy | Size=medium pair",
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "patChest", "f": "@close-4", "len": 30},
                     {"kind": "nod", "f": "@close+8", "n": 2}, {"kind": "expr", "f": "@close", "expr": "happy"}],
            "friend": [{"kind": "nod", "f": "@close", "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [12.6, 1.7, 10.0], [13.3, 1.1, 3.2], 47, [12.4, 1.65, 9.8], [13.3, 1.1, 3.2], 44)},
    )

    # ================================================================ 34 that winter, worn every day: walk together
    sb.add_shot(
        "34", set_name="scene-day", cut=True, subject="two:hero,friend", shot="wide",
        card="Day: pair walks west together, scarf on hero | Size=wide street tracking",
        figs={
            "hero": {"walk": {"via": [[9.0, 0.0, 4.4], [2.0, 0.0, 4.0]], "speed": 0.08}},
            "friend": {"walk": {"via": [[10.0, 0.0, 3.8], [3.0, 0.0, 3.4]], "speed": 0.08}, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}],
            "friend": [{"kind": "wave", "f": 20, "len": 24}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [6.0, 2.4, 11.8], [5.4, 1.0, 3.6], 54, [4.6, 2.3, 11.4], [4.2, 1.0, 3.6], 51)},
    )

    # ================================================================ 35 passed the well and just smiled
    sb.add_shot(
        "35", set_name="scene-day", subject="two:hero,friend", shot="three_quarter",
        card="Pair pauses south of the well, smiling at it/water on '@well' | Size=3/4, well behind",
        figs={
            "hero": {"at": "prev", "facing": F2([2.0, 0.0, 4.0], [3.0, 0.0, 3.4]), "look": "friend"},
            "friend": {"at": "prev", "facing": F2([3.0, 0.0, 3.4], [2.0, 0.0, 4.0]), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": "@smiled", "expr": "happy"}, {"kind": "nod", "f": "@smiled+8", "n": 2}],
            "friend": [{"kind": "bounce", "f": "@smiled", "len": 20}, {"kind": "expr", "f": "@smiled", "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"cam": cam2(80, [2.4, 2.1, 10.6], [1.8, 1.0, 1.8], 52, [2.2, 2.0, 10.3], [1.8, 1.0, 1.8], 49)},
    )

    # ================================================================ 36 the baker waved with warm bread
    sb.add_shot(
        "36", set_name="scene-day", subject="group:hero,friend,baker", shot="two_shot",
        card="Baker walks in waving with bread held up on '@bread'; pair walks west to him | Size=group wide",
        figs={
            "hero": {"walk": {"via": ["prev", [-6.5, 0.0, 4.3]], "speed": 0.095}},
            "friend": {"walk": {"via": ["prev", [-5.6, 0.0, 3.7]], "speed": 0.095}, "look": "hero"},
            "baker": {"walk": {"via": [[-12.5, 0.0, 4.8], BAKER_SPOT], "speed": 0.065},
                      "facing": F2(BAKER_SPOT, [-6.5, 0.0, 4.3]), "look": "hero"},
        },
        acts={
            "baker": [{"kind": "wave", "f": "@bread-8", "len": 44}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
            "hero": [{"kind": "wave", "f": "@waved", "len": 28}],
            "friend": [{"kind": "wave", "f": "@waved+6", "len": 28}],
        },
        props=SCARF_HERO + [{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"cam": cam2(80, [-3.5, 2.4, 11.8], [-6.2, 1.0, 3.8], 54, [-4.4, 2.3, 11.4], [-6.4, 1.0, 3.9], 51)},
    )

    # ================================================================ 37 Lina laughed and bumped my shoulder
    sb.add_shot(
        "37", set_name="scene-day", subject="two:hero,friend", shot="medium",
        card="Shoulder bump on '@bumped' with laugh bounce; baker nods on | Size=medium group",
        figs={
            "hero": {"at": "prev", "facing": F2([-6.5, 0.0, 4.3], [-5.6, 0.0, 3.7]), "look": "friend"},
            "friend": {"at": "prev", "facing": F2([-5.6, 0.0, 3.7], [-6.5, 0.0, 4.3]), "look": "hero"},
            "baker": {"at": "prev", "facing": F2(BAKER_SPOT, [-6.5, 0.0, 4.3]), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "bounce", "f": "@laughed", "len": 18},
                       {"kind": "reach", "f": "@bumped", "len": 20, "target": [-6.5, 1.35, 4.3]},
                       {"kind": "expr", "f": "@laughed", "expr": "happy"}],
            "hero": [{"kind": "doubleTake", "f": "@bumped"}, {"kind": "expr", "f": "@bumped", "expr": "happy"},
                     {"kind": "nod", "f": "@bumped+12", "n": 2}],
            "baker": [{"kind": "nod", "f": 16, "n": 2}, {"kind": "expr", "f": 12, "expr": "happy"}],
        },
        props=SCARF_HERO + [{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"cam": cam2(80, [-4.2, 2.0, 10.2], [-6.4, 1.05, 4.0], 50, [-4.5, 1.9, 9.9], [-6.4, 1.05, 4.0], 47)},
    )

    # ================================================================ 38 the well gave things back (closing wide)
    sb.add_shot(
        "38", set_name="scene-day", cut=True, subject="two:hero,friend", shot="wide",
        card="NEW SCENE: closing wide, pair front-facing south of the well, scarf on hero | Size=wide",
        figs={
            "hero": {"at": SOUTH_A, "facing": -14, "look": "cam"},
            "friend": {"at": SOUTH_B, "facing": 14, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "wave", "f": "@well", "len": 28},
                     {"kind": "expr", "f": 10, "expr": "happy"}],
            "friend": [{"kind": "nod", "f": "@well+10", "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"],
             "cam": cam2(80, [1.5, 2.7, 13.0], [1.5, 1.05, 1.4], 55, [1.5, 2.6, 12.7], [1.5, 1.05, 1.4], 52)},
    )

    # ================================================================ 39 but sorry had to come from me
    sb.add_shot(
        "39", set_name="scene-day", subject="two:hero,friend", shot="two_shot",
        card="Final: hero speaks the sorry line with patChest on '@me'; friend happy tears; fadeBlack | Size=two-shot",
        figs={
            "hero": {"at": "prev", "facing": -20, "look": "cam"},
            "friend": {"at": "prev", "facing": 20, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "patChest", "f": "@me-6", "len": 26},
                     {"kind": "expr", "f": "@me", "expr": "happy_tears"}],
            "friend": [{"kind": "nod", "f": "@sorry+6", "n": 2}, {"kind": "expr", "f": "@sorry", "expr": "happy_tears"},
                       {"kind": "reach", "f": "@sorry+10", "len": 24, "target": [1.1, 1.1, SOUTH_A[2]]}],
        },
        props=SCARF_HERO,
        raw={"fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]],
             "cam": cam2(80, [3.2, 2.0, 9.6], [1.3, 1.1, 2.2], 48, [2.9, 1.95, 9.3], [1.3, 1.1, 2.2], 45)},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
