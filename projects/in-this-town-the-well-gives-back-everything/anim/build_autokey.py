#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-well-gives-back-everything`.

39 shots, one per narration cue. The story (Earned Ending Ledger in review.md):
a boy who hides his guilt behind jokes keeps trying to DESTROY the scarf his
friend knitted him instead of apologizing. The well returns it every dawn, so
he cannot run from it. He earns the ending by finally saying the sorry out
loud in front of the square, witnessed by Lina and the townsfolk.

  01-04  day    the rule at the well: the baker's stale bread comes back warm
  05-09  day    the gift: Lina knits the scarf; he wears it; he mocks her song
  10-12  day    the fight: she stops, he laughs again, she walks away
  13-19  night/day  alone: first throw, quiet dark water, dawn 1: it's back, hidden
  20-25  night/day  three more throws, three returns, he ends up small
  26-29  night  Lina finds him with the scarf and speaks her mind
  30-34  night  east street: the turn: no laugh, handoff, apology, wrap, "say it to the town"
  35-37  day    the public apology at the well; the town hears; the baker responds
  38-39  day    closing wide + "sorry had to come from me" (fadeBlack)

Cameras are directed through the sketch engine (shot/subject/azimuth/elevation/fov on
add_shot), never hand-placed keys: the engine aims and blends them and the staging gate
(mcq gate) verifies safe-zone framing, no teleports, no blocked see lines.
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
HERO_W2 = [-1.2, 0.0, 1.9]       # west spot for dawn pickups
SOUTH_A = S["well_south_a"]      # [0.6, 0, 2.6]
SOUTH_B = S["well_south_b"]      # [2.4, 0, 2.6]
BAKER_SPOT = S["baker"]          # [-8.5, 0, 4.8]
EAST_STEP = S["east_doorstep"]   # [12.2, 0, 2.4]
HERO_GIFT = [10.7, 0.0, 2.9]
HERO_T = [12.6, 0.0, 3.4]        # east street, the turn
FRIEND_T = [14.0, 0.0, 3.4]

F2 = face_yaw


def dust(f, at, colors=("#9ecfff", "#ffffff", "#6b7f9a"), n=10, speed=1.8):
    return {"f": f, "at": at, "colors": list(colors), "n": n, "speed": speed}


def crowd(beats, *, area=((4.0, 4.4), (9.0, 5.6)), n=10, y=0.0, face=None):
    """townsfolk standing in the square watching the apology"""
    return {"templates": ["villager", "villager_butcher", "villager_farmer"], "n": n,
            "area": {"from": list(area[0]), "to": list(area[1])}, "y": y,
            "facing": 90,
            "face": face or [1.5, 1.2, 1.0],
            "clear": [[float(SOUTH_A[0]), float(SOUTH_A[2]), 0.9], [float(SOUTH_B[0]), float(SOUTH_B[2]), 0.9],
                      [1.5, 1.5, 1.6]],
            "beats": beats, "seed": 23}


def add(sb, sid, **kw):
    """add_shot wrapper: every shot is a hard cut (an edited short), so the camera never has to
    teleport inside a continuous take between beats."""
    kw.setdefault("cut", True)
    return sb.add_shot(sid, **kw)


SCARF_HERO = [{"id": "scarf", "item": "red_wool", "heldBy": "hero"}]
SCARF_FRIEND = [{"id": "scarf", "item": "red_wool", "heldBy": "friend"}]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_hero",
        "friend": "itt_girl",
        "baker": "villager_butcher",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)
    # This short is an edited film: one deliberate cut per beat (the camera never teleports
    # inside a continuous take). The topic default (3) is for one-glide films.
    sb.cfg = {**sb.cfg, "maxCuts": 39}

    # ================================================================ 01 hook: the rule at the well
    add(sb, 
        "01", set_name="scene-day", subject="two:hero,baker", shot="three_quarter",
        card="Hook: hero presents the well on '@well' | Size=3/4 pair, SW camera",
        azimuth=-16, azimuth_to=10, elevation=6, elevation_to=4, fov=50, fov_to=46, headroom=0.26,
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
    )

    # ================================================================ 02 even the things I threw in
    add(sb, 
        "02", set_name="scene-day", subject="two:baker,hero", shot="two_shot",
        card="Rule stated over the baker at the well rim | Size=two-shot, baker foreground",
        azimuth=-16, azimuth_to=12, elevation=5, elevation_to=4, fov=50, fov_to=46, headroom=0.28,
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
    )

    # ================================================================ 03 the baker tosses stale bread in
    add(sb, 
        "03", set_name="scene-day", subject="two:baker,hero", shot="medium",
        card="Baker drops the bread into the well on '@inside' | Size=medium profile pair",
        azimuth=-14, azimuth_to=10, elevation=4, elevation_to=3, fov=50, fov_to=46, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, RIM), "look": RIM},
            "friend": {"at": "prev", "facing": F2(SOUTH_A, HERO_W), "look": "baker"},
            "baker": {"at": "prev", "facing": -90, "look": WATER},
        },
        acts={
            "baker": [{"kind": "throw", "f": "@inside-6", "target": WATER},
                      {"kind": "expr", "f": "@inside", "expr": "happy"}],
            "hero": [{"kind": "talk", "f": 0, "len": 9999}],
        },
        props=[{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"held": {"baker": [{"f": 0, "item": "loaf"}]}},
        actions=[{"do": "drop_prop", "who": "baker", "item": "bread",
                  "from": [-1.0, 1.05, 1.7], "to": WATER, "f": "@inside", "toss": 4}],
    )

    # ================================================================ 04 next dawn, warm bread on the rim
    add(sb, 
        "04", set_name="scene-day", subject="two:baker,hero", shot="hero",
        card="Bread rests on the rim from f0; baker picks it up on '@bread' | Size=hero 3/4",
        azimuth=22, azimuth_to=-6, elevation=6, elevation_to=4, fov=50, fov_to=46, headroom=0.26,
        figs={
            "hero": {"at": SOUTH_A, "facing": F2(SOUTH_A, RIM), "look": RIM},
            "friend": {"at": [3.4, 0.0, 4.6], "facing": 0, "look": "cam"},
            "baker": {"walk": {"via": [HERO_W, [-1.0, 0.0, 4.4], SOUTH_B], "speed": 0.07},
                      "facing": F2(SOUTH_B, RIM), "look": RIM},
        },
        acts={
            "baker": [{"kind": "expr", "f": "@bread", "expr": "happy"},
                      {"kind": "nod", "f": "@bread+12", "n": 2}],
            "hero": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
            "friend": [{"kind": "bounce", "f": "@bread", "len": 22}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
        },
        raw={"bursts": [dust("@bread", [RIM[0], 1.3, RIM[2]], ("#ffd9a0", "#ffffff", "#c98f4e"), 10, 1.6)]},
        actions=[{"do": "pickup", "who": "hero", "item": "bread", "from": RIM, "f": "@bread"}],
    )

    # ================================================================ 05 the gift: Lina holds out the scarf
    add(sb, 
        "05", set_name="scene-day", cut=True, subject="two:friend,hero", shot="two_shot",
        card="NEW SCENE (east doorstep): Lina presents the red scarf on '@scarf' | Size=two-shot profile",
        azimuth=-16, azimuth_to=12, elevation=5, elevation_to=4, fov=50, fov_to=46, headroom=0.28,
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
        raw={"tags": ["_scene"]},
    )

    # ================================================================ 06 handed it over, said it suited me
    add(sb, 
        "06", set_name="scene-day", subject="two:friend,hero", shot="three_quarter",
        card="Scarf folds in her hands then handoff on '@handed' | Size=3/4 pair",
        azimuth=-14, azimuth_to=10, elevation=5, elevation_to=3, fov=48, fov_to=44, headroom=0.24,
        figs={
            "friend": {"at": "prev", "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
            "hero": {"at": "prev", "facing": F2(HERO_GIFT, EAST_STEP), "look": "friend"},
        },
        acts={
            "friend": [{"kind": "lookHands", "f": 2, "len": 30}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 30, "n": 2}, {"kind": "expr", "f": "@suited", "expr": "happy"}],
        },
        actions=[{"do": "handoff", "from": "friend", "to": "hero", "item": "red_wool", "f": "@handed"}],
    )

    # ================================================================ 07 wore it every single day
    add(sb, 
        "07", set_name="scene-day", subject="two:friend,hero", shot="two_shot",
        card="Hero holds the scarf up on '@single', grinning | Size=low hero 3/4",
        azimuth=-12, azimuth_to=8, elevation=4, elevation_to=2, fov=46, fov_to=42, headroom=0.22,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_GIFT, EAST_STEP), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(EAST_STEP, HERO_GIFT), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "present", "f": "@single", "len": 30, "target": [11.6, 1.5, 2.4]},
                     {"kind": "expr", "f": "@single", "expr": "happy"}],
            "friend": [{"kind": "nod", "f": "@single+10", "n": 2}, {"kind": "expr", "f": 8, "expr": "happy"}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 08 then one night, she hummed by the well
    add(sb, 
        "08", set_name="scene-day", cut=True, subject="two:friend,hero", shot="two_shot",
        card="NEW SCENE (well square, evening): Lina sways humming on '@hummed' | Size=two-shot across the rim",
        azimuth=18, azimuth_to=-8, elevation=6, elevation_to=4, fov=52, fov_to=48, headroom=0.30,
        figs={
            "friend": {"at": SOUTH_B, "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
            "hero": {"walk": {"via": [[6.5, 0.0, 4.8], SOUTH_A], "speed": 0.09}, "look": "friend"},
        },
        acts={
            "friend": [{"kind": "bounce", "f": "@hummed", "len": 48}, {"kind": "expr", "f": 8, "expr": "happy"}],
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 14, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"]},
    )

    # ================================================================ 09 mocked her tune, whole square heard
    add(sb, 
        "09", set_name="scene-day", subject="two:hero,friend", shot="three_quarter",
        card="Hero blurts the mockery on '@mocked'; Lina recoils | Size=3/4 pair push",
        azimuth=-20, azimuth_to=8, elevation=5, elevation_to=3, fov=48, fov_to=44, headroom=0.24,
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
    )

    # ================================================================ 10 she stopped. she looked at me.
    add(sb, 
        "10", set_name="scene-day", cut=True, subject="two:friend,hero", shot="two_shot",
        card="Silence: Lina stops swaying, stares at hero | Size=face closeup on her",
        azimuth=-26, azimuth_to=8, elevation=4, elevation_to=2, fov=42, fov_to=38, headroom=0.20,
        figs={
            "hero": {"at": [HERO_W[0], 0.0, HERO_W[2] - 1.2], "facing": F2([HERO_W[0], 0.0, HERO_W[2] - 1.2], HERO_W), "look": "friend"},
            "friend": {"at": HERO_W, "facing": F2(HERO_W, [HERO_W[0], 0.0, HERO_W[2] - 1.2]), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "headDrop", "f": 18, "len": 34}],
            "hero": [{"kind": "shrug", "f": 20, "len": 24}, {"kind": "expr", "f": 24, "expr": "worried"}],
        },
    )

    # ================================================================ 11 wanted to take it back, so I laughed again
    add(sb, 
        "11", set_name="scene-day", cut=True, subject="two:hero,friend", shot="medium",
        card="Hero laughs again (bounce+grin), Lina's face falls | Size=medium pair",
        azimuth=-16, azimuth_to=10, elevation=5, elevation_to=3, fov=50, fov_to=46, headroom=0.26,
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, HERO_W), "look": "friend"},
            "friend": {"at": HERO_W, "facing": F2(HERO_W, HERO_E), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "bounce", "f": "@again", "len": 20}, {"kind": "expr", "f": "@again", "expr": "happy"},
                     {"kind": "armsCrossed", "f": "@again+20", "len": 30}],
            "friend": [{"kind": "expr", "f": "@again", "expr": "sad"},
                       {"kind": "armsCrossed", "f": "@again+8", "len": 30}],
        },
    )

    # ================================================================ 12 she turned and walked away
    add(sb, 
        "12", set_name="scene-day", subject="hero", shot="medium",
        card="Lina walks away east into the street on '@away' | Size=medium, exit declared",
        azimuth=-14, azimuth_to=12, elevation=5, elevation_to=3, fov=48, fov_to=44, headroom=0.26,
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, HERO_W), "look": "friend"},
            "friend": {"walk": {"via": [HERO_W, [9.5, 0.0, 4.6]], "speed": 0.08}},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": "@away", "len": 30}, {"kind": "expr", "f": "@away", "expr": "sad"}],
            "friend": [{"kind": "armsCrossed", "f": 4, "len": 26}, {"kind": "expr", "f": 6, "expr": "angry"}],
        },
        raw={"tags": ["exit:friend@52-end"]},
    )

    # ================================================================ 13 alone holding her stupid scarf
    add(sb, 
        "13", set_name="scene-night", cut=True, subject="hero", shot="hero",
        card="NEW SCENE (night): hero alone at the well holding the scarf | Size=hero 3/4",
        azimuth=14, azimuth_to=-8, elevation=4, elevation_to=2, fov=46, fov_to=42, headroom=0.22,
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 2, "len": 60},
                     {"kind": "headDrop", "f": 24, "len": 34}, {"kind": "expr", "f": 10, "expr": "sad"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"]},
    )

    # ================================================================ 14 so I threw it in the well
    add(sb, 
        "14", set_name="scene-night", subject="hero", shot="low_angle",
        card="Scarf drops into the well water on '@threw' | Size=low 3/4, throw gesture",
        azimuth=10, azimuth_to=-6, elevation=4, elevation_to=2, fov=48, fov_to=44, headroom=0.22,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "throw", "f": "@threw-6", "target": WATER},
                     {"kind": "expr", "f": "@threw", "expr": "sad"}],
        },
        props=SCARF_HERO,
        raw={"held": {"hero": [{"f": 0, "item": "scarf"}]},
             "bursts": [dust("@threw+8", WATER, ("#9ecfff", "#ffffff", "#5f7fa6"), 12, 2.0)]},
        actions=[{"do": "drop_prop", "who": "hero", "item": "red_wool",
                  "from": [2.9, 1.05, 0.3], "to": WATER, "f": "@threw", "toss": 4}],
    )

    # ================================================================ 15 waited for the splash
    add(sb, 
        "15", set_name="scene-night", subject="hero", shot="three_quarter",
        card="Hero steps back south and listens toward the well on '@splash' | Size=3/4, well behind",
        azimuth=-18, azimuth_to=8, elevation=5, elevation_to=3, fov=48, fov_to=44, headroom=0.24,
        figs={
            "hero": {"walk": {"via": ["prev", [3.6, 0.0, 5.4]], "speed": 0.07},
                     "facing": F2([3.6, 0.0, 5.4], WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": "@splash-6", "len": 40}, {"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={"bursts": [dust("@splash", [WATER[0], 0.8, WATER[2]], ("#9ecfff", "#ffffff"), 6, 1.2)]},
    )

    # ================================================================ 16 the water went quiet and dark
    add(sb, 
        "16", set_name="scene-night", subject="hero", frame=["hero"], shot="high_angle",
        card="High angle over the well: hero kneels south listening, dark water on '@quiet' | Size=high",
        azimuth=8, azimuth_to=-8, elevation=20, elevation_to=16, fov=50, fov_to=46, headroom=0.26,
        figs={
            "hero": {"at": "prev", "facing": F2([3.6, 0.0, 5.4], WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 6, "len": 50}],
        },
        raw={"waterReflections": [{"actor": "hero", "waterY": float(WATER[1]), "alpha": 0.6, "tint": "#6caad8", "zOffset": 0.3}]},
    )

    # ================================================================ 17 dawn: the scarf was back on the rim
    add(sb, 
        "17", set_name="scene-day", cut=True, subject="hero", shot="medium",
        card="Scarf rests on the rim from f0; hero reacts on '@back' | Size=medium SE camera",
        azimuth=14, azimuth_to=-8, elevation=6, elevation_to=4, fov=50, fov_to=46, headroom=0.26,
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@back"}, {"kind": "expr", "f": "@back", "expr": "shock"},
                     {"kind": "kneel", "f": "@back+10", "len": 40}],
        },
        raw={"bursts": [dust("@back", [RIM[0], 1.3, RIM[2]], ("#ff6b5a", "#ffffff", "#9ecfff"), 8, 1.4)]},
        actions=[{"do": "pickup", "who": "hero", "item": "red_wool", "from": RIM, "f": "@back+14"}],
    )

    # ================================================================ 18 wet, cold, still red
    add(sb, 
        "18", set_name="scene-day", subject="hero", shot="hero",
        card="Hero holds the wet scarf, droplets burst on '@wet' | Size=hero 3/4",
        azimuth=-10, azimuth_to=8, elevation=4, elevation_to=2, fov=46, fov_to=42, headroom=0.22,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_W2, RIM), "look": "cam"},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 2, "len": 60},
                     {"kind": "expr", "f": "@wet", "expr": "sad"}, {"kind": "headDrop", "f": "@cold+6", "len": 26}],
        },
        props=SCARF_HERO,
        raw={"bursts": [dust("@wet+2", [-0.5, 1.1, 1.6], ("#9ecfff", "#ffffff"), 8, 1.6),
                        dust("@red+8", [-0.5, 1.1, 1.6], ("#ff6b5a", "#ffb0a0"), 6, 1.4)]},
    )

    # ================================================================ 19 wrung it out and hid it in my coat
    add(sb, 
        "19", set_name="scene-day", subject="hero", shot="three_quarter",
        card="Two wringing waves on '@wrung'; then he stuffs it in his coat on '@hid' | Size=3/4",
        azimuth=-12, azimuth_to=8, elevation=10, elevation_to=8, fov=47, fov_to=44, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_W2, RIM), "look": "cam"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 6, "len": 20}, {"kind": "wave", "f": 40, "len": 20},
                     {"kind": "lookHands", "f": 4, "len": 60},
                     {"kind": "patChest", "f": "@hid-4", "len": 34}],
        },
        props=SCARF_HERO,
        raw={"bursts": [dust(14, [-0.5, 1.1, 1.6], ("#9ecfff", "#ffffff"), 10, 1.8),
                        dust(48, [-0.5, 1.1, 1.6], ("#9ecfff", "#ffffff"), 10, 1.8)]},
    )

    # ================================================================ 20 that night, threw it in again
    add(sb, 
        "20", set_name="scene-night", cut=True, subject="hero", shot="low_angle",
        card="Night: scarf drops in again on '@threw' | Size=low 3/4 SW camera",
        azimuth=-16, azimuth_to=8, elevation=-4, elevation_to=-8, fov=48, fov_to=44, headroom=0.22,
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "throw", "f": "@threw-6", "target": WATER},
                     {"kind": "expr", "f": "@threw", "expr": "angry"}],
        },
        props=SCARF_HERO,
        raw={"held": {"hero": [{"f": 0, "item": "scarf"}]},
             "bursts": [dust("@threw+8", WATER, ("#9ecfff", "#ffffff", "#5f7fa6"), 12, 2.0)]},
        actions=[{"do": "drop_prop", "who": "hero", "item": "red_wool",
                  "from": [2.9, 1.05, 0.3], "to": WATER, "f": "@threw", "toss": 5}],
    )

    # ================================================================ 21 dawn: waiting for me again
    add(sb, 
        "21", set_name="scene-day", cut=True, subject="hero", shot="two_shot",
        card="Dawn again from f0 on the rim; pickup on '@waiting' | Size=two-shot high SE",
        azimuth=16, azimuth_to=-8, elevation=8, elevation_to=5, fov=52, fov_to=48, headroom=0.28,
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@waiting"}, {"kind": "expr", "f": "@waiting", "expr": "shock"},
                     {"kind": "shrug", "f": "@again-4", "len": 24}],
        },
        actions=[{"do": "pickup", "who": "hero", "item": "red_wool", "from": RIM, "f": "@waiting+16"}],
    )

    # ================================================================ 22 threw it harder. it came back.
    add(sb, 
        "22", set_name="scene-night", cut=True, subject="hero", shot="hero",
        card="Hard throw on '@harder' with camera shake | Size=hero low 3/4",
        azimuth=10, azimuth_to=-6, elevation=4, elevation_to=2, fov=47, fov_to=44, headroom=0.22,
        figs={
            "hero": {"at": HERO_E, "facing": F2(HERO_E, WATER), "look": WATER},
        },
        acts={
            "hero": [{"kind": "throw", "f": "@harder-8", "target": WATER},
                     {"kind": "expr", "f": "@harder", "expr": "angry"}],
        },
        props=SCARF_HERO,
        raw={"held": {"hero": [{"f": 0, "item": "scarf"}]},
             "bursts": [dust("@harder+8", WATER, ("#9ecfff", "#ffffff", "#5f7fa6"), 16, 2.4)]},
        actions=[{"do": "drop_prop", "who": "hero", "item": "red_wool",
                  "from": [2.9, 1.05, 0.3], "to": WATER, "f": "@harder", "toss": 6}],
        shake=[["@harder", 0.1], ["@harder+12", 0.0]],
    )

    # ================================================================ 23 threw it until my arms hurt
    add(sb, 
        "23", set_name="scene-day", cut=True, subject="hero", shot="high_angle",
        card="Montage dawn: scarf on the rim from f0, pickup on '@arms' | Size=high SE",
        azimuth=14, azimuth_to=-8, elevation=18, elevation_to=14, fov=52, fov_to=48, headroom=0.26,
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@arms"}, {"kind": "expr", "f": "@arms", "expr": "shock"},
                     {"kind": "armsCrossed", "f": "@hurt", "len": 30}],
        },
        raw={"bursts": [dust("@arms", [RIM[0], 1.3, RIM[2]], ("#ff6b5a", "#ffffff", "#9ecfff"), 8, 1.4)]},
        actions=[{"do": "pickup", "who": "hero", "item": "red_wool", "from": RIM, "f": "@arms"}],
    )

    # ================================================================ 24 every morning, there it was
    add(sb, 
        "24", set_name="scene-day", subject="hero", shot="medium",
        card="Hero exhausted at the rim, scarf in hand, sigh on '@morning' | Size=medium 3/4",
        azimuth=-12, azimuth_to=8, elevation=5, elevation_to=3, fov=46, fov_to=43, headroom=0.24,
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": "cam"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": "@morning-6", "len": 50}, {"kind": "expr", "f": "@morning", "expr": "sad"}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 25 I sat down by the well, small
    add(sb, 
        "25", set_name="scene-day", subject="hero", shot="high_angle",
        card="Hero sits on the ground by the well, small and still | Size=high angle wide",
        azimuth=12, azimuth_to=-6, elevation=22, elevation_to=18, fov=52, fov_to=48, headroom=0.26,
        figs={
            "hero": {"at": HERO_W2, "facing": F2(HERO_W2, RIM), "look": RIM},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "headDrop", "f": "@small", "len": 50},
                     {"kind": "expr", "f": "@small", "expr": "sad"}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 26 then Lina found me, saw the scarf
    add(sb, 
        "26", set_name="scene-night", cut=True, subject="two:hero,friend", shot="wide",
        card="Night: Lina walks in from the east street on '@found' and stops seeing the scarf | Size=wide pair",
        azimuth=-18, azimuth_to=10, elevation=8, elevation_to=5, fov=54, fov_to=50, headroom=0.30,
        figs={
            "hero": {"at": SOUTH_A, "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"walk": {"via": [[8.0, 0.0, 4.2], [4.5, 0.0, 3.2], SOUTH_B], "speed": 0.08}, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 2, "len": 60}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "friend": [{"kind": "expr", "f": "@found", "expr": "worried"}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 27 "You keep throwing my gift away"
    add(sb, 
        "27", set_name="scene-night", subject="two:friend,hero", shot="two_shot",
        card="Lina's line: talk + point at hero on '@gift' in front of the well | Size=two-shot profile",
        azimuth=-16, azimuth_to=10, elevation=5, elevation_to=3, fov=49, fov_to=46, headroom=0.26,
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999},
                       {"kind": "point", "f": "@gift-8", "len": 24, "target": [SOUTH_A[0], 1.2, SOUTH_A[2]]},
                       {"kind": "expr", "f": 10, "expr": "sad"}],
            "hero": [{"kind": "headDrop", "f": "@gift+8", "len": 30}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 28 "I'm not angry you threw it"
    add(sb, 
        "28", set_name="scene-night", subject="two:friend,hero", shot="hero",
        card="Lina's second line: talk, soft; hero glances up on '@angry' | Size=hero 3/4 pair",
        azimuth=-14, azimuth_to=10, elevation=5, elevation_to=3, fov=49, fov_to=46, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "hero": [{"kind": "doubleTake", "f": "@angry"}, {"kind": "expr", "f": "@angry", "expr": "shock"}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 29 "I'm tired of the joke you hide behind"
    add(sb, 
        "29", set_name="scene-night", subject="two:hero,friend", shot="medium",
        card="Lina: talk, arms crossed; hero's shield drops on '@hide' | Size=medium pair",
        azimuth=-18, azimuth_to=8, elevation=5, elevation_to=3, fov=48, fov_to=45, headroom=0.26,
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, SOUTH_B), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 6, "len": 40},
                       {"kind": "expr", "f": 4, "expr": "angry"}],
            "hero": [{"kind": "headDrop", "f": "@hide", "len": 60}, {"kind": "expr", "f": "@hide", "expr": "sad"}],
        },
        props=SCARF_HERO,
        raw={"bursts": [dust("@hide", [1.2, 1.1, 2.5], ("#9ecfff", "#ff6b5a"), 8, 1.4)]},
    )

    # ================================================================ 30 I could have laughed. I didn't.
    add(sb, 
        "30", set_name="scene-night", cut=True, subject="two:hero,friend", shot="two_shot",
        card="NEW SCENE (east street): hero's grin starts then dies (doubleTake), no laugh | Size=face closeup hero",
        azimuth=12, azimuth_to=-10, elevation=3, elevation_to=1, fov=44, fov_to=40, headroom=0.20,
        figs={
            "hero": {"at": HERO_T, "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": FRIEND_T, "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@laughed"}, {"kind": "headDrop", "f": "@didnt-6", "len": 40},
                     {"kind": "expr", "f": "@didnt", "expr": "sad"}],
            "friend": [{"kind": "expr", "f": "@didnt", "expr": "worried"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"]},
    )

    # ================================================================ 31 held the scarf out to her, both hands
    add(sb, 
        "31", set_name="scene-night", subject="two:hero,friend", shot="three_quarter",
        card="Handoff hero->Lina on '@hands' | Size=3/4 pair",
        azimuth=-14, azimuth_to=10, elevation=5, elevation_to=3, fov=48, fov_to=45, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "present", "f": "@hands-6", "len": 30, "target": [FRIEND_T[0], 1.1, FRIEND_T[2]]},
                     {"kind": "nod", "f": "@hands+12", "n": 2}],
            "friend": [{"kind": "reach", "f": "@hands", "len": 26, "target": [HERO_T[0], 1.1, HERO_T[2]]},
                       {"kind": "expr", "f": 12, "expr": "worried"}],
        },
        props=SCARF_HERO,
        actions=[{"do": "handoff", "from": "hero", "to": "friend", "item": "red_wool", "f": "@hands"}],
    )

    # ================================================================ 32 "I'm sorry I mocked you," out loud
    add(sb, 
        "32", set_name="scene-night", subject="two:hero,friend", shot="hero",
        card="Hero's apology: talk, then Lina softens on '@mocked' | Size=hero 3/4 pair",
        azimuth=-14, azimuth_to=10, elevation=5, elevation_to=3, fov=48, fov_to=45, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "patChest", "f": "@sorry", "len": 26},
                     {"kind": "expr", "f": "@sorry", "expr": "sad"}],
            "friend": [{"kind": "expr", "f": "@mocked", "expr": "happy_tears"}],
        },
        props=SCARF_FRIEND,
    )

    # ================================================================ 33 she took it, wrapped it round my neck
    add(sb, 
        "33", set_name="scene-night", subject="two:friend,hero", shot="two_shot",
        card="Scarf flies to hero's neck on '@wrapped'; friend reach, hero happy tears | Size=two-shot",
        azimuth=-16, azimuth_to=10, elevation=5, elevation_to=3, fov=48, fov_to=45, headroom=0.26,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "reach", "f": "@wrapped", "len": 30, "target": [HERO_T[0], 1.45, HERO_T[2]]},
                       {"kind": "expr", "f": "@neck", "expr": "happy"}],
            "hero": [{"kind": "expr", "f": "@neck", "expr": "happy_tears"}, {"kind": "nod", "f": "@neck+8", "n": 2}],
        },
        raw={"held": {"friend": [{"f": 0, "item": "red_wool"}, {"f": "@wrapped+12", "item": None}],
                      "hero": [{"f": "@wrapped+12", "item": "red_wool"}]},
             "items": [{"item": "red_wool", "from": [FRIEND_T[0], 1.3, FRIEND_T[2]], "land": [HERO_T[0], 1.4, HERO_T[2]],
                        "f": "@wrapped", "dur": 12}]},
    )

    # ================================================================ 34 "Then say it to the town," she said
    add(sb, 
        "34", set_name="scene-night", subject="two:friend,hero", shot="hero",
        card="Lina: talk, gestures toward the square on '@town'; hero follows her point | Size=hero 3/4 pair",
        azimuth=-12, azimuth_to=10, elevation=5, elevation_to=3, fov=47, fov_to=44, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(HERO_T, FRIEND_T), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FRIEND_T, HERO_T), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999},
                       {"kind": "point", "f": "@town-8", "len": 26, "target": [6.0, 1.2, 4.6]},
                       {"kind": "expr", "f": 10, "expr": "happy"}],
            "hero": [{"kind": "doubleTake", "f": "@town"}, {"kind": "nod", "f": "@town+10", "n": 2}],
        },
        props=SCARF_HERO,
    )

    # ================================================================ 35 so I walked to the well and said it
    add(sb, 
        "35", set_name="scene-day", cut=True, subject="hero", shot="wide",
        card="NEW SCENE (morning square): hero walks to the well on '@walked', crowd gathers | Size=wide",
        azimuth=-18, azimuth_to=10, elevation=8, elevation_to=5, fov=55, fov_to=52, headroom=0.30,
        figs={
            "hero": {"walk": {"via": [HERO_T, [6.0, 0.0, 4.6], SOUTH_A], "speed": 0.09}, "look": RIM},
            "friend": {"walk": {"via": [FRIEND_T, [8.0, 0.0, 4.4], SOUTH_B], "speed": 0.09}, "look": "hero"},
            "baker": {"at": BAKER_SPOT, "facing": F2(BAKER_SPOT, SOUTH_A), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}],
            "friend": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"], "crowds": [crowd([], n=8)]},
    )

    # ================================================================ 36 "I was mean. I'm sorry." The square heard.
    add(sb, 
        "36", set_name="scene-day", subject="hero", shot="medium",
        card="Hero says it: talk, patChest on '@sorry'; townsfolk turn and listen | Size=medium",
        azimuth=-14, azimuth_to=10, elevation=5, elevation_to=3, fov=50, fov_to=47, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, RIM), "look": RIM},
            "baker": {"at": "prev", "facing": F2(BAKER_SPOT, SOUTH_A), "look": "hero"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "patChest", "f": "@sorry-6", "len": 26},
                     {"kind": "headDrop", "f": "@sorry+10", "len": 30}],
            "baker": [{"kind": "doubleTake", "f": "@mean"}, {"kind": "expr", "f": "@sorry", "expr": "shock"}],
            "friend": [{"kind": "nod", "f": "@sorry", "n": 2}, {"kind": "expr", "f": "@sorry", "expr": "happy_tears"}],
        },
        props=SCARF_HERO,
        raw={"crowds": [crowd([{"kind": "stare", "f": 8, "len": 40,
                                "target": [float(SOUTH_A[0]), 1.2, float(SOUTH_A[2])]}], n=10)]},
    )

    # ================================================================ 37 the baker set warm bread beside me
    add(sb, 
        "37", set_name="scene-day", subject="hero", shot="hero",
        card="Baker walks over and sets the loaf on the rim beside hero on '@bread' | Size=hero 3/4",
        azimuth=-14, azimuth_to=8, elevation=5, elevation_to=3, fov=50, fov_to=47, headroom=0.24,
        figs={
            "hero": {"at": "prev", "facing": F2(SOUTH_A, RIM), "look": "baker"},
            "baker": {"walk": {"via": [2.4, 2.6, 2.0, SOUTH_B], "speed": 0.08} if False else
                               {"via": [HERO_W, [0.2, 0.0, 3.2], SOUTH_B], "speed": 0.07},
                      "look": "hero"},
            "friend": {"at": "prev", "facing": F2(SOUTH_B, SOUTH_A), "look": "hero"},
        },
        acts={
            "baker": [{"kind": "present", "f": "@bread-6", "len": 30, "target": RIM},
                      {"kind": "nod", "f": "@bread+10", "n": 2}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
            "hero": [{"kind": "doubleTake", "f": "@bread"}, {"kind": "expr", "f": "@bread", "expr": "happy_tears"}],
            "friend": [{"kind": "bounce", "f": "@bread", "len": 22}, {"kind": "expr", "f": "@bread", "expr": "happy"}],
        },
        props=SCARF_HERO + [{"id": "loaf", "item": "bread", "heldBy": "baker"}],
        raw={"crowds": [crowd([{"kind": "clap", "f": 6, "len": 50, "every": 12}], n=10)]},
        actions=[{"do": "drop_prop", "who": "baker", "item": "bread",
                  "from": [-0.9, 1.05, 2.5], "to": RIM, "f": "@bread", "toss": 2}],
    )

    # ================================================================ 38 In this town, the well gives things back
    add(sb, 
        "38", set_name="scene-day", cut=True, subject="two:hero,friend", shot="wide",
        card="NEW SCENE: closing wide, pair front-facing south of the well, scarf on hero | Size=wide",
        azimuth=-16, azimuth_to=12, elevation=8, elevation_to=5, fov=55, fov_to=52, headroom=0.30,
        figs={
            "hero": {"at": SOUTH_A, "facing": -14, "look": "cam"},
            "friend": {"at": SOUTH_B, "facing": 14, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "wave", "f": "@back", "len": 28},
                     {"kind": "expr", "f": 10, "expr": "happy"}],
            "friend": [{"kind": "nod", "f": "@back+10", "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        props=SCARF_HERO,
        raw={"tags": ["_scene"]},
    )

    # ================================================================ 39 but sorry had to come from me
    add(sb, 
        "39", set_name="scene-day", subject="two:hero,friend", shot="two_shot",
        card="Final: hero speaks the sorry line with patChest on '@me'; friend happy tears; fadeBlack | Size=two-shot",
        azimuth=-14, azimuth_to=10, elevation=5, elevation_to=3, fov=48, fov_to=45, headroom=0.26,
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
        raw={"fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
