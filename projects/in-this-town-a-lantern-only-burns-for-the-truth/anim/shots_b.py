from itt_helpers import *


def add(sb):
    # 21 — the elder raises her lit lantern: "Where is Mira?"
    elder21 = [-0.3, 0.0, 4.7]
    sb.add_shot(
        "21", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=52,
        figs={
            "elder": {"at": elder21, "facing": -65, "look": [1.25, 1.4, 5.1]},
            "hero": {"at": [1.25, 0.0, 5.1], "facing": 75, "look": [-0.3, 1.4, 4.7]},
        },
        acts={
            "elder": [
                {"kind": "lift", "f": "@raised-6", "len": 22},
                {"kind": "talk", "f": "@raised", "len": 9999},
                {"kind": "reach", "f": "@raised", "len": 30, "target": [-0.208, 1.7, 5.118]},
                {"kind": "expr", "f": "@raised", "expr": "worried"},
            ],
            "hero": [
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "shrug", "f": "@mira", "len": 20},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.54, 1.83, 10.46], [0.67, 1.14, 4.42], 52,
                        [0.54, 1.81, 10.24], [0.67, 1.16, 4.42], 51),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [-0.208, 0.62, 5.118], hidden=False),
                    bkey("@raised", [-0.208, 1.55, 5.118], ease="cubicOut", hidden=False),
                    bkey("end", [-0.208, 1.55, 5.118], hidden=False),
                ], lit=True),
                lantern_static([1.85, 0.02, 5.2], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [-0.3, 1.8, 6.1], color="#ffcf9a", i=1.0, reach=4.8, flicker=0.06,
                          keys=[[0, 0.35], ["@raised", 1.0]]),
                rim_fixed("hero", [1.25, 1.75, 6.4], color="#cfe0ff", i=0.9, reach=5.2, flicker=0.03),
            ],
        },
    )

    # 22 — hero points home and repeats the wind lie
    sb.add_shot(
        "22", set_name="square-night", cut=True, subject="two:hero,elder", shot="two_shot", fov=52,
        figs={
            "hero": {"at": [1.45, 0.0, 5.05], "facing": 100, "look": [0.0, 1.4, 4.7]},
            "elder": {"at": [0.0, 0.0, 4.7], "facing": -80, "look": [1.45, 1.4, 5.05]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "point", "f": 0, "len": 24, "target": [0.25, 1.45, 5.35]},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headShake", "f": "@wind", "len": 18},
            ],
            "elder": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "armsCrossed", "f": "@tore", "len": 9999},
                {"kind": "headShake", "f": "@wind+10", "len": 20},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,elder", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.72, 1.81, 10.21], [0.92, 1.1, 4.38], 52,
                        [0.72, 1.79, 9.99], [0.92, 1.12, 4.38], 51),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.9, 0.02, 5.12], lit=False),
                lantern_static([0.197, 1.0, 5.08], lit=True),
            ],
            "rims": [
                rim_fixed("hero", [1.35, 1.75, 6.2], color="#ffcf9a", i=0.85, reach=5.0, flicker=0.05),
                rim_fixed("elder", [0.05, 1.8, 6.0], color="#cfe0ff", i=0.75, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 23 — "My lantern stayed black beside me."
    sb.add_shot(
        "23", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=48,
        figs={"hero": {"at": [1.35, 0.0, 5.1], "facing": -25, "look": [1.95, 1.0, 5.2]}},
        acts={
            "hero": [
                {"kind": "reach", "f": "@stayed-8", "len": 24, "target": [1.9, 1.05, 5.2]},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@black-6", "len": 30},
                {"kind": "sigh", "f": "@black+8", "len": 24},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-7, az_b=7, el_a=4, el_b=3),
        raw={
            "cam": cam2([1.5, 1.89, 9.96], [1.62, 1.04, 5.16], 48,
                        [1.5, 1.87, 9.76], [1.62, 1.06, 5.16], 47),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.95, 0.02, 5.2], lit=False)],
            "rims": [
                rim_fixed("hero", [1.45, 1.7, 6.5], color="#cfe0ff", i=1.05, reach=5.0, flicker=0.03),
                rim_fixed("hero", [1.2, 1.6, 6.2], color="#ffcf9a", i=0.45, reach=4.5, flicker=0.04),
            ],
        },
    )

    # 24 — the elder points at the dead lantern: "That lantern knows what you did."
    sb.add_shot(
        "24", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=55,
        figs={
            "elder": {"at": [-0.3, 0.0, 4.65], "facing": -15, "look": [1.5, 1.4, 5.1]},
            "hero": {"at": [1.45, 0.0, 5.05], "facing": 15, "look": [0.5, 1.5, 5.8]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": "@said", "len": 9999},
                {"kind": "point", "f": "@lantern", "len": 30, "target": [1.85, 1.0, 5.15]},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "expr", "f": "@did", "expr": "angry"},
            ],
            "hero": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@knows", "len": 28},
                {"kind": "expr", "f": "@knows", "expr": "sad"},
                {"kind": "sigh", "f": "@did", "len": 22},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-9, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.05, 1.9, 10.5], [0.82, 1.12, 4.45], 55,
                        [1.05, 1.88, 10.3], [0.82, 1.14, 4.45], 55),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([-0.3, 0.0, 4.65], -15, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static([1.85, 0.02, 5.15], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [-0.25, 1.8, 6.0], color="#ffcf9a", i=0.9, reach=4.8, flicker=0.06),
                rim_fixed("hero", [1.45, 1.75, 6.3], color="#cfe0ff", i=0.95, reach=5.2, flicker=0.03),
            ],
        },
    )

    # 25 — public confession in the square
    square_group = [
        ("elder", [4.45, 0.0, 4.55], -22, 1.0),
        ("nb1", [5.05, 0.0, 3.7], -18, 0.95),
        ("nb2", [3.95, 0.0, 3.75], -24, 0.9),
        ("nbm", [7.0, 0.0, 4.35], 12, 0.9),
        ("nb3", [7.7, 0.0, 3.75], 20, 0.95),
        ("nb4", [7.45, 0.0, 5.35], 24, 1.0),
    ]
    sb.add_shot(
        "25", set_name="square-night", cut=True, subject="group:hero,elder,nb1,nbm", shot="wide", fov=56,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": [6.05, 1.5, 7.2]},
            **{fid: {"at": at, "facing": fc, "look": [6.0, 1.5, 7.2]} for fid, at, fc, _ in square_group},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "palms", "f": "@told", "len": 26},
                {"kind": "expr", "f": 2, "expr": "sad"},
                {"kind": "armsUp", "f": "@blamed", "len": 22},
                {"kind": "headDrop", "f": "@wind", "len": 26},
            ],
            "elder": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "nod", "f": "@told+8", "n": 2},
                {"kind": "armsCrossed", "f": "@blamed", "len": 9999},
            ],
            "nb1": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "lookUp", "f": "@told+6", "len": 20}],
            "nb2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headShake", "f": "@blamed", "len": 20}],
            "nbm": [{"kind": "wave", "f": "@told+10", "len": 18, "side": "r"}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "nb3": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@blamed+8", "len": 22}],
            "nb4": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "nod", "f": "@wind", "n": 2}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,elder,nb1,nbm", az_a=-10, az_b=8, el_a=7, el_b=4,
                       subj_b="two:hero,elder"),
        raw={
            "cam": cam2([6.06, 2.07, 13.83], [6.18, 1.25, 4.45], 56,
                        [6.06, 2.05, 13.61], [6.18, 1.27, 4.45], 55),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([4.45, 0.0, 4.55], -22, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static([6.45, 0.02, 5.05], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [6.0, 1.8, 6.8], color="#cfe0ff", i=1.15, reach=5.5, flicker=0.03),
                rim_fixed("hero", [5.9, 1.75, 6.2], color="#ffcf9a", i=0.75, reach=5.0, flicker=0.05),
                rim_fixed("crowd", [6.0, 2.0, 7.3], color="#cfe0ff", i=0.85, reach=8.0, flicker=0.03),
            ],
        },
    )

    # 26 — close on hero: "I lied to her," I said, and my voice cracked.
    sb.add_shot(
        "26", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=46,
        figs={"hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": [6.0, 1.5, 8.0]}},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@cracked-6", "len": 26},
                {"kind": "sniff", "f": "@cracked", "len": 22},
                {"kind": "wipeBrow", "f": "@cracked+10", "len": 24},
                {"kind": "sigh", "f": "@cracked+26", "len": 24},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=4, el_b=3),
        raw={
            "cam": cam2([6, 1.72, 9], [6.02, 0.95, 5.44], 46,
                        [6, 1.7, 8.74], [6.02, 0.97, 5.44], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 5.05], lit=False),
                lantern_static(hp([4.45, 0.0, 4.55], -22, y=1.0, fwd=0.26, right=0.34), lit=True),
            ],
            "rims": [
                rim_fixed("hero", [6.0, 1.7, 6.7], color="#ffcf9a", i=1.0, reach=4.8, flicker=0.05),
                rim_fixed("hero", [5.85, 1.75, 6.9], color="#cfe0ff", i=0.8, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 27 — "The whole square went still."
    square_all = [
        ("elder", [4.45, 0.0, 4.55], -22),
        ("nb1", [5.05, 0.0, 3.7], -18),
        ("nb2", [3.95, 0.0, 3.75], -24),
        ("nbm", [7.0, 0.0, 4.35], 12),
        ("nb3", [7.7, 0.0, 3.75], 20),
        ("nb4", [7.45, 0.0, 5.35], 24),
        ("nb5", [3.2, 0.0, 4.55], -22),
        ("nb6", [3.2, 0.0, 4.0], -20),
        ("nb7", [8.2, 0.0, 4.55], 24),
    ]
    sb.add_shot(
        "27", set_name="square-night", cut=True, subject="group:hero,elder,nb1", shot="wide", fov=58,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": [6.02, 1.5, 7.2]},
            **{fid: {"at": at, "facing": fc, "look": [5.95, 1.5, 7.2]} for fid, at, fc in square_all},
        },
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "sigh", "f": "@still", "len": 28},
                     {"kind": "armsCrossed", "f": "@went", "len": 9999}],
            "elder": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "armsCrossed", "f": "@went", "len": 9999}],
            "nb1": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": "@still", "len": 24}],
            "nb2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headShake", "f": "@went", "len": 22}],
            "nbm": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lookUp", "f": "@went+8", "len": 22}],
            "nb3": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "nod", "f": "@still", "n": 2}],
            "nb4": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "armsCrossed", "f": 0, "len": 9999}],
            "nb5": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lookUp", "f": "@went+4", "len": 20}],
            "nb6": [{"kind": "headShake", "f": "@went", "len": 20}, {"kind": "expr", "f": 0, "expr": "worried"}],
            "nb7": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "sigh", "f": "@still", "len": 22}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,elder,nb1", az_a=-8, az_b=6, el_a=8, el_b=5,
                       subj_b="two:hero,elder"),
        raw={
            "cam": cam2([5.8, 2.66, 16.68], [6.12, 1.3, 4.4], 58,
                        [5.8, 2.62, 16.34], [6.12, 1.32, 4.4], 57),
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static(hp([4.45, 0.0, 4.55], -22, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static([6.45, 0.02, 5.05], lit=False),
            ],
            "rims": [
                rim_fixed("crowd", [5.8, 2.2, 8.6], color="#cfe0ff", i=1.05, reach=9.5, flicker=0.03),
                rim_fixed("hero", [6.0, 1.8, 6.9], color="#ffcf9a", i=0.65, reach=5.2, flicker=0.04),
            ],
        },
    )

    # 28 — "I opened my fist, and the torn point lay on my palm."
    point28 = loff([6.0, 0.0, 5.05], 0, 0.44, 1.34, 0.36)
    sb.add_shot(
        "28", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=47,
        figs={"hero": {"at": [6.0, 0.0, 5.05], "facing": 0, "look": [6.18, 1.22, 5.45]}},
        acts={
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "expr", "f": "@torn", "expr": "sad"},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-5, az_b=5, el_a=4, el_b=3),
        raw={
            "cam": cam2([6.12, 1.39, 8.44], [6.22, 0.79, 5.51], 47,
                        [6.12, 1.37, 8.26], [6.22, 0.81, 5.51], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 5.1], lit=False),
                star_point_big(path=[
                    bkey(0, point28, hidden=True),
                    bkey("@opened", point28, ease="cubicOut", hidden=False),
                    bkey("end", point28, hidden=False),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [6.15, 1.55, 6.6], color="#ffe0b0", i=0.9, reach=4.6, flicker=0.04),
                rim_fixed("hero", [5.9, 1.6, 6.4], color="#cfe0ff", i=0.55, reach=4.8, flicker=0.03),
            ],
        },
    )

    # 29 — "Warm flame caught in the lantern again."
    point29 = loff([6.0, 0.0, 4.9], -10, 0.44, 1.34, 0.36)
    sb.add_shot(
        "29", set_name="square-night", cut=True, subject="hero", shot="three_quarter", fov=47,
        figs={"hero": {"at": [6.0, 0.0, 4.9], "facing": -10, "look": [6.45, 1.2, 5.4]}},
        acts={
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@caught+4", "expr": "happy"},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([6.2, 1.46, 8.25], [6.22, 0.82, 5.43], 47,
                        [6.2, 1.44, 8.07], [6.22, 0.84, 5.43], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, [6.48, 0.02, 5.1], hidden=False),
                              bkey("@caught", [6.48, 0.02, 5.1], hidden=True),
                              bkey("end", [6.48, 0.02, 5.1], hidden=True)], lit=False),
                lantern_path([bkey(0, [6.48, 0.02, 5.1], hidden=True),
                              bkey("@caught", [6.48, 0.02, 5.1], hidden=False),
                              bkey("end", [6.48, 0.02, 5.1], hidden=False)], lit=True),
                star_point_big(path=[
                    bkey(0, point29, hidden=False),
                    bkey("@caught", point29, ease="cubicOut", hidden=False),
                    bkey("end", point29, hidden=False),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [6.45, 1.35, 5.85], color="#ffd9a0", i=1.25, reach=4.8, flicker=0.08,
                          keys=[[0, 0.12], ["@caught", 1.0]]),
                rim_fixed("hero", [5.95, 1.7, 6.6], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
            ],
            "bursts": [dust("@caught", [6.48, 0.5, 5.1], colors=WARM, n=8, speed=1.4)],
        },
    )

    # 30 — "Light spilled over the torn paper point."
    point30 = loff([6.0, 0.0, 4.9], 0, 0.44, 1.34, 0.36)
    sb.add_shot(
        "30", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=43,
        figs={"hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": [6.2, 1.25, 5.3]}},
        acts={
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@spilled", "n": 2},
                {"kind": "expr", "f": "@spilled", "expr": "happy"},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=4, el_b=3),
        raw={
            "cam": cam2([4.69, 1.29, 8.4], [6.13, 0.82, 5.54], 43,
                        [5.07, 1.33, 8.25], [6.13, 0.8, 5.49], 43),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.48, 0.02, 5.12], lit=True),
                star_point_big(path=[bkey(0, point30, hidden=False), bkey("end", point30, hidden=False)]),
            ],
            "rims": [
                rim_fixed("hero", [6.42, 1.3, 5.8], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.07),
                rim_fixed("hero", [5.95, 1.65, 6.6], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
            ],
            "bursts": [dust("@spilled", [6.45, 0.5, 5.12], colors=WARM, n=8, speed=1.2)],
        },
    )

    # 31 — the elder nods toward the mine road: "Go."
    point31a = loff([6.05, 0.0, 4.95], 85, 0.44, 1.34, 0.36)
    point31b = loff([6.65, 0.0, 5.0], -88, 0.44, 1.34, 0.36)
    sb.add_shot(
        "31", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=50,
        figs={
            "elder": {"at": [5.15, 0.0, 4.7], "facing": -77, "look": [6.05, 1.4, 4.95]},
            "hero": {
                "at": [6.05, 0.0, 4.95], "facing": 85, "look": [5.15, 1.4, 4.7],
                "keys": [{"f": 0, "at": [6.05, 0.0, 4.95], "facing": 85, "look": [5.15, 1.4, 4.7]},
                         {"f": "@go-2", "at": [6.05, 0.0, 4.95], "facing": 85, "look": [5.15, 1.4, 4.7]},
                         {"f": "@go+2", "at": [6.05, 0.0, 4.95], "facing": -88, "look": [8.0, 1.4, 5.0]},
                         {"f": "end", "at": [6.65, 0.0, 5.0], "facing": -88, "look": [8.2, 1.4, 5.0]}]},
        },
        acts={
            "elder": [
                {"kind": "nod", "f": "@nodded", "n": 2},
                {"kind": "talk", "f": "@go-4", "len": 9999},
                {"kind": "point", "f": "@toward", "len": 30, "target": [6.7, 1.4, 5.0]},
                {"kind": "expr", "f": "@nodded", "expr": "neutral"},
            ],
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@go", "expr": "neutral"},
                {"kind": "nod", "f": "@go", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([5.6, 1.83, 10.5], [6.09, 1.1, 4.69], 50.1,
                        [5.6, 1.81, 10.27], [6.09, 1.12, 4.69], 49.1),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([5.15, 0.0, 4.7], -77, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_path([
                    bkey(0, hp([6.05, 0.0, 4.95], 85, y=0.85, fwd=0.28, right=0.34), hidden=False),
                    bkey("@go", hp([6.05, 0.0, 4.95], 85, y=0.85, fwd=0.28, right=0.34), hidden=False),
                    bkey("@go+2", hp([6.05, 0.0, 4.95], -88, y=0.85, fwd=0.28, right=0.34), hidden=False),
                    bkey("end", hp([6.65, 0.0, 5.0], -88, y=0.85, fwd=0.28, right=0.34), hidden=False),
                ], lit=True),
                star_point_big(path=[
                    bkey(0, point31a, hidden=False),
                    bkey("@go", point31a, hidden=False),
                    bkey("@go+2", point31b, hidden=True),
                    bkey("end", point31b, hidden=True),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [6.05, 1.7, 6.3], color="#ffcf9a", i=1.0, reach=4.8, flicker=0.06),
                rim_fixed("hero", [5.8, 1.75, 6.4], color="#cfe0ff", i=0.7, reach=5.0, flicker=0.03),
                rim_fixed("elder", [5.1, 1.8, 6.1], color="#ffcf9a", i=0.75, reach=4.6, flicker=0.05),
            ],
        },
    )

    # 32 — the tunnel collapses; hero runs in with the lit lantern
    hero32 = [[0.55, 0.0, 2.2], [0.55, 0.0, 0.2], [0.55, 0.0, -1.5]]
    sb.add_shot(
        "32", set_name="mine-tunnel", cut=True, subject="hero", shot="three_quarter", fov=53,
        figs={
            "hero": {
                "at": hero32[0], "facing": 180, "look": [0.6, 1.5, -5.7],
                "keys": [{"f": 0, "at": hero32[0], "facing": 180},
                         {"f": "@collapse", "at": hero32[1], "facing": 180},
                         {"f": "end", "at": hero32[2], "facing": 180}],
            },
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "armsUp", "f": "@collapse", "len": 24},
                {"kind": "expr", "f": "@collapse", "expr": "shock"},
                {"kind": "reach", "f": "@ran-6", "len": 9999, "target": [0.9, 1.75, -1.2]},
                {"kind": "expr", "f": "@bright", "expr": "worried"},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.72, 1.58, -5.16], [0.62, 0.65, -0.6], 53,
                        [0.7, 1.56, -4.96], [0.62, 0.67, -0.6], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [0.89, 1.42, 2.02], hidden=False),
                    bkey("@collapse", [0.89, 1.42, 0.02], ease="linear", hidden=False),
                    bkey("end", [0.89, 1.42, -1.68], hidden=False),
                ], lit=True),
                rock_prop([bkey(0, [-0.45, 3.4, 0.6], hidden=False),
                           bkey("@collapse", [-0.45, 1.9, 0.6], ease="linear", hidden=False),
                           bkey("end", [-0.45, 0.15, 0.6], ease="expoIn", hidden=False)], variant=0, scale=1.4),
                rock_prop([bkey(0, [1.65, 3.5, -0.4], hidden=False),
                           bkey("@collapse", [1.65, 2.1, -0.4], ease="linear", hidden=False),
                           bkey("end", [1.65, 0.15, -0.4], ease="expoIn", hidden=False)], variant=1, scale=1.4),
                rock_prop([bkey(0, [1.5, 3.6, -2.6], hidden=False),
                           bkey("@collapse", [1.5, 2.2, -2.6], ease="linear", hidden=False),
                           bkey("end", [1.5, 0.15, -2.6], ease="expoIn", hidden=False)], variant=2, scale=1.4),
                rock_prop([bkey(0, [1.55, 3.2, -4.6], hidden=False),
                           bkey("@bright", [1.55, 2.0, -4.6], ease="linear", hidden=False),
                           bkey("end", [1.55, 0.15, -4.6], ease="expoIn", hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [-0.75, 0.1, -3.3], hidden=False), bkey("end", [-0.75, 0.1, -3.3], hidden=False)], variant=1, scale=1.2),
                rock_prop([bkey(0, [1.75, 0.1, -5.0], hidden=False), bkey("end", [1.75, 0.1, -5.0], hidden=False)], variant=2, scale=1.2),
            ],
            "rims": [
                rim_actor("hero", color="#ffd9a0", i=1.45, back=1.05, up=1.7, reach=5.5, flicker=0.07),
                rim_actor("hero", color="#cfe0ff", i=0.85, back=1.2, up=1.85, reach=5.5, flicker=0.03),
            ],
            "bursts": [
                dust("@collapse", [-0.4, 2.3, 0.5], colors=("#a0a0a0", "#7a7a7a", "#c4c4c4"), n=10, speed=2.0),
                dust("@collapse", [1.6, 2.3, -0.4], colors=("#a0a0a0", "#7a7a7a", "#b0b0b0"), n=10, speed=2.0),
                dust("@bright", [1.5, 2.3, -2.4], colors=GRAY, n=9, speed=2.0),
            ],
        },
    )

    # 33 — hero finds Mira trapped behind falling rock holding her torn star
    hero33 = [1.05, 0.0, -2.35]
    mira33 = [2.85, 0.0, -3.55]
    sb.add_shot(
        "33", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=60,
        figs={
            "mira": {"at": mira33, "facing": 15, "look": [1.1, 1.1, -2.4]},
            "hero": {"at": hero33, "facing": -95, "look": [2.7, 1.0, -3.3]},
        },
        acts={
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@trapped", "len": 28},
                {"kind": "sniff", "f": "@holding", "len": 24},
            ],
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@found+6", "len": 26, "target": [2.2, 1.15, -2.2]},
                {"kind": "expr", "f": "@mira", "expr": "shock"},
                {"kind": "lean", "f": "@falling", "len": 26},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([1.32, 1.76, 2.06], [1.95, 1.05, -3.06], 60,
                        [1.32, 1.73, 1.81], [1.95, 1.07, -3.06], 59),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp(hero33, -95, y=0.80, fwd=0.28, right=0.32), lit=True),
                star_torn(at=[2.72, 0.64, -3.28]),
                rock_prop([bkey(0, [3.55, 0.2, -3.95], hidden=False), bkey("end", [3.55, 0.2, -3.95], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [2.15, 0.1, -4.45], hidden=False), bkey("end", [2.15, 0.1, -4.45], hidden=False)], variant=1, scale=1.2),
                rock_prop([bkey(0, [3.5, 0.95, -5.1], hidden=False), bkey("end", [3.5, 0.95, -5.1], hidden=False)], variant=2, scale=1.2),
                rock_prop([
                    bkey(0, [2.3, 3.2, -4.0], hidden=False),
                    bkey("@falling", [2.3, 1.9, -4.0], ease="linear", hidden=False),
                    bkey("end", [2.25, 0.25, -4.0], ease="expoIn", hidden=False),
                ], variant=0, tags=["rock", "rockfall", "falling-rock"], scale=1.4),
                rock_prop([bkey(0, [-1.7, 0.1, -4.9], hidden=False), bkey("end", [-1.7, 0.1, -4.9], hidden=False)], variant=1, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [1.15, 1.6, -1.0], color="#ffd9a0", i=1.15, reach=5.0, flicker=0.06),
                rim_actor("hero", color="#cfe0ff", i=0.8, back=1.2, up=1.85, reach=5.2, flicker=0.03),
                rim_fixed("mira", [2.3, 1.55, -2.2], color="#ffcf9a", i=1.1, reach=4.8, flicker=0.05),
                rim_fixed("mira", [2.6, 1.8, -1.9], color="#cfe0ff", i=0.55, reach=4.5, flicker=0.03),
            ],
            "bursts": [
                dust("@falling", [2.3, 2.0, -4.0], colors=GRAY, n=8, speed=1.6),
                dust("@rock", [2.2, 1.6, -3.9], colors=("#a0a0a0", "#8a847b"), n=6, speed=1.2),
            ],
        },
    )

    # 34 — hero kneels and ties the paper point back on
    hero34 = [2.25, 0.0, -3.35]
    mira34 = [3.15, 0.0, -3.55]
    sb.add_shot(
        "34", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "mira": {"at": mira34, "facing": 15, "look": [2.6, 0.8, -3.15]},
            "hero": {"at": hero34, "facing": -30, "look": [2.85, 1.15, -2.8]},
        },
        acts={
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sniff", "f": "@knelt", "len": 24},
                {"kind": "lookUp", "f": "@tied", "len": 26},
                {"kind": "expr", "f": "@tied+6", "expr": "worried"},
            ],
            "hero": [
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@tied-8", "len": 20, "target": [2.70, 0.46, -3.06]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@paper", "len": 22},
                {"kind": "expr", "f": "@tied+6", "expr": "sad"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.31, 1.58, 1.51], [2.65, 0.99, -3.35], 48,
                        [1.34, 1.54, 1.27], [2.65, 1.01, -3.35], 47),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.95, 0.02, -2.85], lit=True),
                star_full(path=[bkey(0, [2.72, 0.68, -3.12], hidden=True),
                                bkey("@tied", [2.72, 0.68, -3.12], hidden=False),
                                bkey("end", [2.72, 0.68, -3.12], hidden=False)]),
                star_torn(path=[bkey(0, [2.72, 0.68, -3.12], hidden=False),
                                bkey("@tied", [2.72, 0.68, -3.12], hidden=True),
                                bkey("end", [2.72, 0.68, -3.12], hidden=True)]),
                star_point(path=[
                    bkey(0, [2.42, 0.58, -2.99], hidden=False),
                    bkey("@tied-4", [2.64, 0.47, -3.08], ease="inOut", hidden=False),
                    bkey("@tied", [2.72, 0.392, -3.12], ease="cubicOut", hidden=False),
                    bkey("@tied+2", [2.72, 0.392, -3.12], hidden=True),
                    bkey("end", [2.72, 0.392, -3.12], hidden=True),
                ]),
                rock_prop([bkey(0, [3.9, 0.2, -4.0], hidden=False), bkey("end", [3.9, 0.2, -4.0], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [1.3, 0.1, -4.6], hidden=False), bkey("end", [1.3, 0.1, -4.6], hidden=False)], variant=1, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [1.95, 1.3, -2.1], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("hero", [2.25, 1.5, -1.8], color="#cfe0ff", i=0.7, reach=4.8, flicker=0.03),
                rim_fixed("mira", [2.75, 1.4, -2.25], color="#ffcf9a", i=1.15, reach=4.6, flicker=0.05),
                rim_fixed("mira", [3.05, 1.55, -2.1], color="#cfe0ff", i=0.55, reach=4.4, flicker=0.03),
            ],
            "bursts": [dust("@tied", [2.65, 1.0, -3.1], colors=WARM, n=6, speed=0.8)],
        },
    )

    # 35 — "I'm sorry," I said. Mira smiled through tears and hugged me.
    sb.add_shot(
        "35", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "mira": {"at": [3.05, 0.0, -3.55], "facing": 60, "look": [2.5, 1.0, -3.35]},
            "hero": {"at": [2.5, 0.0, -3.35], "facing": -60, "look": [3.05, 1.0, -3.55]},
        },
        acts={
            "hero": [
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "talk", "f": 0, "len": "@smiled"},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@smiled", "expr": "happy"},
                {"kind": "lean", "f": "@hugged", "len": 42},
                {"kind": "reach", "f": "@hugged", "len": 42, "target": [2.82, 0.95, -3.45]},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "sniff", "f": 0, "len": 30},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@smiled", "expr": "happy_tears"},
                {"kind": "lean", "f": "@hugged", "len": 42},
                {"kind": "lift", "f": "@hugged", "len": 42},
                {"kind": "nod", "f": "@smiled", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "reaction_closeup", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.87, 1.36, -0.06], [2.78, 0.73, -3.1], 48,
                        [1.87, 1.35, -0.23], [2.78, 0.75, -3.1], 47),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([2.1, 0.02, -2.9], lit=True),
                star_full(at=[2.72, 0.68, -3.12]),
                rock_prop([bkey(0, [3.9, 0.2, -4.0], hidden=False), bkey("end", [3.9, 0.2, -4.0], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [1.3, 0.1, -4.6], hidden=False), bkey("end", [1.3, 0.1, -4.6], hidden=False)], variant=1, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [2.05, 1.3, -2.2], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("hero", [2.3, 1.5, -1.9], color="#cfe0ff", i=0.7, reach=4.8, flicker=0.03),
                rim_fixed("mira", [2.75, 1.4, -2.3], color="#ffcf9a", i=1.15, reach=4.6, flicker=0.05),
                rim_fixed("mira", [3.0, 1.55, -2.1], color="#cfe0ff", i=0.55, reach=4.4, flicker=0.03),
            ],
        },
    )

    # 36 — hero lifts the lantern high and carries Mira out through falling rocks
    hero36 = [[1.2, 0.0, -2.8], [1.2, 0.0, -1.2], [1.2, 0.0, -0.2]]
    mira36 = [[1.58, 0.0, -2.72], [1.58, 0.56, -1.12], [1.58, 0.56, -0.12]]
    carry_joints = {"r_arm": [-2.82, 0.5, -0.1], "r_elbow": -0.25,
                    "l_arm": [0.6977, -0.7188, 0], "l_elbow": -1.5966}
    sb.add_shot(
        "36", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=62,
        figs={
            "hero": {
                "at": hero36[0], "facing": 0, "look": [1.38, 1.5, 2.7],
                "keys": [{"f": 0, "at": hero36[0], "facing": 0},
                         {"f": "@carried", "at": hero36[1], "facing": 0},
                         {"f": "end", "at": hero36[2], "facing": 0}],
            },
            "mira": {
                "at": mira36[0], "facing": 0, "look": [1.38, 1.45, 2.7],
                "keys": [{"f": 0, "at": mira36[0], "facing": 0},
                         {"f": "@carried", "at": mira36[1], "facing": 0},
                         {"f": "end", "at": mira36[2], "facing": 0}],
            },
        },
        acts={
            "hero": [
                {"kind": "pose", "f": 0, "len": 9999, "joints": carry_joints},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@carried", "expr": "happy"},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@carried", "expr": "happy"},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.42, 1.66, 3.25], [1.35, 0.96, -0.54], 62,
                        [1.42, 1.64, 3.09], [1.35, 0.98, -0.54], 62),
            "tags": ["_scene", "airborne:mira@0-end"],
            "blockProps": [
                lantern_path([
                    bkey(0, [0.78, 1.42, -2.62], hidden=False),
                    bkey("@carried", [0.78, 1.42, -1.02], ease="inOut", hidden=False),
                    bkey("end", [0.78, 1.42, -0.02], hidden=False),
                ], lit=True),
                star_full(path=[
                    bkey(0, [1.72, 0.3, -2.5], hidden=False),
                    bkey("@carried", [1.72, 0.86, -0.9], ease="inOut", hidden=False),
                    bkey("end", [1.72, 0.86, 0.1], hidden=False),
                ]),
                rock_prop([
                    bkey(0, [-0.15, 3.4, -1.6], hidden=False),
                    bkey("@carried", [-0.15, 2.0, -1.6], ease="linear", hidden=False),
                    bkey("end", [-0.15, 0.15, -1.6], ease="expoIn", hidden=False),
                ], variant=0, scale=1.3),
                rock_prop([
                    bkey(0, [2.55, 3.5, -0.6], hidden=False),
                    bkey("@falling", [2.55, 2.3, -0.6], ease="linear", hidden=False),
                    bkey("end", [2.55, 0.15, -0.6], ease="expoIn", hidden=False),
                ], variant=1, scale=1.3),
                rock_prop([
                    bkey(0, [2.4, 3.2, -2.6], hidden=False),
                    bkey("@carried", [2.4, 2.1, -2.6], ease="linear", hidden=False),
                    bkey("end", [2.4, 0.15, -2.6], ease="expoIn", hidden=False),
                ], variant=2, scale=1.2),
                rock_prop([bkey(0, [2.1, 0.1, -3.6], hidden=False), bkey("end", [2.1, 0.1, -3.6], hidden=False)], variant=0, scale=1.2),
                rock_prop([bkey(0, [-0.05, 0.1, -3.2], hidden=False), bkey("end", [-0.05, 0.1, -3.2], hidden=False)], variant=1, scale=1.2),
            ],
            "rims": [
                rim_actor("hero", color="#ffd9a0", i=1.4, back=1.05, up=1.7, reach=5.5, flicker=0.07),
                rim_actor("hero", color="#cfe0ff", i=0.8, back=1.2, up=1.85, reach=5.5, flicker=0.03),
                rim_actor("mira", color="#ffd9a0", i=1.25, back=1.05, up=1.65, reach=5.5, flicker=0.06),
                rim_actor("mira", color="#cfe0ff", i=0.7, back=1.2, up=1.85, reach=5.5, flicker=0.03),
            ],
            "bursts": [
                dust("@carried", [-0.1, 2.2, -1.6], colors=GRAY, n=9, speed=1.8),
                dust("@falling", [2.5, 2.4, -0.6], colors=("#a0a0a0", "#8a847b"), n=9, speed=1.8),
                dust("@rocks", [2.2, 2.0, -2.8], colors=GRAY, n=7, speed=1.5),
            ],
        },
    )

    # 37 — Dad and the neighbors see hero carry Mira out of the collapsing mine
    hero37 = [0.45, 0.0, 0.65]
    mira37 = loff(hero37, -8, 0.42, 0.58, 0.12)
    star37 = loff(hero37, -8, 0.50, 0.86, 0.35)
    lantern37 = loff(hero37, -8, -0.42, 1.42, 0.12)
    sb.add_shot(
        "37", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad", shot="wide", fov=56,
        figs={
            "hero": {"at": hero37, "facing": -8, "look": [0.45, 1.5, 8.3]},
            "mira": {"at": mira37, "facing": -8, "look": [0.45, 1.45, 8.3]},
            "dad": {"at": [-1.35, 0.0, 0.25], "facing": -20, "look": [0.45, 1.35, 0.65]},
            "elder": {"at": [2.15, 0.0, 0.25], "facing": 18, "look": [0.45, 1.35, 0.65]},
            "nb1": {"at": [-0.62, 0.0, 0.85], "facing": -14, "look": [0.45, 1.4, 0.8]},
            "nb2": {"at": [1.65, 0.0, 0.55], "facing": 20, "look": [0.45, 1.4, 0.8]},
        },
        acts={
            "hero": [
                {"kind": "pose", "f": 0, "len": 9999, "joints": carry_joints},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@saw", "expr": "happy"},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@out", "expr": "happy"},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
            "dad": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lean", "f": "@saw", "len": 26},
                {"kind": "expr", "f": "@saw", "expr": "shock"},
                {"kind": "armsUp", "f": "@carry", "len": 24},
            ],
            "elder": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "nod", "f": "@saw", "n": 2},
                {"kind": "lift", "f": "@out", "len": 22},
            ],
            "nb1": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lookUp", "f": "@saw+6", "len": 22}],
            "nb2": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "wave", "f": "@out", "len": 20, "side": "r"}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad", az_a=-10, az_b=8, el_a=7, el_b=4,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.46, 2.07, 9.54], [0.7, 1.2, 0.58], 56,
                        [0.47, 2.05, 9.3], [0.7, 1.2, 0.58], 55),
            "tags": ["_scene", "airborne:mira@0-end"],
            "blockProps": [
                lantern_static(lantern37, lit=True),
                lantern_static(hp([2.15, 0.0, 0.25], 18, y=0.95, fwd=0.26, right=0.34), lit=True),
                star_full(at=star37),
                rock_prop([bkey(0, [-2.05, 0.15, -1.5], hidden=False), bkey("end", [-2.05, 0.15, -1.5], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [3.05, 0.15, -1.35], hidden=False), bkey("end", [3.05, 0.15, -1.35], hidden=False)], variant=1, scale=1.3),
                rock_prop([bkey(0, [3.1, 0.7, -1.7], hidden=False), bkey("end", [3.1, 0.7, -1.7], hidden=False)], variant=2, scale=1.2),
                rock_prop([
                    bkey(0, [2.4, 3.2, -1.0], hidden=False),
                    bkey("@collapsing", [2.4, 2.0, -1.0], ease="linear", hidden=False),
                    bkey("end", [2.4, 0.2, -1.0], ease="expoIn", hidden=False),
                ], variant=0, scale=1.4),
            ],
            "rims": [
                rim_fixed("hero", [0.45, 1.65, 1.6], color="#ffd9a0", i=1.15, reach=5.5, flicker=0.07),
                rim_fixed("hero", [0.4, 1.75, 2.0], color="#cfe0ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("mira", [1.05, 1.55, 1.7], color="#ffd9a0", i=1.05, reach=5.2, flicker=0.06),
                rim_fixed("crowd", [0.3, 2.0, 4.6], color="#cfe0ff", i=1.0, reach=9.0, flicker=0.03),
                rim_fixed("crowd", [-0.5, 1.8, 3.4], color="#ffcf9a", i=0.7, reach=7.0, flicker=0.05),
            ],
            "bursts": [
                dust("@collapsing", [2.4, 2.1, -1.2], colors=GRAY, n=10, speed=1.8),
                dust("@mine", [1.5, 2.6, -2.0], colors=("#8c8c8c", "#6f6d68"), n=9, speed=1.6),
            ],
        },
    )

    # 38 — the whole town raises their lanterns and lights the way home
    town38 = [
        ("dad", [-1.5, 0.0, 0.8], -14),
        ("elder", [2.55, 0.0, 0.75], 14),
        ("nb1", [-2.35, 0.0, 1.25], -18),
        ("nb2", [3.35, 0.0, 1.15], 20),
        ("nb3", [-0.55, 0.0, 2.3], -6),
        ("nb4", [2.15, 0.0, 1.6], 10),
        ("nb5", [-2.72, 0.0, 1.95], -24),
        ("nb6", [-2.0, 0.0, 2.4], -16),
        ("nb7", [3.02, 0.0, 2.1], 24),
    ]
    sb.add_shot(
        "38", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad", shot="wide", fov=62,
        figs={
            "hero": {"at": [0.4, 0.0, -0.2], "facing": -4, "look": [0.5, 1.5, 8.0]},
            "mira": {"at": [1.15, 0.0, -0.25], "facing": 5, "look": [0.6, 1.5, 8.0]},
            **{fid: {"at": at, "facing": fc, "look": [0.5, 1.5, 8.0]} for fid, at, fc in town38},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "lift", "f": "@raised", "len": 26},
                {"kind": "reach", "f": "@raised-4", "len": 9999, "target": [0.01, 1.62, 0.04]},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@home", "n": 2},
            ],
            "mira": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
            "dad": [{"kind": "lift", "f": "@raised", "len": 24}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "elder": [{"kind": "lift", "f": "@raised", "len": 24}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb1": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb2": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb3": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb4": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb5": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb6": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
            "nb7": [{"kind": "lift", "f": "@raised", "len": 22}, {"kind": "expr", "f": "@raised", "expr": "happy"}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad", az_a=-8, az_b=8, el_a=8, el_b=4,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.5, 3.06, 15.33], [0.62, 1.39, 1.2], 62.1,
                        [0.5, 2.99, 14.92], [0.62, 1.41, 1.2], 61.1),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, hp([0.4, 0.0, -0.2], -4, y=0.62, fwd=0.26, right=0.38), hidden=False),
                              bkey("@raised", hp([0.4, 0.0, -0.2], -4, y=1.55, fwd=0.26, right=0.38), ease="cubicOut", hidden=False),
                              bkey("end", hp([0.4, 0.0, -0.2], -4, y=1.55, fwd=0.26, right=0.38), hidden=False)], lit=True),
                star_full(at=[1.1, 1.02, 0.03]),
            ] + [
                lantern_path([bkey(0, hp(at, fc, y=0.62, fwd=0.26, right=0.34), hidden=False),
                              bkey("@raised", hp(at, fc, y=1.2, fwd=0.26, right=0.34), ease="cubicOut", hidden=False),
                              bkey("end", hp(at, fc, y=1.2, fwd=0.26, right=0.34), hidden=False)], lit=True)
                for fid, at, fc in town38
            ],
            "rims": [
                rim_fixed("hero", [0.45, 1.7, 1.8], color="#ffd9a0", i=1.15, reach=5.5, flicker=0.07),
                rim_fixed("hero", [0.4, 1.75, 2.2], color="#cfe0ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("mira", [1.1, 1.6, 1.9], color="#ffd9a0", i=1.05, reach=5.4, flicker=0.06),
                rim_fixed("crowd", [0.5, 2.2, 5.0], color="#cfe0ff", i=1.0, reach=10.0, flicker=0.03),
                rim_fixed("crowd", [0.0, 2.0, 3.6], color="#ffcf9a", i=0.75, reach=8.0, flicker=0.05),
            ],
            "bursts": [dust("@raised", [0.5, 1.9, 1.2], colors=WARM, n=10, speed=1.0)],
        },
    )

    # 39 — "In this town, a lantern only burns for the truth."
    sb.add_shot(
        "39", set_name="mine-road-night", cut=True, subject="group:hero,mira,elder", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [0.65, 0.0, 1.55], "facing": -4, "look": [1.05, 1.55, 9.0]},
            "mira": {"at": [1.55, 0.0, 1.55], "facing": 5, "look": [1.1, 1.5, 9.0]},
            "elder": {"at": [2.1, 0.0, 1.85], "facing": 15, "look": [1.05, 1.5, 8.8]},
            "dad": {"at": [-1.15, 0.0, 1.85], "facing": -14, "look": [1.0, 1.5, 8.8]},
            "nb1": {"at": [-2.05, 0.0, 2.2], "facing": -20, "look": [1.0, 1.5, 8.8]},
            "nb2": {"at": [3.3, 0.0, 2.15], "facing": 20, "look": [1.1, 1.5, 8.8]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@lantern", "len": 30, "target": [0.3, 1.2, 1.9]},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 3},
            ],
            "mira": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
            ],
            "elder": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "dad": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "nb1": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "nb2": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        sub_shots=subs("two_shot", "wide", "group:hero,mira,elder", az_a=-7, az_b=7, el_a=4, el_b=3,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.93, 1.64, 8.63], [1.37, 1.32, 3.07], 48,
                        [0.97, 1.63, 8.13], [1.37, 1.34, 3.07], 44),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([0.65, 0.0, 1.55], -4, y=0.85, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([1.55, 0.0, 1.55], 5, y=0.82, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([2.1, 0.0, 1.85], 15, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-1.15, 0.0, 1.85], -14, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-2.05, 0.0, 2.2], -20, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([3.3, 0.0, 2.15], 20, y=1.0, fwd=0.26, right=0.34), lit=True),
                star_full(at=[1.52, 1.06, 1.82]),
            ],
            "rims": [
                rim_fixed("hero", [0.7, 1.65, 2.9], color="#ffd9a0", i=1.1, reach=4.8, flicker=0.07),
                rim_fixed("hero", [0.75, 1.7, 3.3], color="#cfe0ff", i=0.7, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.55, 1.6, 3.0], color="#ffd9a0", i=1.05, reach=4.8, flicker=0.06),
                rim_fixed("mira", [1.6, 1.65, 3.4], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
                rim_fixed("crowd", [1.0, 1.85, 4.2], color="#cfe0ff", i=0.9, reach=7.5, flicker=0.03),
            ],
        },
    )

    # 40 — "My lantern stayed dark until I told the truth." (no Dad; hero lantern lit from f0)
    sb.add_shot(
        "40", set_name="mine-road-night", cut=True, subject="group:hero,mira,elder", shot="wide", fov=50,
        figs={
            "hero": {"at": [0.75, 0.0, 1.3], "facing": -3, "look": [1.05, 1.55, 8.9]},
            "mira": {"at": [1.65, 0.0, 1.3], "facing": 5, "look": [1.1, 1.5, 8.9]},
            "elder": {"at": [2.45, 0.0, 1.75], "facing": 15, "look": [1.05, 1.5, 8.7]},
            "nb1": {"at": [-0.6, 0.0, 1.5], "facing": -12, "look": [1.0, 1.5, 8.7]},
            "nb2": {"at": [2.6, 0.0, 0.9], "facing": 20, "look": [1.1, 1.5, 8.7]},
            "nb3": {"at": [-1.8, 0.0, 1.95], "facing": -20, "look": [1.0, 1.5, 8.7]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": "@told-4", "len": 9999},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
                {"kind": "reach", "f": "@truth", "len": 26, "target": [0.4, 1.15, 1.7]},
            ],
            "mira": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
            ],
            "elder": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "nb1": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "nb2": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "nb3": [{"kind": "nod", "f": "@truth", "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,mira,elder", az_a=-7, az_b=7, el_a=4, el_b=3,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([1.05, 1.9, 11.29], [1.17, 1.36, 2.6], 50.1,
                        [1.05, 1.87, 11.03], [1.17, 1.38, 2.6], 49.1),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([0.75, 0.0, 1.3], -3, y=0.85, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([1.65, 0.0, 1.3], 5, y=0.82, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([2.45, 0.0, 1.75], 15, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-0.6, 0.0, 1.5], -12, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([3.4, 0.0, 1.95], 20, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-1.8, 0.0, 1.95], -20, y=1.0, fwd=0.26, right=0.34), lit=True),
                star_full(at=[1.62, 1.06, 1.6]),
            ],
            "rims": [
                rim_fixed("hero", [0.8, 1.65, 2.6], color="#ffd9a0", i=1.1, reach=4.8, flicker=0.07),
                rim_fixed("hero", [0.85, 1.7, 3.0], color="#cfe0ff", i=0.7, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.65, 1.6, 2.7], color="#ffd9a0", i=1.05, reach=4.8, flicker=0.06),
                rim_fixed("mira", [1.7, 1.65, 3.1], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
                rim_fixed("crowd", [1.05, 1.85, 4.0], color="#cfe0ff", i=0.9, reach=7.5, flicker=0.03),
            ],
        },
    )
