from itt_helpers import *


def add(sb):
    # 21 — the elder raises her lit lantern: "Where is Mira?"
    elder21 = [-0.25, 0.0, 4.65]
    sb.add_shot(
        "21", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=52,
        figs={
            "elder": {"at": elder21, "facing": -18, "look": [0.6, 1.55, 6.0]},
            "hero": {"at": [1.2, 0.0, 5.15], "facing": 15, "look": [0.6, 1.5, 5.9]},
        },
        acts={
            "elder": [
                {"kind": "lift", "f": "@raised-6", "len": 22},
                {"kind": "talk", "f": "@raised", "len": 9999},
                {"kind": "present", "f": "@raised", "len": 30, "target": [-0.15, 1.85, 5.0]},
                {"kind": "expr", "f": "@raised", "expr": "worried"},
            ],
            "hero": [
                {"kind": "shrug", "f": "@mira", "len": 20},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.5, 1.74, 9.9], [0.45, 1.4, 4.1], 52,
                        [0.5, 1.72, 9.7], [0.47, 1.42, 4.1], 51),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, hp(elder21, -18, y=0.62, fwd=0.26, right=0.34), hidden=False),
                    bkey("@raised", hp(elder21, -18, y=1.24, fwd=0.26, right=0.34), ease="cubicOut", hidden=False),
                    bkey("end", hp(elder21, -18, y=1.24, fwd=0.26, right=0.34), hidden=False),
                ], lit=True),
                lantern_static([1.45, 0.02, 5.4], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [-0.35, 1.8, 6.1], color="#ffcf9a", i=1.0, reach=4.8, flicker=0.06,
                          keys=[[0, 0.35], ["@raised", 1.0]]),
                rim_fixed("hero", [1.25, 1.75, 6.4], color="#cfe0ff", i=0.9, reach=5.2, flicker=0.03),
            ],
        },
    )

    # 22 — hero points home and repeats the wind lie
    sb.add_shot(
        "22", set_name="square-night", cut=True, subject="two:hero,elder", shot="two_shot", fov=52,
        figs={
            "hero": {"at": [1.35, 0.0, 5.05], "facing": 12, "look": [0.4, 1.5, 6.0]},
            "elder": {"at": [-0.25, 0.0, 4.65], "facing": -15, "look": [0.6, 1.5, 5.9]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "point", "f": "@pointed-6", "len": 28, "target": [0.4, 1.3, 5.8]},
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
            "cam": cam2([0.62, 1.7, 9.5], [0.68, 1.35, 4.35], 54,
                        [0.62, 1.68, 9.3], [0.7, 1.37, 4.35], 54),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.75, 0.02, 5.15], lit=False),
                lantern_static(hp([-0.25, 0.0, 4.65], -15, y=1.0, fwd=0.26, right=0.16), lit=True),
            ],
            "rims": [
                rim_fixed("hero", [1.25, 1.75, 6.2], color="#ffcf9a", i=0.85, reach=5.0, flicker=0.05),
                rim_fixed("elder", [-0.3, 1.8, 6.0], color="#cfe0ff", i=0.75, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 23 — "My lantern stayed black beside me."
    sb.add_shot(
        "23", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=46,
        figs={"hero": {"at": [1.45, 0.0, 5.05], "facing": 0, "look": [1.66, 1.15, 5.65]}},
        acts={
            "hero": [
                {"kind": "reach", "f": "@stayed-8", "len": 24, "target": [1.85, 0.62, 5.15]},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@black-6", "len": 30},
                {"kind": "sigh", "f": "@black+8", "len": 24},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-7, az_b=7, el_a=4, el_b=3),
        raw={
            "cam": cam2([1.15, 1.28, 7.45], [1.55, 0.95, 4.85], 46,
                        [1.17, 1.3, 7.25], [1.55, 0.97, 4.85], 45),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.85, 0.02, 5.15], lit=False)],
            "rims": [
                rim_fixed("hero", [1.5, 1.7, 6.5], color="#cfe0ff", i=1.05, reach=5.0, flicker=0.03),
                rim_fixed("hero", [1.2, 1.6, 6.2], color="#ffcf9a", i=0.45, reach=4.5, flicker=0.04),
            ],
        },
    )

    # 24 — the elder points at the dead lantern: "That lantern knows what you did."
    sb.add_shot(
        "24", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=56,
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
                {"kind": "sigh", "f": "@did", "len": 22},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-9, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.0, 1.85, 10.2], [0.8, 1.3, 4.4], 56,
                        [1.0, 1.82, 10.0], [0.8, 1.32, 4.4], 55),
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
            "cam": cam2([6.05, 2.0, 13.0], [6.0, 1.25, 4.45], 56,
                        [6.05, 1.98, 12.8], [6.0, 1.27, 4.45], 55),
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
            "cam": cam2([6.0, 1.55, 8.6], [6.0, 1.38, 4.9], 46,
                        [6.0, 1.52, 8.35], [6.0, 1.4, 4.9], 44),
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
            "cam": cam2([5.8, 2.5, 15.2], [5.8, 1.3, 4.4], 58,
                        [5.8, 2.46, 14.9], [5.8, 1.32, 4.4], 57),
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
    point28 = [6.2, 1.18, 5.36]
    sb.add_shot(
        "28", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=46,
        figs={"hero": {"at": [6.0, 0.0, 5.05], "facing": 0, "look": [6.18, 1.22, 5.45]}},
        acts={
            "hero": [
                {"kind": "fists", "f": 0, "len": 9999},
                {"kind": "palms", "f": "@opened-6", "len": 30},
                {"kind": "reach", "f": "@opened", "len": 26, "target": [6.2, 1.18, 5.36]},
                {"kind": "expr", "f": "@torn", "expr": "sad"},
                {"kind": "lookHands", "f": "@point", "len": 30},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-5, az_b=5, el_a=4, el_b=3),
        raw={
            "cam": cam2([6.15, 1.42, 7.55], [6.15, 1.3, 5.05], 46,
                        [6.15, 1.4, 7.35], [6.15, 1.3, 5.05], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 5.1], lit=False),
                star_point(path=[
                    bkey(0, point28, hidden=False),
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
    point29 = [6.18, 1.12, 5.3]
    sb.add_shot(
        "29", set_name="square-night", cut=True, subject="hero", shot="three_quarter", fov=47,
        figs={"hero": {"at": [6.0, 0.0, 4.9], "facing": -10, "look": [6.35, 1.2, 5.5]}},
        acts={
            "hero": [
                {"kind": "reach", "f": "@caught-8", "len": 22, "target": [6.45, 0.5, 5.1]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@caught+4", "expr": "happy"},
                {"kind": "lookHands", "f": "@caught+8", "len": 26},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([6.2, 1.45, 8.2], [6.15, 1.12, 4.95], 47,
                        [6.2, 1.43, 8.0], [6.15, 1.14, 4.95], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, [6.48, 0.02, 5.1], hidden=False),
                              bkey("@caught", [6.48, 0.02, 5.1], hidden=True),
                              bkey("end", [6.48, 0.02, 5.1], hidden=True)], lit=False),
                lantern_path([bkey(0, [6.48, 0.02, 5.1], hidden=True),
                              bkey("@caught", [6.48, 0.02, 5.1], hidden=False),
                              bkey("end", [6.48, 0.02, 5.1], hidden=False)], lit=True),
                star_point(path=[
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
        },
    )

    # 30 — "Light spilled over the torn paper point."
    point30 = [6.2, 1.18, 5.3]
    sb.add_shot(
        "30", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=48,
        figs={"hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": [6.2, 1.25, 5.3]}},
        acts={
            "hero": [
                {"kind": "present", "f": 0, "len": 9999, "target": [6.2, 1.24, 5.3]},
                {"kind": "nod", "f": "@spilled", "n": 2},
                {"kind": "expr", "f": "@spilled", "expr": "happy"},
                {"kind": "lookHands", "f": "@over", "len": 26},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=4, el_b=3),
        raw={
            "cam": cam2([6.18, 1.45, 8.3], [6.15, 1.2, 4.98], 48,
                        [6.18, 1.43, 8.1], [6.15, 1.22, 4.98], 47),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.48, 0.02, 5.12], lit=True),
                star_point(path=[bkey(0, point30, hidden=False), bkey("end", point30, hidden=False)]),
            ],
            "rims": [
                rim_fixed("hero", [6.42, 1.3, 5.8], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.07),
                rim_fixed("hero", [5.95, 1.65, 6.6], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 31 — the elder nods toward the mine road: "Go."
    sb.add_shot(
        "31", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=52,
        figs={
            "elder": {"at": [5.15, 0.0, 4.7], "facing": -15, "look": [4.6, 1.5, 5.8]},
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 10, "look": [5.3, 1.5, 6.2]},
        },
        acts={
            "elder": [
                {"kind": "nod", "f": "@nodded", "n": 2},
                {"kind": "talk", "f": "@go-4", "len": 9999},
                {"kind": "point", "f": "@toward", "len": 30, "target": [4.5, 1.3, 5.4]},
                {"kind": "expr", "f": "@nodded", "expr": "neutral"},
            ],
            "hero": [
                {"kind": "nod", "f": "@go", "n": 2},
                {"kind": "expr", "f": "@go", "expr": "happy"},
                {"kind": "present", "f": "@nodded", "len": 26, "target": [5.35, 1.15, 5.35]},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([6.0, 1.78, 9.4], [5.55, 1.34, 4.4], 52,
                        [6.0, 1.76, 9.2], [5.57, 1.36, 4.4], 51),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([5.15, 0.0, 4.7], -15, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([6.0, 0.0, 4.9], 10, y=0.58, fwd=0.28, right=0.32), lit=True),
                star_point(path=[bkey(0, [5.94, 1.12, 5.24], hidden=False),
                                 bkey("end", [5.94, 1.12, 5.24], hidden=False)]),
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
                {"kind": "present", "f": "@ran-6", "len": 9999, "target": [0.9, 1.75, -1.2]},
                {"kind": "expr", "f": "@bright", "expr": "worried"},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.6, 1.65, -5.7], [0.6, 1.25, -0.2], 53,
                        [0.58, 1.68, -5.45], [0.58, 1.28, -0.2], 52),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, hp(hero32[0], 180, y=1.18, fwd=0.26, right=0.34), hidden=False),
                    bkey("@collapse", hp(hero32[1], 180, y=1.18, fwd=0.26, right=0.34), ease="linear", hidden=False),
                    bkey("end", hp(hero32[2], 180, y=1.18, fwd=0.26, right=0.34), hidden=False),
                ], lit=True),
                rock_prop([bkey(0, [-2.2, 3.4, -0.6], hidden=False),
                           bkey("@collapse", [-2.2, 2.2, -0.6], ease="linear", hidden=False),
                           bkey("end", [-2.2, 0.15, -0.6], ease="expoIn", hidden=False)], variant=0),
                rock_prop([bkey(0, [2.4, 3.2, 0.7], hidden=False),
                           bkey("@collapse", [2.4, 2.0, 0.7], ease="linear", hidden=False),
                           bkey("end", [2.4, 0.15, 0.7], ease="expoIn", hidden=False)], variant=1),
                rock_prop([bkey(0, [2.2, 3.6, -2.6], hidden=False),
                           bkey("@collapse", [2.2, 2.4, -2.6], ease="linear", hidden=False),
                           bkey("end", [2.2, 0.15, -2.6], ease="expoIn", hidden=False)], variant=2),
                rock_prop([bkey(0, [-2.3, 0.1, -3.4], hidden=False), bkey("end", [-2.3, 0.1, -3.4], hidden=False)], variant=0),
                rock_prop([bkey(0, [2.0, 0.1, -4.4], hidden=False), bkey("end", [2.0, 0.1, -4.4], hidden=False)], variant=1),
            ],
            "rims": [
                rim_actor("hero", color="#ffd9a0", i=1.45, back=1.05, up=1.7, reach=5.5, flicker=0.07),
                rim_actor("hero", color="#cfe0ff", i=0.85, back=1.2, up=1.85, reach=5.5, flicker=0.03),
            ],
            "bursts": [
                dust("@collapse", [-1.8, 2.4, -0.6], colors=("#a0a0a0", "#7a7a7a", "#c4c4c4"), n=10, speed=2.0),
                dust("@collapse", [1.9, 2.3, 0.6], colors=("#a0a0a0", "#7a7a7a", "#b0b0b0"), n=10, speed=2.0),
                dust("@bright", [2.0, 2.5, -2.4], colors=GRAY, n=9, speed=2.0),
            ],
        },
    )

    # 33 — hero finds Mira trapped behind falling rock holding her torn star
    hero33 = [1.05, 0.0, -2.35]
    mira33 = [2.85, 0.0, -3.55]
    sb.add_shot(
        "33", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=60,
        figs={
            "mira": {"at": mira33, "facing": 15, "look": [1.45, 1.3, 0.7]},
            "hero": {"at": hero33, "facing": -18, "look": [1.9, 1.35, -1.2]},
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
            "cam": cam2([1.32, 1.75, 2.0], [1.72, 1.05, -3.1], 60,
                        [1.32, 1.72, 1.75], [1.72, 1.07, -3.1], 59),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp(hero33, -18, y=0.80, fwd=0.28, right=0.32), lit=True),
                star_torn(at=[2.62, 1.02, -3.25]),
                rock_prop([bkey(0, [3.55, 0.2, -4.25], hidden=False), bkey("end", [3.55, 0.2, -4.25], hidden=False)], variant=0),
                rock_prop([bkey(0, [2.15, 0.1, -4.45], hidden=False), bkey("end", [2.15, 0.1, -4.45], hidden=False)], variant=1),
                rock_prop([bkey(0, [3.5, 0.95, -4.6], hidden=False), bkey("end", [3.5, 0.95, -4.6], hidden=False)], variant=2),
                rock_prop([
                    bkey(0, [2.35, 3.0, -4.0], hidden=False),
                    bkey("@falling", [2.3, 1.9, -4.0], ease="linear", hidden=False),
                    bkey("end", [2.25, 0.25, -4.0], ease="expoIn", hidden=False),
                ], variant=0, tags=["rock", "rockfall", "falling-rock"]),
                rock_prop([bkey(0, [-1.7, 0.1, -4.9], hidden=False), bkey("end", [-1.7, 0.1, -4.9], hidden=False)], variant=1),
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
            "mira": {"at": mira34, "facing": 15, "look": [2.4, 1.15, -2.2]},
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
                {"kind": "reach", "f": "@tied-8", "len": 20, "target": [2.65, 0.95, -3.1]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@paper", "len": 22},
                {"kind": "expr", "f": "@tied+6", "expr": "sad"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.55, 1.48, 0.65], [2.65, 1.02, -3.35], 48,
                        [1.57, 1.45, 0.45], [2.65, 1.04, -3.35], 47),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.95, 0.02, -2.85], lit=True),
                star_full(path=[bkey(0, [2.65, 1.22, -3.1], hidden=True),
                                bkey("@tied", [2.65, 1.22, -3.1], hidden=False),
                                bkey("end", [2.65, 1.22, -3.1], hidden=False)]),
                star_torn(path=[bkey(0, [2.65, 1.22, -3.1], hidden=False),
                                bkey("@tied", [2.65, 1.22, -3.1], hidden=True),
                                bkey("end", [2.65, 1.22, -3.1], hidden=True)]),
                star_point(path=[
                    bkey(0, [2.38, 1.1, -2.98], hidden=False),
                    bkey("@tied-4", [2.58, 0.96, -3.07], ease="inOut", hidden=False),
                    bkey("@tied", [2.65, 0.88, -3.1], ease="cubicOut", hidden=False),
                    bkey("@tied+2", [2.65, 0.88, -3.1], hidden=True),
                    bkey("end", [2.65, 0.88, -3.1], hidden=True),
                ]),
                rock_prop([bkey(0, [3.9, 0.2, -4.3], hidden=False), bkey("end", [3.9, 0.2, -4.3], hidden=False)], variant=0),
                rock_prop([bkey(0, [1.3, 0.1, -4.6], hidden=False), bkey("end", [1.3, 0.1, -4.6], hidden=False)], variant=1),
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
        "35", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=52,
        figs={
            "mira": {"at": mira34, "facing": 15, "look": [2.45, 1.15, -2.2]},
            "hero": {"at": hero34, "facing": -30, "look": [2.85, 1.15, -2.75]},
        },
        acts={
            "hero": [
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "talk", "f": 0, "len": "@smiled"},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@smiled", "expr": "happy"},
                {"kind": "lean", "f": "@hugged", "len": 42},
                {"kind": "reach", "f": "@hugged", "len": 42, "target": [2.9, 1.1, -3.2]},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "sniff", "f": 0, "len": 30},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@smiled", "expr": "happy_tears"},
                {"kind": "lean", "f": "@hugged", "len": 42},
                {"kind": "nod", "f": "@smiled", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "reaction_closeup", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.65, 1.42, -0.45], [2.7, 0.95, -3.4], 52,
                        [1.65, 1.4, -0.65], [2.7, 0.97, -3.4], 51),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.95, 0.02, -2.85], lit=True),
                star_full(at=[3.05, 1.1, -3.22]),
                rock_prop([bkey(0, [3.9, 0.2, -4.3], hidden=False), bkey("end", [3.9, 0.2, -4.3], hidden=False)], variant=0),
                rock_prop([bkey(0, [1.3, 0.1, -4.6], hidden=False), bkey("end", [1.3, 0.1, -4.6], hidden=False)], variant=1),
            ],
            "rims": [
                rim_fixed("hero", [1.95, 1.3, -2.1], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("hero", [2.25, 1.5, -1.8], color="#cfe0ff", i=0.7, reach=4.8, flicker=0.03),
                rim_fixed("mira", [2.8, 1.4, -2.25], color="#ffcf9a", i=1.15, reach=4.6, flicker=0.05),
                rim_fixed("mira", [3.05, 1.55, -2.1], color="#cfe0ff", i=0.55, reach=4.4, flicker=0.03),
            ],
        },
    )

    # 36 — hero lifts the lantern high and carries Mira out through falling rocks
    hero36 = [[1.2, 0.0, -2.8], [1.2, 0.0, -1.2], [1.2, 0.0, -0.2]]
    mira36 = [[2.0, 0.0, -2.85], [1.98, 0.0, -1.25], [1.95, 0.0, -0.25]]
    sb.add_shot(
        "36", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=60,
        figs={
            "hero": {
                "at": hero36[0], "facing": 0, "look": [1.58, 1.5, 2.45],
                "keys": [{"f": 0, "at": hero36[0], "facing": 0},
                         {"f": "@carried", "at": hero36[1], "facing": 0},
                         {"f": "end", "at": hero36[2], "facing": 0}],
            },
            "mira": {
                "at": mira36[0], "facing": 0, "look": [1.58, 1.45, 2.45],
                "keys": [{"f": 0, "at": mira36[0], "facing": 0},
                         {"f": "@carried", "at": mira36[1], "facing": 0},
                         {"f": "end", "at": mira36[2], "facing": 0}],
            },
        },
        acts={
            "hero": [
                {"kind": "present", "f": "@lifted-4", "len": 9999, "target": [0.96, 1.72, -2.5]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@carried", "expr": "happy"},
            ],
            "mira": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@carried", "expr": "sad"},
                {"kind": "lean", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.58, 1.62, 2.45], [1.58, 1.18, -1.0], 62,
                        [1.58, 1.6, 2.3], [1.58, 1.2, -1.0], 64),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, hp(hero36[0], 0, y=1.42, fwd=0.26, right=0.22), hidden=False),
                    bkey("@carried", hp(hero36[1], 0, y=1.42, fwd=0.26, right=0.22), ease="inOut", hidden=False),
                    bkey("end", hp(hero36[2], 0, y=1.42, fwd=0.26, right=0.22), hidden=False),
                ], lit=True),
                star_full(path=[
                    bkey(0, [2.0, 1.08, -2.55], hidden=False),
                    bkey("@carried", [1.98, 1.08, -0.95], ease="inOut", hidden=False),
                    bkey("end", [1.95, 1.08, 0.05], hidden=False),
                ]),
                rock_prop([
                    bkey(0, [-1.6, 3.4, -1.6], hidden=False),
                    bkey("@carried", [-1.6, 2.0, -1.6], ease="linear", hidden=False),
                    bkey("end", [-1.6, 0.15, -1.6], ease="expoIn", hidden=False),
                ], variant=0),
                rock_prop([
                    bkey(0, [3.4, 3.5, 0.2], hidden=False),
                    bkey("@falling", [3.4, 2.3, 0.2], ease="linear", hidden=False),
                    bkey("end", [3.4, 0.15, 0.2], ease="expoIn", hidden=False),
                ], variant=1),
                rock_prop([bkey(0, [-1.9, 0.1, -3.6], hidden=False), bkey("end", [-1.9, 0.1, -3.6], hidden=False)], variant=2),
                rock_prop([bkey(0, [3.2, 0.1, -3.1], hidden=False), bkey("end", [3.2, 0.1, -3.1], hidden=False)], variant=0),
            ],
            "rims": [
                rim_actor("hero", color="#ffd9a0", i=1.4, back=1.05, up=1.7, reach=5.5, flicker=0.07),
                rim_actor("hero", color="#cfe0ff", i=0.8, back=1.2, up=1.85, reach=5.5, flicker=0.03),
                rim_actor("mira", color="#ffd9a0", i=1.25, back=1.05, up=1.65, reach=5.5, flicker=0.06),
                rim_actor("mira", color="#cfe0ff", i=0.7, back=1.2, up=1.85, reach=5.5, flicker=0.03),
            ],
            "bursts": [
                dust("@carried", [-1.6, 2.2, -1.6], colors=GRAY, n=9, speed=1.8),
                dust("@falling", [3.3, 2.4, 0.2], colors=("#a0a0a0", "#8a847b"), n=9, speed=1.8),
                dust("@rocks", [2.8, 2.0, -2.8], colors=GRAY, n=7, speed=1.5),
            ],
        },
    )

    # 37 — Dad and the neighbors see hero carry Mira out of the collapsing mine
    sb.add_shot(
        "37", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad", shot="wide", fov=60,
        figs={
            "hero": {"at": [0.35, 0.0, -0.65], "facing": -8, "look": [0.6, 1.5, 7.5]},
            "mira": {"at": [1.1, 0.0, -0.72], "facing": 8, "look": [0.7, 1.5, 7.5]},
            "dad": {"at": [-2.1, 0.0, 0.6], "facing": -35, "look": [0.5, 1.5, 1.5]},
            "elder": {"at": [2.3, 0.0, 0.75], "facing": 15, "look": [0.5, 1.5, 1.6]},
            "nb1": {"at": [-2.8, 0.0, 1.3], "facing": -24, "look": [0.5, 1.5, 2.4]},
            "nb3": {"at": [-1.2, 0.0, 1.7], "facing": -8, "look": [0.5, 1.5, 3.2]},
            "nb2": {"at": [2.75, 0.0, 1.4], "facing": 24, "look": [0.6, 1.5, 2.5]},
        },
        acts={
            "hero": [
                {"kind": "present", "f": 0, "len": 9999, "target": [0.05, 1.72, -0.35]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@saw", "expr": "happy"},
            ],
            "mira": [
                {"kind": "lean", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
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
            "nb3": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "armsCrossed", "f": "@saw", "len": 9999}],
            "nb2": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "wave", "f": "@out", "len": 20, "side": "r"}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad", az_a=-10, az_b=8, el_a=7, el_b=4,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.5, 2.05, 10.2], [0.5, 1.28, 0.2], 60,
                        [0.52, 2.0, 9.9], [0.52, 1.3, 0.2], 59),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([0.35, 0.0, -0.65], -8, y=1.28, fwd=0.26, right=0.38), lit=True),
                lantern_static(hp([2.3, 0.0, 0.75], 15, y=0.95, fwd=0.26, right=0.34), lit=True),
                star_full(at=[1.06, 1.05, -0.38]),
                rock_prop([bkey(0, [-1.75, 0.15, -1.5], hidden=False), bkey("end", [-1.75, 0.15, -1.5], hidden=False)], variant=0),
                rock_prop([bkey(0, [2.75, 0.15, -1.35], hidden=False), bkey("end", [2.75, 0.15, -1.35], hidden=False)], variant=1),
                rock_prop([bkey(0, [3.1, 0.7, -1.7], hidden=False), bkey("end", [3.1, 0.7, -1.7], hidden=False)], variant=2),
                rock_prop([
                    bkey(0, [2.5, 3.2, -1.2], hidden=False),
                    bkey("@collapsing", [2.45, 2.0, -1.2], ease="linear", hidden=False),
                    bkey("end", [2.4, 0.2, -1.2], ease="expoIn", hidden=False),
                ], variant=0),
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
        ("nb5", [-3.1, 0.0, 1.9], -24),
        ("nb6", [-2.0, 0.0, 2.4], -16),
        ("nb7", [3.9, 0.0, 2.1], 24),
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
            "cam": cam2([0.5, 2.6, 11.5], [0.5, 1.35, 1.2], 62,
                        [0.5, 2.55, 11.2], [0.5, 1.37, 1.2], 61),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, hp([0.4, 0.0, -0.2], -4, y=0.62, fwd=0.26, right=0.38), hidden=False),
                              bkey("@raised", hp([0.4, 0.0, -0.2], -4, y=1.24, fwd=0.26, right=0.38), ease="cubicOut", hidden=False),
                              bkey("end", hp([0.4, 0.0, -0.2], -4, y=1.24, fwd=0.26, right=0.38), hidden=False)], lit=True),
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
                {"kind": "present", "f": "@lantern", "len": 30, "target": [0.3, 1.2, 1.9]},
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
            "cam": cam2([0.9, 1.7, 9.8], [1.05, 1.35, 3.0], 48,
                        [0.95, 1.68, 9.2], [1.05, 1.37, 3.0], 44),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([0.65, 0.0, 1.55], -4, y=0.85, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([1.55, 0.0, 1.55], 5, y=0.82, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([2.1, 0.0, 1.85], 15, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-1.15, 0.0, 1.85], -14, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-2.05, 0.0, 2.2], -20, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([3.3, 0.0, 2.15], 20, y=1.0, fwd=0.26, right=0.34), lit=True),
                star_full(at=[1.5, 1.08, 1.85]),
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
            "nb2": {"at": [3.4, 0.0, 1.95], "facing": 20, "look": [1.1, 1.5, 8.7]},
            "nb3": {"at": [-1.8, 0.0, 1.95], "facing": -20, "look": [1.0, 1.5, 8.7]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": "@told-4", "len": 9999},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
                {"kind": "present", "f": "@truth", "len": 26, "target": [0.4, 1.15, 1.7]},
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
            "cam": cam2([1.05, 1.78, 9.4], [1.05, 1.35, 2.6], 50,
                        [1.05, 1.76, 9.2], [1.05, 1.37, 2.6], 49),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(hp([0.75, 0.0, 1.3], -3, y=0.85, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([1.65, 0.0, 1.3], 5, y=0.82, fwd=0.28, right=0.34), lit=True),
                lantern_static(hp([2.45, 0.0, 1.75], 15, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-0.6, 0.0, 1.5], -12, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([3.4, 0.0, 1.95], 20, y=1.0, fwd=0.26, right=0.34), lit=True),
                lantern_static(hp([-1.8, 0.0, 1.95], -20, y=1.0, fwd=0.26, right=0.34), lit=True),
                star_full(at=[1.6, 1.08, 1.6]),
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
