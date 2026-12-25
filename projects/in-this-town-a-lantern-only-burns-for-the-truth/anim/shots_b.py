from itt_helpers import *


def add(sb):
    # 21 — the elder raises her lit lantern: "Where is Mira?"
    sb.add_shot(
        "21", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=45,
        figs={
            "elder": {"at": [-0.53, 0.0, 4.95], "facing": -18, "look": [0.42, 1.50, 8.6]},
            "hero": {"at": [0.71, 0.0, 5.05], "facing": 22, "look": [0.0, 1.50, 8.4]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@raised-9", "len": 9999, "side": "l", "target": [0.09, 1.78, 5.18]},
                {"kind": "nod", "f": "@mira-4", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "shrug", "f": "@mira-6", "len": 26},
            ],
        },
        sub_shots=subs("two_shot", "closeup", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.20, 1.74, 10.2], [0.20, 0.90, 4.95], 45,
                        [0.20, 1.73, 9.95], [0.20, 0.91, 4.95], 44.4),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_path([bkey(0, [0.09, 0.06, 5.18]),
                              bkey("@raised", [0.09, 0.96, 5.18], ease="cubicOut"),
                              bkey("end", [0.09, 0.96, 5.18])], lit=True),
                lantern_static([0.30, 0.02, 5.12], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [0.9, 1.9, 6.0], color="#ffd9a8", i=1.0, reach=5.5, flicker=0.05),
                rim_fixed("elder", [0.09, 1.7, 5.5], color="#ffc46a", i=0.9, reach=4.2, flicker=0.09,
                          keys=[[0, 0.15], ["@raised", 1.4]]),
                rim_fixed("elder", [-1.4, 2.0, 5.8], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("hero", [-0.2, 1.9, 6.3], color="#ffd9a8", i=0.85, reach=5.5, flicker=0.04),
                rim_fixed("hero", [1.6, 2.0, 6.2], color="#9fb8ff", i=0.6, reach=5.5, flicker=0.03),
            ],
            "bursts": [dust("@raised", [0.09, 1.55, 5.18], colors=WARM, n=10, speed=1.2)],
        },
    )

    # 22 — "I pointed home. The wind tore her star."
    sb.add_shot(
        "22", set_name="square-night", cut=True, subject="two:hero,elder", shot="two_shot", fov=45,
        figs={
            "hero": {"at": [-0.59, 0.0, 5.0], "facing": -20, "look": [0.45, 1.50, 8.2]},
            "elder": {"at": [0.65, 0.0, 5.05], "facing": 20, "look": [-0.25, 1.50, 8.2]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "point", "f": "@pointed-5", "len": 18, "side": "r", "target": [-0.90, 1.55, 5.50]},
                {"kind": "reach", "f": "@tore-4", "len": 16, "side": "r", "target": [-0.90, 1.72, 5.45]},
                {"kind": "headShake", "f": "@wind+6", "len": 14},
                {"kind": "sigh", "f": "@star+6", "len": 16},
            ],
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [0.03, 1.77, 5.24]},
                {"kind": "headShake", "f": "@wind+8", "len": 16},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,elder", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.06, 1.74, 10.2], [0.06, 0.90, 4.95], 45,
                        [0.06, 1.73, 9.95], [0.06, 0.91, 4.95], 44.4),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([0.03, 0.95, 5.24], lit=True),
                flame_prop([bkey(0, [0.03, 1.23, 5.46]),
                            bkey("@wind", [0.03, 1.20, 5.46]),
                            bkey("@wind+5", [0.03, 1.26, 5.46]),
                            bkey("@tore", [0.03, 1.22, 5.46]),
                            bkey("end", [0.03, 1.24, 5.46])], scale=1.5),
                lantern_static([-0.74, 0.02, 5.36], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [-1.4, 1.9, 6.2], color="#ffd9a8", i=0.95, reach=5.5, flicker=0.05),
                rim_fixed("hero", [0.3, 1.9, 6.0], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("elder", [1.5, 1.9, 6.2], color="#ffd9a8", i=0.95, reach=5.5, flicker=0.05),
                rim_fixed("elder", [0.03, 1.7, 5.5], color="#ffc46a", i=0.9, reach=4.2, flicker=0.09),
                rim_fixed("elder", [0.1, 2.0, 6.0], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
            ],
            "bursts": [dust("@tore", [-0.85, 1.72, 5.45], colors=WARM, n=8, speed=1.0)],
        },
    )

    # 23 — "my lantern stayed black beside me"
    sb.add_shot(
        "23", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=44,
        figs={
            "hero": {"at": [0.12, 0.0, 5.05], "facing": -10, "look": [-0.20, 0.55, 5.18],
                     "keys": [
                         {"f": 0, "at": [0.12, 0.0, 5.05], "facing": -10, "look": [-0.20, 0.55, 5.18]},
                         {"f": "@beside-3", "at": [0.12, 0.0, 5.05], "facing": -10, "look": [-0.20, 0.55, 5.18]},
                         {"f": "@beside+2", "at": [0.12, 0.0, 5.05], "facing": -10, "look": [0.50, 1.50, 7.6]},
                         {"f": "@beside+4", "at": [0.12, 0.0, 5.05], "facing": -10, "look": [0.50, 1.50, 7.6]},
                         {"f": "end", "at": [0.12, 0.0, 5.05], "facing": -10, "look": [0.50, 1.50, 7.6]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@black-4", "len": 22, "side": "l", "target": [-0.02, 1.05, 5.28]},
                {"kind": "headShake", "f": "@black+2", "len": 16},
                {"kind": "sigh", "f": "@beside+4", "len": 14},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.12, 1.76, 8.6], [0.12, 0.72, 5.0], 44,
                        [0.12, 1.75, 8.35], [0.12, 0.73, 5.0], 43.2),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static([-0.22, 0.02, 5.14], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [0.8, 1.8, 6.4], color="#ffd9a8", i=0.75, reach=5.0, flicker=0.04),
                rim_fixed("hero", [-0.7, 1.8, 6.4], color="#9fb8ff", i=0.55, reach=5.0, flicker=0.03,
                          keys=[[0, 0.55], ["@stayed", 1.05]]),
            ],
        },
    )

    # 24 — "The elder said that lantern knows what you did."
    sb.add_shot(
        "24", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=45,
        figs={
            "elder": {"at": [-0.53, 0.0, 4.95], "facing": -18, "look": [0.42, 1.50, 8.2]},
            "hero": {"at": [0.71, 0.0, 5.07], "facing": 22, "look": [-0.10, 1.50, 8.2],
                     "keys": [
                         {"f": 0, "at": [0.71, 0.0, 5.07], "facing": 22, "look": [-0.10, 1.50, 8.2]},
                         {"f": "@lantern-4", "at": [0.71, 0.0, 5.07], "facing": 22, "look": [0.30, 1.42, 5.75]},
                         {"f": "@lantern+2", "at": [0.71, 0.0, 5.07], "facing": 22, "look": [0.30, 1.42, 5.75]},
                         {"f": "@lantern+9", "at": [0.71, 0.0, 5.07], "facing": 22, "look": [0.05, 1.55, 8.2]},
                         {"f": "end", "at": [0.71, 0.0, 5.07], "facing": 22, "look": [0.05, 1.55, 8.2]},
                     ]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [0.085, 1.32, 5.24]},
                {"kind": "point", "f": "@lantern-6", "len": 44, "side": "r", "target": [0.40, 0.95, 5.18]},
                {"kind": "nod", "f": "@said", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "headShake", "f": "@what", "len": 14},
            ],
        },
        sub_shots=subs("two_shot", "closeup", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.20, 1.74, 10.2], [0.20, 0.90, 4.95], 45,
                        [0.20, 1.73, 9.95], [0.20, 0.91, 4.95], 44.4),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static([0.085, 0.50, 5.24], lit=True),
                flame_prop([bkey(0, [0.085, 0.78, 5.46]),
                            bkey("@lantern", [0.085, 0.75, 5.46]),
                            bkey("@lantern+6", [0.085, 0.81, 5.46]),
                            bkey("end", [0.085, 0.78, 5.46])], scale=1.5),
                lantern_static([0.40, 0.02, 5.15], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [0.9, 1.9, 6.0], color="#ffd9a8", i=1.0, reach=5.5, flicker=0.05),
                rim_fixed("elder", [0.085, 1.5, 5.5], color="#ffc46a", i=0.9, reach=4.2, flicker=0.09),
                rim_fixed("elder", [-1.4, 2.0, 5.8], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("hero", [-0.2, 1.9, 6.3], color="#ffd9a8", i=0.85, reach=5.5, flicker=0.04),
                rim_fixed("hero", [1.6, 2.0, 6.2], color="#9fb8ff", i=0.65, reach=5.5, flicker=0.03),
            ],
        },
    )

    # 25 — "I told them I tore Mira's star. I blamed the wind."
    sb.add_shot(
        "25", set_name="square-night", cut=True, subject="group:elder,hero,nb1", shot="wide", fov=47,
        figs={
            "elder": {"at": [-0.66, 0.0, 4.75], "facing": -18, "look": [0.40, 1.45, 8.0]},
            "hero": {"at": [0.04, 0.0, 5.10], "facing": 0, "look": [0.10, 1.45, 8.2]},
            "nb1": {"at": [0.68, 0.0, 4.80], "facing": 16, "look": [-0.15, 1.45, 8.2]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [-0.32, 1.32, 5.18]},
                {"kind": "headShake", "f": "@wind+10", "len": 16},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@tore-8", "len": 16, "side": "r", "target": [0.0, 1.30, 5.34]},
                {"kind": "point", "f": "@blamed-4", "len": 16, "side": "l", "target": [0.50, 1.42, 5.36]},
                {"kind": "headShake", "f": "@wind+2", "len": 14},
            ],
            "nb1": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headShake", "f": "@miras+6", "len": 14},
            ],
        },
        sub_shots=subs("wide", "medium", "group:elder,hero,nb1", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([0.18, 1.80, 10.4], [0.18, 0.90, 4.95], 47,
                        [0.18, 1.79, 10.1], [0.18, 0.91, 4.95], 46.2),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([-0.32, 0.50, 5.18], lit=True),
                flame_prop([bkey(0, [-0.32, 0.78, 5.40]),
                            bkey("@tore", [-0.32, 0.75, 5.40]),
                            bkey("@tore+6", [-0.32, 0.81, 5.40]),
                            bkey("end", [-0.32, 0.78, 5.40])], scale=1.5),
                lantern_static([-0.02, 0.02, 5.22], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [0.3, 1.9, 6.0], color="#ffd9a8", i=1.0, reach=5.5, flicker=0.05),
                rim_fixed("elder", [-0.32, 1.5, 5.6], color="#ffc46a", i=0.9, reach=4.2, flicker=0.09),
                rim_fixed("hero", [0.0, 1.85, 6.4], color="#ffd9a8", i=0.95, reach=5.5, flicker=0.04),
                rim_fixed("hero", [0.8, 1.9, 6.3], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("nb1", [1.5, 1.9, 6.2], color="#9fb8ff", i=0.65, reach=5.5, flicker=0.03),
            ],
            "bursts": [dust("@blamed", [0.45, 1.45, 5.4], colors=WARM, n=6, speed=0.9)],
        },
    )

    # 26 — "I lied to her. I said, and my voice cracked."
    sb.add_shot(
        "26", set_name="square-night", cut=True, subject="hero", shot="face_closeup", fov=44,
        figs={
            "hero": {"at": [0.0, 0.0, 5.15], "facing": 0, "look": [0.15, 1.45, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": "@cracked-3"},
                {"kind": "headDrop", "f": "@cracked-2", "len": 12},
                {"kind": "sniff", "f": "@cracked", "len": 14},
            ],
        },
        sub_shots=subs("face_closeup", "closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.0, 1.76, 8.75], [0.0, 0.72, 5.15], 44,
                        [0.0, 1.75, 8.45], [0.0, 0.78, 5.15], 42.5),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([-0.36, 0.02, 5.25], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [0.8, 1.8, 6.4], color="#ffd9a8", i=0.9, reach=5.0, flicker=0.04),
                rim_fixed("hero", [-0.8, 1.8, 6.4], color="#9fb8ff", i=0.65, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 27 — "The whole square went still." — elder holds the lit lantern forward, four clear faces
    sb.add_shot(
        "27", set_name="square-night", cut=True, subject="group:elder,hero,nbm,nb2", shot="wide", fov=46,
        figs={
            "elder": {"at": [-0.85, 0.0, 5.22], "facing": -26, "look": [0.0, 1.45, 9.0]},
            "hero": {"at": [-0.285, 0.0, 5.06], "facing": -2, "look": [0.0, 1.45, 9.0]},
            "nbm": {"at": [0.285, 0.0, 5.12], "facing": 8, "look": [0.0, 1.45, 9.0]},
            "nb2": {"at": [0.85, 0.0, 5.24], "facing": 16, "look": [0.0, 1.45, 9.0]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [-0.558, 1.34, 5.545]},
                {"kind": "headShake", "f": "@went+6", "len": 14},
                {"kind": "nod", "f": "@still-8", "n": 1},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "headShake", "f": "@went+8", "len": 14},
            ],
            "nb2": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
            ],
            "nbm": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@still-6", "n": 1},
            ],
        },
        sub_shots=subs("wide", "medium", "group:elder,hero,nbm,nb2", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([0.0, 1.86, 10.7], [0.0, 1.10, 5.0], 46,
                        [0.0, 1.85, 10.42], [0.0, 1.11, 5.0], 45.4),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static([-0.558, 0.53, 5.545], lit=True),
                flame_prop([bkey(0, [-0.558, 0.81, 5.765]),
                            bkey("@went", [-0.558, 0.79, 5.765]),
                            bkey("@went+6", [-0.558, 0.84, 5.765]),
                            bkey("end", [-0.558, 0.81, 5.765])], scale=1.5),
                lantern_static([-0.05, 0.02, 5.36], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [-0.23, 1.9, 6.5], color="#ffd9a8", i=1.0, reach=5.5, flicker=0.05),
                rim_fixed("elder", [-0.558, 1.15, 5.95], color="#ffc46a", i=0.95, reach=4.2, flicker=0.09),
                rim_fixed("hero", [0.005, 1.85, 6.5], color="#ffd9a8", i=0.95, reach=5.5, flicker=0.04),
                rim_fixed("hero", [0.8, 1.9, 6.4], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("nbm", [0.495, 1.9, 6.5], color="#ffd9a8", i=0.85, reach=5.2, flicker=0.04),
                rim_fixed("nb2", [1.38, 1.9, 6.3], color="#9fb8ff", i=0.65, reach=5.5, flicker=0.03),
            ],
        },
    )

    # 28 — "I opened my fist, and the torn point lay on my palm."
    sb.add_shot(
        "28", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=43,
        figs={
            "hero": {"at": [-0.15, 0.0, 5.02], "facing": 0, "look": [0.0, 1.15, 5.4],
                     "keys": [
                         {"f": 0, "at": [-0.15, 0.0, 5.02], "facing": 0, "look": [0.0, 1.15, 5.4]},
                         {"f": "@opened+1", "at": [-0.15, 0.0, 5.02], "facing": 0, "look": [0.0, 1.15, 5.4]},
                         {"f": "@torn", "at": [-0.15, 0.0, 5.02], "facing": 0, "look": [0.16, 1.26, 5.46]},
                         {"f": "@palm-3", "at": [-0.15, 0.0, 5.02], "facing": 0, "look": [0.5, 1.55, 8.0]},
                         {"f": "end", "at": [-0.15, 0.0, 5.02], "facing": 0, "look": [0.5, 1.55, 8.0]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@opened-2", "len": 9999, "side": "r", "target": [-0.42, 1.08, 5.38]},
                {"kind": "reach", "f": "@opened-2", "len": 9999, "side": "l", "target": [0.12, 1.08, 5.38]},
                {"kind": "nod", "f": "@palm-2", "n": 1},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.02, 1.70, 8.7], [0.02, 0.74, 5.02], 43,
                        [0.02, 1.69, 8.45], [0.02, 0.75, 5.02], 42.3),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                star_point_big([bkey(0, [0.16, 1.36, 5.42], hidden=True),
                                bkey("@torn-1", [0.16, 1.36, 5.42], hidden=True),
                                bkey("@torn", [0.16, 1.36, 5.42], hidden=False),
                                bkey("@torn+5", [0.16, 1.25, 5.44], ease="inOut"),
                                bkey("end", [0.16, 1.25, 5.44])], k=1.45),
                lantern_static([-0.42, 0.02, 5.14], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [0.7, 1.75, 6.3], color="#ffd9a8", i=0.85, reach=5.0, flicker=0.04),
                rim_fixed("hero", [-0.6, 1.8, 6.3], color="#9fb8ff", i=0.6, reach=5.0, flicker=0.03),
                rim_fixed("hero", [0.16, 1.62, 6.25], color="#ffe9b0", i=0.5, reach=3.2, flicker=0.03,
                          keys=[[0, 0.45], ["@torn", 0.95]]),
            ],
            "bursts": [dust("@torn", [0.16, 1.28, 5.48], colors=WARM, n=8, speed=0.9)],
        },
    )

    # 29 — "Warm flame caught in the lantern again."
    sb.add_shot(
        "29", set_name="square-night", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={
            "hero": {"at": [-0.12, 0.0, 5.02], "facing": 0, "look": [0.40, 1.15, 5.30],
                     "keys": [
                         {"f": 0, "at": [-0.12, 0.0, 5.02], "facing": 0, "look": [0.40, 1.15, 5.30]},
                         {"f": "@caught-1", "at": [-0.12, 0.0, 5.02], "facing": 0, "look": [0.40, 1.15, 5.30]},
                         {"f": "@caught", "at": [-0.12, 0.0, 5.02], "facing": 0, "look": [0.40, 1.35, 5.36]},
                         {"f": "@caught+8", "at": [-0.12, 0.0, 5.02], "facing": 0, "look": [0.2, 1.55, 8.0]},
                         {"f": "end", "at": [-0.12, 0.0, 5.02], "facing": 0, "look": [0.2, 1.55, 8.0]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [0.40, 1.70, 5.28]},
                {"kind": "nod", "f": "@caught+6", "n": 2},
            ],
        },
        sub_shots=subs("three_quarter", "closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.02, 1.70, 9.15], [0.02, 0.86, 5.02], 44,
                        [0.02, 1.69, 8.85], [0.02, 0.87, 5.02], 43),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_path([bkey(0, [0.40, 0.88, 5.28]),
                              bkey("@caught-1", [0.40, 0.88, 5.28]),
                              bkey("@caught", [0.40, 0.88, 5.28], hidden=True),
                              bkey("end", [0.40, 0.88, 5.28], hidden=True)], lit=False),
                lantern_path([bkey(0, [0.40, 0.88, 5.28], hidden=True),
                              bkey("@caught-1", [0.40, 0.88, 5.28], hidden=True),
                              bkey("@caught", [0.40, 0.88, 5.28], hidden=False),
                              bkey("end", [0.40, 0.88, 5.28], hidden=False)], lit=True),
                flame_prop([bkey(0, [0.40, 1.16, 5.50], hidden=True),
                            bkey("@caught-1", [0.40, 1.16, 5.50], hidden=True),
                            bkey("@caught", [0.40, 1.16, 5.50], hidden=False),
                            bkey("@caught+4", [0.40, 1.19, 5.50]),
                            bkey("@caught+9", [0.40, 1.13, 5.50]),
                            bkey("end", [0.40, 1.16, 5.50])], scale=1.55),
            ],
            "rims": [
                rim_fixed("hero", [0.40, 1.55, 5.75], color="#ffc46a", i=1.2, reach=4.4, flicker=0.09,
                          keys=[[0, 0.15], ["@warm", 0.3], ["@caught", 1.35]]),
                rim_fixed("hero", [0.9, 1.7, 6.2], color="#ffd9a8", i=0.8, reach=5.0, flicker=0.04),
                rim_fixed("hero", [-0.7, 1.8, 6.2], color="#9fb8ff", i=0.6, reach=5.0, flicker=0.03),
            ],
            "bursts": [dust("@caught", [0.40, 1.35, 5.4], colors=WARM, n=12, speed=1.5)],
        },
    )

    # 30 — "Light spilled over the torn paper point."
    sb.add_shot(
        "30", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=44,
        figs={
            "hero": {"at": [-0.10, 0.0, 5.02], "facing": 0, "look": [0.1, 1.5, 8.0],
                     "keys": [
                         {"f": 0, "at": [-0.10, 0.0, 5.02], "facing": 0, "look": [0.1, 1.5, 8.0]},
                         {"f": "@spilled-1", "at": [-0.10, 0.0, 5.02], "facing": 0, "look": [0.1, 1.5, 8.0]},
                         {"f": "@spilled", "at": [-0.10, 0.0, 5.02], "facing": 0, "look": [-0.48, 1.3, 5.4]},
                         {"f": "@torn+8", "at": [-0.10, 0.0, 5.02], "facing": 0, "look": [0.1, 1.5, 8.0]},
                         {"f": "end", "at": [-0.10, 0.0, 5.02], "facing": 0, "look": [0.1, 1.5, 8.0]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [0.38, 1.72, 5.30]},
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [-0.46, 1.12, 5.34]},
                {"kind": "nod", "f": "@spilled", "n": 2},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.03, 1.70, 9.15], [0.03, 0.86, 5.02], 44,
                        [0.03, 1.69, 8.88], [0.03, 0.87, 5.02], 43),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static([0.38, 0.90, 5.30], lit=True),
                flame_prop([bkey(0, [0.38, 1.18, 5.52]),
                            bkey("@spilled", [0.38, 1.16, 5.52]),
                            bkey("@spilled+5", [0.38, 1.21, 5.52]),
                            bkey("end", [0.38, 1.18, 5.52])], scale=1.5),
                star_point_big([bkey(0, [-0.48, 1.27, 5.36])], k=1.45),
            ],
            "rims": [
                rim_fixed("hero", [0.38, 1.6, 5.8], color="#ffc46a", i=1.2, reach=4.4, flicker=0.09,
                          keys=[[0, 0.4], ["@spilled", 1.5]]),
                rim_fixed("hero", [-0.48, 1.74, 6.2], color="#ffe9b0", i=0.5, reach=3.2, flicker=0.03,
                          keys=[[0, 0.75], ["@spilled", 0.95]]),
                rim_fixed("hero", [0.9, 1.7, 6.2], color="#ffd9a8", i=0.8, reach=5.0, flicker=0.04),
                rim_fixed("hero", [-0.7, 1.8, 6.2], color="#9fb8ff", i=0.55, reach=5.0, flicker=0.03),
            ],
            "bursts": [
                dust("@spilled", [0.30, 1.25, 5.4], colors=WARM, n=14, speed=1.8),
                dust("@over", [-0.45, 1.3, 5.42], colors=WARM, n=8, speed=0.9),
            ],
        },
    )

    # 31 — "The elder nodded toward the mine road. Go."
    sb.add_shot(
        "31", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=45,
        figs={
            "elder": {"at": [-0.586, 0.0, 4.95], "facing": -18, "look": [0.45, 1.50, 8.2]},
            "hero": {"at": [0.624, 0.0, 5.05], "facing": 20, "look": [0.0, 1.50, 8.2]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "point", "f": "@nodded-4", "len": 46, "side": "l", "target": [0.55, 1.65, 5.35]},
                {"kind": "nod", "f": "@nodded", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [0.02, 1.46, 5.22]},
                {"kind": "nod", "f": "@go", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.14, 1.74, 10.2], [0.14, 0.90, 4.95], 45,
                        [0.14, 1.73, 9.95], [0.14, 0.91, 4.95], 44.4),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([0.02, 0.64, 5.22], lit=True),
                flame_prop([bkey(0, [0.02, 0.92, 5.44]),
                            bkey("@go", [0.02, 0.89, 5.44]),
                            bkey("@go+5", [0.02, 0.95, 5.44]),
                            bkey("end", [0.02, 0.92, 5.44])], scale=1.5),
            ],
            "rims": [
                rim_fixed("hero", [0.02, 1.55, 5.75], color="#ffc46a", i=1.1, reach=4.4, flicker=0.09,
                          keys=[[0, 0.7], ["@go", 1.1]]),
                rim_fixed("hero", [1.5, 1.9, 6.0], color="#ffd9a8", i=0.9, reach=5.5, flicker=0.04),
                rim_fixed("hero", [0.9, 2.0, 6.1], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("elder", [-1.4, 1.9, 6.0], color="#ffd9a8", i=0.9, reach=5.5, flicker=0.05),
                rim_fixed("elder", [-0.2, 2.0, 6.1], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
            ],
        },
    )

    # 32 — "The old mine started to collapse. I ran in with my lantern burning bright."
    sb.add_shot(
        "32", set_name="mine-tunnel", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={
            "hero": {"at": [0.55, 0.0, 1.35], "facing": 180, "look": [0.55, 1.3, -2.0],
                     "keys": [
                         {"f": 0, "at": [0.55, 0.0, 1.35], "facing": 180, "look": [0.55, 1.3, -2.0]},
                         {"f": "@collapse", "at": [0.55, 0.0, 1.15], "facing": 180, "look": [0.55, 1.3, -2.0]},
                         {"f": "@ran", "at": [0.53, 0.0, 0.30], "facing": 180, "look": [0.55, 1.3, -2.0]},
                         {"f": "@lantern", "at": [0.47, 0.0, 0.0], "facing": 180, "look": [0.55, 1.3, -2.0]},
                         {"f": "@bright", "at": [0.42, 0.0, -0.15], "facing": 180, "look": [0.55, 1.3, -2.0]},
                         {"f": "end", "at": [0.42, 0.0, -0.15], "facing": 180, "look": [0.55, 1.3, -2.0]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": 9999,
                 "joints": {"l_arm": [0.692, -0.719, 0], "l_elbow": -2.364}},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.55, 1.62, -4.3], [0.55, 0.98, 0.4], 46,
                        [0.55, 1.60, -4.15], [0.55, 0.98, 0.4], 45.4),
            "light": TUNNEL_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, [0.05, 0.41, 1.23]),
                              bkey("@collapse", [0.05, 0.41, 1.03]),
                              bkey("@ran", [0.03, 0.41, 0.18]),
                              bkey("@lantern", [-0.03, 0.41, -0.12]),
                              bkey("@bright", [-0.08, 0.41, -0.27]),
                              bkey("end", [-0.08, 0.41, -0.27])], lit=True),
                flame_prop([bkey(0, [0.05, 0.69, 1.01]),
                            bkey("@collapse", [0.05, 0.69, 0.81]),
                            bkey("@ran", [0.03, 0.69, -0.04]),
                            bkey("@lantern", [-0.03, 0.69, -0.34]),
                            bkey("@bright", [-0.08, 0.69, -0.49]),
                            bkey("end", [-0.08, 0.69, -0.49])], scale=1.6),
                rock_prop([bkey(0, [-0.35, 3.4, 1.5]),
                           bkey("@collapse+2", [-0.35, 0.15, 1.5], ease="expoIn"),
                           bkey("end", [-0.35, 0.15, 1.5])], variant=0),
                rock_prop([bkey(0, [1.35, 3.5, 1.0]),
                           bkey("@collapse+10", [1.35, 0.15, 1.0], ease="expoIn"),
                           bkey("end", [1.35, 0.15, 1.0])], variant=1),
                rock_prop([bkey(0, [-0.25, 3.6, 0.2]),
                           bkey("@ran+8", [-0.25, 0.15, 0.2], ease="expoIn"),
                           bkey("end", [-0.25, 0.15, 0.2])], variant=2),
                rock_prop([bkey(0, [1.3, 3.2, 0.0]),
                           bkey("@bright-6", [1.3, 0.15, 0.0], ease="expoIn"),
                           bkey("end", [1.3, 0.15, 0.0])], variant=0),
                rock_prop([bkey(0, [0.85, 3.2, 2.4]),
                           bkey(14, [0.85, 0.15, 2.4], ease="expoIn"),
                           bkey("end", [0.85, 0.15, 2.4])], variant=1),
                rock_prop([bkey(0, [-0.45, 0.1, 2.9])], variant=2),
                rock_prop([bkey(0, [1.4, 0.1, 2.9])], variant=0),
            ],
            "rims": [
                rim_actor("hero", color="#ffd9a8", i=1.0, keys=[[0, 0.55], ["@collapse", 0.85], ["@ran", 1.0], ["@bright", 1.6]], flicker=0.09),
                rim_actor("hero", color="#9fb8ff", i=0.6, flicker=0.03),
                rim_fixed("hero", [0.3, 1.75, -2.4], color="#ffd9a8", i=1.6, reach=7.5, flicker=0.08,
                          keys=[[0, 0.5], ["@ran", 1.0], ["@bright", 1.35]]),
                rim_fixed("hero", [-0.8, 1.9, -1.0], color="#9fb8ff", i=0.9, reach=7.0, flicker=0.03),
            ],
            "bursts": [
                dust("@collapse+2", [-0.35, 1.2, 1.5], colors=GRAY, n=12, speed=2.0),
                dust("@collapse+10", [1.35, 1.2, 1.0], colors=GRAY, n=10, speed=2.0),
                dust("@ran+8", [-0.25, 1.2, 0.2], colors=GRAY, n=12, speed=2.0),
                dust("@bright-6", [1.3, 1.2, 0.0], colors=GRAY, n=10, speed=2.0),
            ],
        },
    )

    # 33 — "I found Mira trapped behind falling rock, holding her torn star."
    sb.add_shot(
        "33", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=46,
        figs={
            "hero": {"at": [0.72, 0.0, -2.55], "facing": -48, "look": [1.40, 1.12, -1.70],
                     "keys": [
                         {"f": 0, "at": [0.72, 0.0, -2.55], "facing": -48, "look": [1.40, 1.12, -1.70]},
                         {"f": "@falling-4", "at": [0.72, 0.0, -2.55], "facing": -48, "look": [1.50, 1.28, -1.75]},
                         {"f": "@falling+8", "at": [0.72, 0.0, -2.55], "facing": -48, "look": [1.38, 1.08, -1.70]},
                         {"f": "end", "at": [0.72, 0.0, -2.55], "facing": -48, "look": [1.38, 1.08, -1.70]},
                     ]},
            "mira": {"at": [1.34, 0.0, -2.92], "facing": 25, "look": [0.88, 1.32, 0.4],
                     "keys": [
                         {"f": 0, "at": [1.34, 0.0, -2.92], "facing": 25, "look": [0.88, 1.32, 0.4]},
                         {"f": "@falling-2", "at": [1.34, 0.0, -2.92], "facing": 25, "look": [1.85, 1.50, -1.70]},
                         {"f": "@falling+8", "at": [1.34, 0.0, -2.92], "facing": 25, "look": [0.88, 1.32, 0.40]},
                         {"f": "@holding+4", "at": [1.34, 0.0, -2.92], "facing": 25, "look": [1.28, 1.04, -2.52]},
                         {"f": "@holding+10", "at": [1.34, 0.0, -2.92], "facing": 25, "look": [0.88, 1.32, 0.40]},
                         {"f": "end", "at": [1.34, 0.0, -2.92], "facing": 25, "look": [0.88, 1.32, 0.40]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": 9999,
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5}},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "pose", "f": 0, "len": 9999,
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5,
                            "l_arm": [0, 0, 0], "l_elbow": -1.5}},
                {"kind": "headShake", "f": "@falling-4", "len": 16},
                {"kind": "nod", "f": "@holding", "n": 1},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.02, 1.46, 1.30], [1.22, 1.03, -2.85], 46,
                        [1.02, 1.46, 1.14], [1.22, 1.04, -2.85], 45.6),
            "light": TUNNEL_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static([0.741, 0.29, -2.02], lit=True),
                flame_prop([bkey(0, [0.741, 0.57, -1.80])], scale=1.5),
                star_torn([bkey(0, [1.24, 0.44, -2.70])]),
                rock_prop([bkey(0, [2.16, 2.35, -2.80]),
                           bkey("@falling", [2.16, 1.60, -2.80]),
                           bkey("@rock", [2.16, 0.05, -2.80], ease="expoIn"),
                           bkey("end", [2.16, 0.05, -2.80])], variant=1, scale=1.15),
                rock_prop([bkey(0, [0.85, 0.05, -3.35])], variant=0, scale=0.9),
                rock_prop([bkey(0, [2.55, 0.10, -3.30])], variant=1, scale=1.0),
                rock_prop([bkey(0, [0.9, 0.50, -3.95])], variant=2, scale=0.9),
                rock_prop([bkey(0, [2.55, 0.55, -3.95])], variant=0, scale=1.0),
            ],
            "rims": [
                rim_fixed("hero", [0.85, 1.75, 0.3], color="#ffd9a8", i=1.35, reach=5.0, flicker=0.08),
                rim_fixed("hero", [1.55, 1.75, -1.2], color="#9fb8ff", i=0.8, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.10, 1.75, 0.1], color="#ffd9a8", i=1.35, reach=5.5, flicker=0.08),
                rim_fixed("mira", [1.7, 1.75, -1.2], color="#9fb8ff", i=0.8, reach=5.5, flicker=0.03),
                rim_fixed("mira", [0.88, 1.18, -1.40], color="#ffc46a", i=0.85, reach=3.6, flicker=0.08),
                rim_actor("hero", color="#ffd9a8", i=0.9, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
            "bursts": [
                dust("@falling", [2.16, 1.55, -2.78], colors=GRAY, n=12, speed=1.8),
                dust("@rock", [2.16, 0.55, -2.78], colors=GRAY, n=14, speed=2.0),
            ],
        },
    )

    # 34 — "I knelt beside her and tied the paper point back on."
    # Two-shot tableau: hero kneels left, Mira sits right holding the torn star up by its
    # right arm; the star sits in the gap between their faces; hero's left hand brings the
    # missing paper point up from beside his knee, sets it in the notch at "paper/point",
    # and the full star appears at "on".
    sb.add_shot(
        "34", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=46,
        figs={
            "hero": {"at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.36, 1.30, -1.55],
                     "keys": [
                         {"f": 0, "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.36, 1.30, -1.55]},
                         {"f": "@knelt", "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.36, 1.30, -1.55]},
                         {"f": "@tied", "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.30, 1.22, -1.70]},
                         {"f": "@paper", "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.24, 1.08, -2.10]},
                         {"f": "@point", "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.24, 1.08, -2.10]},
                         {"f": "@on+2", "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.38, 1.27, -1.60]},
                         {"f": "end", "at": [0.66, 0.0, -2.98], "facing": -14, "look": [1.38, 1.27, -1.60]},
                     ]},
            "mira": {"at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.30, 1.18, -1.55],
                     "keys": [
                         {"f": 0, "at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.30, 1.18, -1.55]},
                         {"f": "@knelt", "at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.32, 1.16, -1.60]},
                         {"f": "@tied", "at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.24, 1.08, -2.10]},
                         {"f": "@point", "at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.24, 1.08, -2.10]},
                         {"f": "@on+2", "at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.30, 1.22, -1.50]},
                         {"f": "end", "at": [1.80, 0.0, -3.10], "facing": 20, "look": [1.30, 1.22, -1.50]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "kneel", "f": 0, "len": 9999},
                # P1: holds the missing paper point beside his knee
                {"kind": "pose", "f": 0, "len": "@and-2", "eout": 8,
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5,
                            "l_arm": [-0.74, -0.73, 2.60], "l_elbow": -1.80}},
                # P2: brings it across to the torn notch, rotating the wrist
                {"kind": "pose", "f": "@and-2", "len": "@point-4", "ein": 12, "eout": 8,
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5,
                            "l_arm": [-0.74, -0.47, 1.85], "l_elbow": -1.80}},
                # P3: presses the point home and keeps hold of the mended star
                {"kind": "pose", "f": "@point-4", "len": 9999, "ein": 8,
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5,
                            "l_arm": [-0.74, -0.73, 1.10], "l_elbow": -1.40}},
                {"kind": "nod", "f": "@on+6", "n": 1},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "sit", "f": 0, "len": 9999},
                # right hand holds the torn star up by its right arm; left hand rests on her lap
                {"kind": "pose", "f": 0, "len": 9999,
                 "joints": {"r_arm": [-0.74, 0.07, 1.60], "r_elbow": -1.80,
                            "l_arm": [0.29, -0.47, 1.35], "l_elbow": -2.20}},
                {"kind": "nod", "f": "@tied", "n": 1},
                {"kind": "nod", "f": "@on+2", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "closeup", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.22, 1.62, 1.55], [1.22, 0.70, -3.05], 42.5,
                        [1.22, 1.61, 1.50], [1.22, 0.71, -3.05], 42.2),
            "light": TUNNEL_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                bprop(scale_boxes(STAR_TORN_BOXES, 0.80),
                      [bkey(0, [1.20, 0.86, -2.80], hidden=False),
                       bkey("@on-1", [1.20, 0.86, -2.80], hidden=False),
                       bkey("@on", [1.20, 0.86, -2.80], hidden=True),
                       bkey("end", [1.20, 0.86, -2.80], hidden=True)],
                      tags=["torn-star", "star"], shadow=False),
                bprop(scale_boxes(STAR_FULL_BOXES, 0.80),
                      [bkey(0, [1.20, 0.86, -2.80], hidden=True),
                       bkey("@on-1", [1.20, 0.86, -2.80], hidden=True),
                       bkey("@on", [1.20, 0.86, -2.80], hidden=False),
                       bkey("end", [1.20, 0.86, -2.80], hidden=False)],
                      tags=["star"], shadow=False),
                star_point_big([
                    bkey(0, [0.82, 0.57, -2.71], rot=[0, 0, -18], hidden=False),
                    bkey("@and-2", [0.82, 0.57, -2.71], rot=[0, 0, -18], hidden=False),
                    bkey("@tied-4", [0.90, 0.59, -2.73], rot=[0, 0, -14], ease="inOut"),
                    bkey("@tied+2", [1.02, 0.63, -2.77], rot=[0, 0, -8], ease="inOut"),
                    bkey("@paper", [1.12, 0.625, -2.79], rot=[0, 0, -4], ease="inOut"),
                    bkey("@point-6", [1.16, 0.645, -2.795], rot=[0, 0, -3], ease="inOut"),
                    bkey("@point", [1.20, 0.6296, -2.80], rot=[0, 0, 0], ease="cubicOut"),
                    bkey("@on-1", [1.20, 0.6296, -2.80], rot=[0, 0, 0], hidden=False),
                    bkey("@on", [1.20, 0.6296, -2.80], rot=[0, 0, 0], hidden=True),
                    bkey("end", [1.20, 0.6296, -2.80], rot=[0, 0, 0], hidden=True)], k=0.80),
                rock_prop([bkey(0, [2.2, 0.2, -3.95])], variant=1, scale=1.3),
                rock_prop([bkey(0, [1.3, 0.1, -4.5])], variant=2, scale=1.2),
                rock_prop([bkey(0, [0.2, 0.1, -4.05])], variant=0, scale=1.0),
            ],
            "rims": [
                rim_fixed("hero", [0.55, 1.55, -1.2], color="#ffd9a8", i=1.4, reach=5.0, flicker=0.08),
                rim_fixed("hero", [1.45, 1.6, -1.5], color="#9fb8ff", i=0.85, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.2, 1.35, -1.2], color="#ffd9a8", i=1.4, reach=4.8, flicker=0.08),
                rim_fixed("mira", [0.45, 1.4, -0.9], color="#9fb8ff", i=0.85, reach=5.2, flicker=0.03),
                rim_fixed("hero", [1.20, 0.92, -2.45], color="#ffc46a", i=0.45, reach=3.0, flicker=0.09),
                rim_fixed("mira", [1.20, 0.92, -2.45], color="#ffc46a", i=0.45, reach=3.2, flicker=0.09),
                rim_actor("hero", color="#ffd9a8", i=0.9, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
            "bursts": [dust("@on", [1.20, 0.72, -2.82], colors=WARM, n=12, speed=1.6)],
        },
    )

    # 35 — "\"I'm sorry,\" I said. Mira smiled through tears and hugged me."
    sb.add_shot(
        "35", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="reaction_closeup", fov=44,
        figs={
            "hero": {"at": [0.88, 0.0, -3.01], "facing": -22, "look": [1.10, 1.36, 0.8],
                     "keys": [
                         {"f": 0, "at": [0.88, 0.0, -3.01], "facing": -22, "look": [1.10, 1.36, 0.8]},
                         {"f": "@sorry-4", "at": [0.88, 0.0, -3.01], "facing": -22, "look": [1.10, 1.36, 0.8]},
                         {"f": "@smiled-2", "at": [0.88, 0.0, -3.01], "facing": -22, "look": [1.10, 1.36, 0.8]},
                         {"f": "@hugged-6", "at": [0.88, 0.0, -3.01], "facing": -22, "look": [1.42, 1.22, -2.25]},
                         {"f": "end", "at": [0.88, 0.0, -3.01], "facing": -22, "look": [1.42, 1.22, -2.25]},
                     ]},
            "mira": {"at": [1.46, 0.0, -3.05], "facing": 15, "look": [1.05, 1.30, 0.8],
                     "keys": [
                         {"f": 0, "at": [1.46, 0.0, -3.05], "facing": 15, "look": [1.05, 1.30, 0.8]},
                         {"f": "@sorry-2", "at": [1.46, 0.0, -3.05], "facing": 15, "look": [0.88, 1.42, -2.30]},
                         {"f": "@smiled-2", "at": [1.46, 0.0, -3.05], "facing": 15, "look": [0.95, 1.40, -2.32]},
                         {"f": "@smiled+4", "at": [1.46, 0.0, -3.05], "facing": 15, "look": [1.05, 1.30, 0.8]},
                         {"f": "@hugged-6", "at": [1.46, 0.0, -3.05], "facing": 15, "look": [0.88, 1.36, -2.30]},
                         {"f": "end", "at": [1.46, 0.0, -3.05], "facing": 15, "look": [0.88, 1.36, -2.30]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "headShake", "f": "@sorry-6", "len": 16},
                {"kind": "talk", "f": "@sorry-2", "len": 22, "amt": 1},
                {"kind": "nod", "f": "@smiled+6", "n": 1},
                {"kind": "pose", "f": "@hugged-10", "len": 9999, "ein": 8,
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5,
                            "l_arm": [-0.40, 0.00, -1.20], "l_elbow": 0.0}},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "pose", "f": 0, "len": "@hugged-12",
                 "joints": {"r_arm": [0, 0, 0], "r_elbow": -1.5,
                            "l_arm": [0, 0, 0], "l_elbow": -1.5}},
                {"kind": "nod", "f": "@smiled", "n": 2},
                {"kind": "pose", "f": "@hugged-10", "len": 9999, "ein": 8, "eout": 6,
                 "joints": {"r_arm": [-1.5, 0.3, 0.0], "r_elbow": -1.2,
                            "l_arm": [-0.8, 0.0, 1.8], "l_elbow": 0.2}},
            ],
        },
        sub_shots=subs("reaction_closeup", "closeup", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.12, 1.40, 0.60], [1.10, 0.82, -3.05], 44,
                        [1.12, 1.39, 0.48], [1.10, 0.82, -3.05], 43.3),
            "light": TUNNEL_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                star_full([bkey(0, [1.398, 0.42, -2.818])]),
                lantern_static([0.74, 0.02, -2.55], lit=True),
                flame_prop([bkey(0, [0.74, 0.30, -2.33])], scale=1.5),
                rock_prop([bkey(0, [2.1, 0.15, -3.9])], variant=1, scale=1.2),
                rock_prop([bkey(0, [0.4, 0.1, -4.5])], variant=2, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [0.5, 1.5, -1.3], color="#ffd9a8", i=1.45, reach=5.0, flicker=0.08),
                rim_fixed("hero", [1.4, 1.5, -1.6], color="#9fb8ff", i=0.85, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.25, 1.35, -1.4], color="#ffd9a8", i=1.45, reach=4.8, flicker=0.08),
                rim_fixed("mira", [0.35, 1.4, -1.1], color="#9fb8ff", i=0.85, reach=5.2, flicker=0.03),
                rim_fixed("hero", [0.74, 0.56, -2.35], color="#ffc46a", i=0.9, reach=3.2, flicker=0.09),
                rim_fixed("mira", [0.74, 0.56, -2.35], color="#ffc46a", i=0.9, reach=3.4, flicker=0.09),
                rim_actor("hero", color="#ffd9a8", i=0.9, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
        },
    )

    # 36 — "I lifted the lantern high and carried Mira out through the falling rocks."
    sb.add_shot(
        "36", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [1.12, 0.0, -2.85], "facing": 0, "look": [1.38, 1.45, 2.2],
                     "keys": [
                         {"f": 0, "at": [1.12, 0.0, -2.85], "facing": 0, "look": [1.38, 1.45, 2.2]},
                         {"f": "@carried", "at": [1.12, 0.0, -1.65], "facing": 0, "look": [1.38, 1.45, 2.2]},
                         {"f": "end", "at": [1.12, 0.0, -0.82], "facing": 0, "look": [1.38, 1.45, 2.2]},
                     ]},
            "mira": {"at": [1.78, 0.56, -2.77], "facing": 0, "look": [1.38, 1.35, 2.2],
                     "keys": [
                         {"f": 0, "at": [1.78, 0.56, -2.77], "facing": 0, "look": [1.38, 1.35, 2.2]},
                         {"f": "@carried", "at": [1.78, 0.56, -1.57], "facing": 0, "look": [1.38, 1.35, 2.2]},
                         {"f": "end", "at": [1.78, 0.56, -0.74], "facing": 0, "look": [1.38, 1.35, 2.2]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": "@carried-4",
                 "joints": {"r_arm": [-2.534, 0.686, 0], "r_elbow": -0.226}},
                {"kind": "pose", "f": "@carried-2", "len": 9999,
                 "joints": {"r_arm": [-2.558, 0.675, 0], "r_elbow": -0.268,
                            "l_arm": [0.6977, -0.7188, 0], "l_elbow": -1.5966}},
                {"kind": "nod", "f": "@mira", "n": 2},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.40, 1.66, 2.15], [1.36, 0.98, -0.60], 48,
                        [1.40, 1.82, 3.75], [1.36, 1.06, -0.60], 47),
            "light": TUNNEL_L,
            "tags": ["_scene", "airborne:mira@0-end"],
            "blockProps": [
                lantern_path([bkey(0, [0.60, 1.13, -2.69]),
                              bkey("@carried", [0.60, 1.13, -1.49]),
                              bkey("end", [0.60, 1.13, -0.66])], lit=True),
                flame_prop([bkey(0, [0.60, 1.41, -2.47]),
                            bkey("@carried", [0.60, 1.41, -1.27]),
                            bkey("end", [0.60, 1.41, -0.44])], scale=1.5),
                star_full([bkey(0, [1.78, 0.96, -2.52]),
                           bkey("@carried", [1.78, 0.96, -1.32]),
                           bkey("end", [1.78, 0.96, -0.49])]),
                rock_prop([bkey(0, [-0.15, 3.4, -1.6]),
                           bkey("@carried+2", [-0.15, 3.3, -1.6]),
                           bkey("@carried+8", [-0.15, 0.15, -1.6], ease="expoIn"),
                           bkey("end", [-0.15, 0.15, -1.6])], variant=0),
                rock_prop([bkey(0, [2.55, 3.5, -0.6]),
                           bkey("@falling-10", [2.55, 3.2, -0.6]),
                           bkey("@falling", [2.55, 0.15, -0.6], ease="expoIn"),
                           bkey("end", [2.55, 0.15, -0.6])], variant=1),
                rock_prop([bkey(0, [2.4, 3.2, -2.6]),
                           bkey("@rocks-10", [2.4, 2.9, -2.6]),
                           bkey("@rocks", [2.4, 0.15, -2.6], ease="expoIn"),
                           bkey("end", [2.4, 0.15, -2.6])], variant=2),
                rock_prop([bkey(0, [2.1, 0.1, -3.6])], variant=0),
                rock_prop([bkey(0, [-0.05, 0.1, -3.2])], variant=2),
            ],
            "rims": [
                rim_fixed("hero", [0.7, 1.9, 1.0], color="#ffd9a8", i=1.7, reach=6.5, flicker=0.08),
                rim_fixed("hero", [1.9, 1.9, 1.0], color="#9fb8ff", i=0.95, reach=6.5, flicker=0.03),
                rim_fixed("mira", [0.9, 1.7, 1.2], color="#ffd9a8", i=1.5, reach=6.0, flicker=0.08),
                rim_fixed("mira", [2.0, 1.7, 1.2], color="#9fb8ff", i=0.9, reach=6.0, flicker=0.03),
                rim_actor("hero", color="#ffd9a8", i=1.0, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
            "bursts": [
                dust("@carried+8", [-0.15, 1.2, -1.6], colors=GRAY, n=12, speed=2.0),
                dust("@falling", [2.55, 1.2, -0.6], colors=GRAY, n=12, speed=2.0),
                dust("@rocks", [2.4, 1.2, -2.6], colors=GRAY, n=12, speed=2.0),
            ],
        },
    )

    # 37 — "Dad and the neighbors saw me carry Mira out of the collapsing mine."
    sb.add_shot(
        "37", set_name="mine-road-night", cut=True, subject="two:hero,mira", shot="wide", fov=46,
        figs={
            "hero": {"at": [0.20, 0.0, 0.55], "facing": -8, "look": [0.43, 1.32, 4.6]},
            "mira": {"at": [0.72, 0.56, 0.62], "facing": -4, "look": [0.43, 1.32, 4.6],
                     "keys": [{"f": 0, "at": [0.72, 0.56, 0.62]},
                              {"f": "end", "at": [0.72, 0.56, 0.62]}]},
            "dad": {"at": [-0.44, 0.0, 0.0], "facing": -25, "look": [0.30, 1.35, 4.4]},
            "elder": {"at": [1.34, 0.0, 0.05], "facing": 24, "look": [0.55, 1.35, 4.4]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": 9999,
                 "joints": {"r_arm": [-0.3302, 0.0757, -0.2732], "r_elbow": -0.8371,
                            "l_arm": [0.6977, -0.7188, 0], "l_elbow": -1.5966}},
                {"kind": "nod", "f": "@carry", "n": 2},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
            "dad": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "palms", "f": "@saw+2", "len": 26},
                {"kind": "nod", "f": "@carry", "n": 2},
            ],
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@saw", "len": 9999, "side": "r", "target": [1.04, 1.28, 0.44]},
                {"kind": "nod", "f": "@saw", "n": 2},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.45, 1.60, 5.70], [0.45, 1.05, 0.6], 46.0,
                        [0.45, 1.59, 5.45], [0.45, 1.06, 0.6], 45.3),
            "light": NIGHT_L,
            "tags": ["_scene", "airborne:mira@0-end", "held_beat"],
            "blockProps": [
                lantern_static([-0.10, 0.17, 0.97], lit=True),
                flame_prop([bkey(0, [-0.10, 0.45, 1.19])], scale=1.5),
                star_full([bkey(0, [0.72, 0.95, 0.88])]),
                rock_prop([bkey(0, [1.75, 3.2, -1.1]),
                           bkey("@collapsing-8", [1.75, 3.0, -1.1]),
                           bkey("@collapsing", [1.75, 0.2, -1.1], ease="expoIn"),
                           bkey("end", [1.75, 0.2, -1.1])], variant=1),
                rock_prop([bkey(0, [-1.0, 0.15, -1.8])], variant=2, scale=1.2),
                rock_prop([bkey(0, [2.25, 0.15, -1.45])], variant=0, scale=1.3),
                rock_prop([bkey(0, [2.3, 0.7, -1.8])], variant=1, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [0.3, 1.85, 2.6], color="#ffd9a8", i=1.55, reach=6.0, flicker=0.08),
                rim_fixed("hero", [-0.5, 1.9, 2.6], color="#9fb8ff", i=0.9, reach=6.0, flicker=0.03),
                rim_fixed("mira", [0.55, 1.75, 2.7], color="#ffd9a8", i=1.45, reach=6.0, flicker=0.08),
                rim_fixed("mira", [-0.3, 1.85, 2.7], color="#9fb8ff", i=0.85, reach=6.0, flicker=0.03),
                rim_fixed("hero", [-0.10, 0.62, 1.22], color="#ffc46a", i=0.95, reach=3.2, flicker=0.09),
                rim_fixed("mira", [-0.10, 0.62, 1.22], color="#ffc46a", i=0.9, reach=3.4, flicker=0.09),
                rim_fixed("dad", [-0.55, 1.85, 2.3], color="#ffd9a8", i=1.1, reach=5.0, flicker=0.05),
                rim_fixed("dad", [0.2, 1.9, 2.4], color="#9fb8ff", i=0.7, reach=5.0, flicker=0.03),
                rim_fixed("elder", [1.36, 1.85, 2.3], color="#ffd9a8", i=1.1, reach=5.0, flicker=0.05),
                rim_fixed("elder", [0.54, 1.9, 2.4], color="#9fb8ff", i=0.7, reach=5.0, flicker=0.03),
                rim_actor("hero", color="#ffd9a8", i=1.0, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
            "bursts": [
                dust("@collapsing", [1.75, 1.2, -1.1], colors=GRAY, n=12, speed=2.0),
                dust("@mine", [1.7, 1.0, -1.35], colors=GRAY, n=12, speed=1.8),
            ],
        },
    )

    # 38 — "The whole town raised their lanterns and lit the way home."
    sb.add_shot(
        "38", set_name="mine-road-night", cut=True, subject="two:hero,mira", shot="wide", fov=48,
        figs={
            "nb1": {"at": [-0.75, 0.0, 5.34], "facing": -12, "look": [0.02, 1.40, 9.0]},
            "hero": {"at": [-0.29, 0.0, 5.08], "facing": 2, "look": [0.02, 1.40, 9.0]},
            "mira": {"at": [0.29, 0.0, 5.08], "facing": 2, "look": [0.02, 1.40, 9.0]},
            "elder": {"at": [0.80, 0.0, 5.32], "facing": 12, "look": [0.02, 1.40, 9.0]},
        },
        acts={
            "nb1": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": "@raised-10",
                 "joints": {"l_arm": [-0.7869, 0.6369, 0.427], "l_elbow": 0.0}},
                {"kind": "pose", "f": "@raised-8", "len": 9999,
                 "joints": {"l_arm": [-0.9328, 0.816, 0.3253], "l_elbow": -0.6541}},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": "@raised-10",
                 "joints": {"r_arm": [-1.1049, -0.507, -0.3455], "r_elbow": 0.4702}},
                {"kind": "pose", "f": "@raised-8", "len": 9999,
                 "joints": {"r_arm": [-0.7241, -0.6946, -0.1777], "r_elbow": -1.1746}},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": "@raised-10",
                 "joints": {"r_arm": [-0.7854, -0.6509, -0.4303], "r_elbow": 0.0}},
                {"kind": "pose", "f": "@raised-8", "len": 9999,
                 "joints": {"r_arm": [-1.6639, -0.8246, -0.3403], "r_elbow": 0.5789}},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.02, 1.82, 10.3], [0.02, 1.14, 5.15], 48.0,
                        [0.02, 1.81, 10.05], [0.02, 1.15, 5.15], 47.3),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_path([bkey(0, [-0.747, 0.272, 5.789]),
                              bkey("@raised-10", [-0.747, 0.272, 5.789]),
                              bkey("@raised-2", [-0.747, 0.55, 5.789], ease="inOut"),
                              bkey("end", [-0.747, 0.55, 5.789])], lit=True),
                flame_prop([bkey(0, [-0.747, 0.552, 6.009]),
                            bkey("@raised-10", [-0.747, 0.552, 6.009]),
                            bkey("@raised-2", [-0.747, 0.83, 6.009], ease="inOut"),
                            bkey("end", [-0.747, 0.83, 6.009])], scale=1.4),
                lantern_path([bkey(0, [-0.325, 0.25, 5.519]),
                              bkey("@raised-10", [-0.325, 0.25, 5.519]),
                              bkey("@raised-2", [-0.325, 0.55, 5.519], ease="inOut"),
                              bkey("end", [-0.325, 0.55, 5.519])], lit=True),
                flame_prop([bkey(0, [-0.325, 0.53, 5.739]),
                            bkey("@raised-10", [-0.325, 0.53, 5.739]),
                            bkey("@raised-2", [-0.325, 0.83, 5.739], ease="inOut"),
                            bkey("end", [-0.325, 0.83, 5.739])], scale=1.4),
                lantern_path([bkey(0, [0.806, 0.274, 5.771]),
                              bkey("@raised-10", [0.806, 0.274, 5.771]),
                              bkey("@raised-2", [0.806, 0.55, 5.771], ease="inOut"),
                              bkey("end", [0.806, 0.55, 5.771])], lit=True),
                flame_prop([bkey(0, [0.806, 0.554, 5.991]),
                            bkey("@raised-10", [0.806, 0.554, 5.991]),
                            bkey("@raised-2", [0.806, 0.83, 5.991], ease="inOut"),
                            bkey("end", [0.806, 0.83, 5.991])], scale=1.4),
                star_full([bkey(0, [0.28, 1.02, 5.38])]),
            ],
            "rims": [
                rim_fixed("nb1", [-0.76, 1.85, 6.6], color="#ffd9a8", i=1.1, reach=5.5, flicker=0.06,
                          keys=[[0, 0.75], ["@raised", 1.15], ["@lit", 1.25]]),
                rim_fixed("nb1", [-1.51, 1.9, 6.5], color="#9fb8ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("hero", [-0.25, 1.9, 6.6], color="#ffd9a8", i=1.15, reach=5.5, flicker=0.06,
                          keys=[[0, 0.75], ["@raised", 1.15], ["@lit", 1.25]]),
                rim_fixed("hero", [-1.0, 1.9, 6.5], color="#9fb8ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("mira", [0.35, 1.85, 6.6], color="#ffd9a8", i=1.15, reach=5.5, flicker=0.06,
                          keys=[[0, 0.75], ["@raised", 1.15], ["@lit", 1.25]]),
                rim_fixed("mira", [-0.4, 1.9, 6.5], color="#9fb8ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("elder", [0.84, 1.85, 6.6], color="#ffd9a8", i=1.1, reach=5.5, flicker=0.06,
                          keys=[[0, 0.75], ["@raised", 1.15], ["@lit", 1.25]]),
                rim_fixed("elder", [0.1, 1.9, 6.5], color="#9fb8ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("nb1", [-0.747, 1.05, 6.05], color="#ffc46a", i=0.85, reach=3.4, flicker=0.09,
                          keys=[[0, 0.35], ["@raised", 0.95], ["@lit", 1.1]]),
                rim_fixed("hero", [-0.325, 1.05, 5.95], color="#ffc46a", i=0.85, reach=3.4, flicker=0.09,
                          keys=[[0, 0.35], ["@raised", 0.95], ["@lit", 1.1]]),
                rim_fixed("elder", [0.806, 1.05, 6.0], color="#ffc46a", i=0.85, reach=3.4, flicker=0.09,
                          keys=[[0, 0.35], ["@raised", 0.95], ["@lit", 1.1]]),
                rim_actor("hero", color="#ffd9a8", i=0.85, flicker=0.06),
                rim_actor("mira", color="#ffd9a8", i=0.85, flicker=0.06),
            ],
            "bursts": [dust("@lit", [0.02, 1.45, 5.6], colors=WARM, n=14, speed=1.4)],
        },
    )

    # 39 — "In this town, a lantern only burns for the truth."
    sb.add_shot(
        "39", set_name="mine-road-night", cut=True, subject="two:hero,mira", shot="two_shot", fov=46,
        figs={
            "hero": {"at": [-0.06, 0.0, 3.0], "facing": 0, "look": [0.3, 1.35, 8.0]},
            "mira": {"at": [0.54, 0.0, 2.9], "facing": 0, "look": [0.3, 1.35, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [-0.60, 1.87, 3.28]},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.25, 1.68, 8.9], [0.34, 0.90, 2.9], 46,
                        [0.25, 1.64, 8.6], [0.34, 0.91, 2.9], 45.3),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([-0.60, 1.06, 3.28], lit=True),
                flame_prop([bkey(0, [-0.60, 1.34, 3.50])], scale=1.6),
                star_full([bkey(0, [0.54, 1.08, 3.12])]),
            ],
            "rims": [
                rim_fixed("hero", [-0.6, 1.95, 4.2], color="#ffd9a8", i=1.2, reach=5.5, flicker=0.07),
                rim_fixed("hero", [-1.5, 1.95, 4.2], color="#9fb8ff", i=0.8, reach=5.5, flicker=0.03),
                rim_fixed("mira", [0.55, 1.8, 4.2], color="#ffd9a8", i=1.15, reach=5.5, flicker=0.06),
                rim_fixed("mira", [-0.4, 1.9, 4.2], color="#9fb8ff", i=0.8, reach=5.5, flicker=0.03),
                rim_actor("hero", color="#ffd9a8", i=0.95, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
        },
    )

    # 40 — "My lantern stayed dark until I told the truth."
    sb.add_shot(
        "40", set_name="mine-road-night", cut=True, subject="two:hero,mira", shot="two_shot", fov=46,
        figs={
            "hero": {"at": [0.02, 0.0, 3.1], "facing": 0, "look": [0.3, 1.35, 8.0]},
            "mira": {"at": [0.52, 0.0, 3.02], "facing": 0, "look": [0.3, 1.35, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [-0.48, 1.87, 3.38]},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "reaction_closeup", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.20, 1.66, 8.0], [0.20, 0.88, 3.0], 46,
                        [0.20, 1.64, 7.75], [0.20, 0.88, 3.0], 45.2),
            "light": NIGHT_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_path([bkey(0, [-0.48, 1.06, 3.38], hidden=False),
                              bkey("@told+1", [-0.48, 1.06, 3.38], hidden=False),
                              bkey("@told+2", [-0.48, 1.06, 3.38], hidden=True),
                              bkey("end", [-0.48, 1.06, 3.38], hidden=True)], lit=False),
                lantern_path([bkey(0, [-0.48, 1.06, 3.38], hidden=True),
                              bkey("@told+1", [-0.48, 1.06, 3.38], hidden=True),
                              bkey("@told+2", [-0.48, 1.06, 3.38], hidden=False),
                              bkey("end", [-0.48, 1.06, 3.38], hidden=False)], lit=True),
                flame_prop([bkey(0, [-0.48, 1.34, 3.60], hidden=True),
                            bkey("@told+1", [-0.48, 1.34, 3.60], hidden=True),
                            bkey("@told+2", [-0.48, 1.34, 3.60], hidden=False),
                            bkey("@told+6", [-0.48, 1.37, 3.60]),
                            bkey("@told+11", [-0.48, 1.31, 3.60]),
                            bkey("end", [-0.48, 1.34, 3.60])], scale=1.6),
                star_full([bkey(0, [0.54, 1.08, 3.22])]),
            ],
            "rims": [
                rim_fixed("hero", [-0.46, 1.95, 4.2], color="#ffd9a8", i=1.3, reach=5.5, flicker=0.07,
                          keys=[[0, 0.12], ["@told+2", 1.35]]),
                rim_fixed("hero", [-1.4, 1.95, 4.2], color="#9fb8ff", i=0.8, reach=5.5, flicker=0.03),
                rim_fixed("mira", [0.55, 1.8, 4.2], color="#ffd9a8", i=1.15, reach=5.5, flicker=0.06,
                          keys=[[0, 0.7], ["@told+2", 1.15]]),
                rim_fixed("mira", [-0.35, 1.9, 4.2], color="#9fb8ff", i=0.8, reach=5.5, flicker=0.03),
                rim_actor("hero", color="#ffd9a8", i=0.95, flicker=0.07),
                rim_actor("mira", color="#ffd9a8", i=0.9, flicker=0.07),
            ],
            "bursts": [dust("@told+2", [-0.48, 1.6, 3.65], colors=WARM, n=12, speed=1.4)],
        },
    )
