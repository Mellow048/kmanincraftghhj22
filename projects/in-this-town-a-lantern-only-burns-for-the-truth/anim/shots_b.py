from itt_helpers import *

CARRY = {
    "r_arm": [-2.55, 0.12, -0.42], "r_elbow": -0.25,
    "l_arm": [0.6977, -0.7188, 0], "l_elbow": -1.5966,
}


def add(sb):
    # 21 — the elder raises her lit lantern: "Where is Mira?"
    elder21 = [0.25, 0.0, 4.75]
    hero21 = [1.28, 0.0, 5.05]
    lan21 = [-0.18, 1.46, 5.20]
    sb.add_shot(
        "21", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=52,
        figs={
            "elder": {"at": elder21, "facing": -40, "look": [1.28, 1.45, 5.05]},
            "hero": {"at": hero21, "facing": 45, "look": [0.25, 1.5, 4.75]},
        },
        acts={
            "elder": [
                {"kind": "reach", "f": "@raised-9", "len": 9999, "side": "r", "target": [-0.18, 2.27, 5.20]},
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "lean", "f": "@raised-2", "len": 26},
                {"kind": "nod", "f": "@mira-4", "n": 2},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
            "hero": [
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "shrug", "f": "@mira-6", "len": 22},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.78, 1.63, 10.3], [0.72, 1.18, 4.55], 52,
                        [0.78, 1.63, 10.12], [0.72, 1.20, 4.55], 51.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [-0.18, 0.46, 5.20], hidden=False),
                    bkey("@raised-9", [-0.18, 0.50, 5.20], hidden=False),
                    bkey("@raised", lan21, ease="cubicOut", hidden=False),
                    bkey("end", lan21, hidden=False),
                ], lit=True),
                lantern_static([0.82, 0.02, 5.3], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [0.3, 1.75, 6.0], color="#ffcf9a", i=0.55, reach=4.8, flicker=0.06,
                          keys=[[0, 0.35], ["@raised", 1.0]]),
                rim_fixed("elder", [0.05, 1.8, 5.6], color="#cfe0ff", i=0.5, reach=5.0, flicker=0.03),
                rim_fixed("hero", [-0.1, 1.65, 6.2], color="#ffcf9a", i=0.95, reach=5.2, flicker=0.05,
                          keys=[[0, 0.4], ["@raised", 1.0]]),
                rim_fixed("hero", [1.2, 1.75, 6.5], color="#cfe0ff", i=0.8, reach=5.2, flicker=0.03),
            ],
        },
    )

    # 22 — hero points home: "The wind tore her star."
    hero22 = [1.34, 0.0, 5.05]
    elder22 = [0.34, 0.0, 4.7]
    sb.add_shot(
        "22", set_name="square-night", cut=True, subject="two:hero,elder", shot="two_shot", fov=52,
        figs={
            "hero": {"at": hero22, "facing": -28, "look": [0.34, 1.45, 4.7]},
            "elder": {"at": elder22, "facing": -42, "look": [1.34, 1.45, 5.05]},
        },
        acts={
            "hero": [
                {"kind": "point", "f": 0, "len": 16, "side": "r", "target": [0.6, 1.42, 6.4]},
                {"kind": "talk", "f": 18, "len": 44},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "headShake", "f": "@wind+6", "len": 16},
            ],
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [-0.10, 2.23, 5.16]},
                {"kind": "headShake", "f": "@wind+8", "len": 18},
                {"kind": "lean", "f": "@tore-2", "len": 20},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,elder", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.0, 1.78, 10.2], [0.78, 1.02, 4.6], 52,
                        [1.0, 1.78, 10.02], [0.78, 1.04, 4.6], 51.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([-0.10, 1.42, 5.16], lit=True),
                lantern_static([1.76, 0.02, 5.42], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [0.1, 1.55, 5.8], color="#ffcf9a", i=1.0, reach=5.0, flicker=0.05),
                rim_fixed("hero", [1.4, 1.75, 6.5], color="#cfe0ff", i=0.6, reach=5.2, flicker=0.03),
                rim_fixed("elder", [0.1, 1.65, 5.9], color="#ffcf9a", i=0.85, reach=4.8, flicker=0.06),
                rim_fixed("elder", [0.35, 1.7, 6.3], color="#cfe0ff", i=0.5, reach=4.8, flicker=0.03),
            ],
        },
    )

    # 23 — "My lantern stayed black beside me."
    sb.add_shot(
        "23", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=48,
        figs={"hero": {"at": [1.35, 0.0, 5.1], "facing": -25, "look": [1.92, 1.0, 5.25]}},
        acts={
            "hero": [
                {"kind": "reach", "f": "@stayed-8", "len": 24, "side": "l", "target": [1.9, 1.0, 5.25]},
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
            "blockProps": [lantern_static([1.95, 0.02, 5.25], lit=False)],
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
            "elder": {"at": [-0.3, 0.0, 4.65], "facing": -15, "look": [1.45, 1.4, 5.05]},
            "hero": {"at": [1.45, 0.0, 5.05], "facing": 10, "look": [0.5, 1.5, 4.95]},
        },
        acts={
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [-0.47, 2.23, 5.03]},
                {"kind": "point", "f": "@lantern-4", "len": 34, "side": "l", "target": [1.85, 1.0, 5.15]},
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "nod", "f": "@said", "n": 2},
                {"kind": "lean", "f": "@did-4", "len": 20},
                {"kind": "expr", "f": 2, "expr": "worried"},
            ],
            "hero": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@knows", "len": 28},
                {"kind": "sigh", "f": "@did-4", "len": 22},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-9, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.05, 1.9, 10.5], [0.82, 1.12, 4.45], 55,
                        [1.05, 1.88, 10.3], [0.82, 1.14, 4.45], 55),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([-0.47, 1.42, 5.03], lit=True),
                lantern_static([1.85, 0.02, 5.15], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [-0.15, 1.7, 5.9], color="#ffcf9a", i=0.95, reach=4.8, flicker=0.06),
                rim_fixed("elder", [-0.35, 1.75, 6.3], color="#cfe0ff", i=0.55, reach=4.8, flicker=0.03),
                rim_fixed("hero", [0.9, 1.6, 6.0], color="#ffcf9a", i=0.9, reach=5.0, flicker=0.05),
                rim_fixed("hero", [1.45, 1.75, 6.3], color="#cfe0ff", i=0.75, reach=5.2, flicker=0.03),
            ],
        },
    )

    # 25 — public confession in the square
    sb.add_shot(
        "25", set_name="square-night", cut=True, subject="group:hero,elder,nb1,nbm", shot="wide", fov=54,
        figs={
            "hero": {"at": [6.0, 0.0, 5.05], "facing": 0, "look": [6.05, 1.5, 7.6]},
            "elder": {"at": [4.75, 0.0, 4.7], "facing": -28, "look": [6.0, 1.45, 5.05]},
            "nb1": {"at": [5.25, 0.0, 3.95], "facing": -14, "look": [6.0, 1.45, 5.05]},
            "nb2": {"at": [4.85, 0.0, 3.6], "facing": -22, "look": [6.0, 1.45, 5.05]},
            "nbm": {"at": [6.6, 0.0, 4.5], "facing": 14, "look": [6.0, 1.45, 5.05]},
            "nb3": {"at": [6.95, 0.0, 3.9], "facing": 20, "look": [6.0, 1.45, 5.05]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": "@blamed-10"},
                {"kind": "palms", "f": "@blamed-6", "len": 30},
                {"kind": "headDrop", "f": "@wind+4", "len": 22},
                {"kind": "expr", "f": 2, "expr": "sad"},
            ],
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [4.38, 2.23, 5.18]},
                {"kind": "nod", "f": "@told+8", "n": 2},
                {"kind": "headShake", "f": "@wind-6", "len": 20},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
            "nb1": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@blamed", "len": 22}],
            "nb2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headShake", "f": "@blamed-4", "len": 20}],
            "nbm": [{"kind": "lean", "f": "@told+10", "len": 24}, {"kind": "headShake", "f": "@blamed", "len": 20}],
            "nb3": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@blamed+6", "len": 22}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,elder,nb1,nbm", az_a=-10, az_b=8, el_a=7, el_b=4,
                       subj_b="two:hero,elder"),
        raw={
            "cam": cam2([5.95, 2.0, 11.3], [5.95, 1.15, 4.8], 54,
                        [5.95, 1.98, 11.08], [5.95, 1.17, 4.8], 53.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([4.38, 1.42, 5.18], lit=True),
                lantern_static([6.42, 0.02, 5.15], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [6.0, 1.7, 6.4], color="#cfe0ff", i=1.15, reach=5.5, flicker=0.03),
                rim_fixed("hero", [4.6, 1.5, 5.9], color="#ffcf9a", i=0.95, reach=5.0, flicker=0.05),
                rim_fixed("crowd", [5.9, 2.0, 6.8], color="#cfe0ff", i=0.95, reach=8.0, flicker=0.03),
                rim_fixed("elder", [4.4, 1.65, 5.9], color="#ffcf9a", i=0.8, reach=4.6, flicker=0.06),
            ],
        },
    )

    # 26 — close on hero: "I lied to her," I said, and my voice cracked.
    sb.add_shot(
        "26", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=46,
        figs={"hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": [6.0, 1.5, 8.0]}},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": "@cracked-4"},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@cracked-2", "len": 16},
                {"kind": "sniff", "f": "@cracked", "len": 14},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=4, el_b=3),
        raw={
            "cam": cam2([6, 1.72, 9], [6.02, 0.95, 5.44], 46,
                        [6, 1.7, 8.74], [6.02, 0.97, 5.44], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 4.95], lit=False),
                lantern_static([4.38, 1.42, 5.18], lit=True),
            ],
            "rims": [
                rim_fixed("hero", [6.0, 1.7, 6.7], color="#ffcf9a", i=1.0, reach=4.8, flicker=0.05),
                rim_fixed("hero", [5.85, 1.75, 6.9], color="#cfe0ff", i=0.8, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 27 — "The whole square went still." (dense frozen crowd around hero)
    sb.add_shot(
        "27", set_name="square-night", cut=True, subject="group:hero,elder,nb4", shot="wide", fov=51,
        figs={
            "hero": {"at": [5.41, 0.0, 5.4], "facing": 0, "look": [5.5, 1.45, 8.0]},
            "elder": {"at": [4.99, 0.0, 5.05], "facing": -18, "look": [5.41, 1.4, 5.4]},
            "nb4": {"at": [5.98, 0.0, 5.05], "facing": 12, "look": [5.41, 1.4, 5.4]},
            "nb7": {"at": [4.62, 0.0, 4.55], "facing": -22, "look": [5.41, 1.4, 5.4]},
            "nbm": {"at": [6.34, 0.0, 4.45], "facing": 20, "look": [5.41, 1.4, 5.4]},
            "nb5": {"at": [4.5, 0.0, 4.05], "facing": -24, "look": [5.41, 1.4, 5.4]},
            "nb3": {"at": [5.34, 0.0, 3.8], "facing": -8, "look": [5.41, 1.4, 5.4]},
            "nb1": {"at": [5.91, 0.0, 3.8], "facing": 6, "look": [5.41, 1.4, 5.4]},
            "nb6": {"at": [6.45, 0.0, 3.8], "facing": 22, "look": [5.41, 1.4, 5.4]},
            "nb2": {"at": [4.87, 0.0, 3.5], "facing": -14, "look": [5.41, 1.4, 5.4]},
        },
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "sigh", "f": "@still", "len": 24},
                     {"kind": "armsCrossed", "f": "@went", "len": 9999}],
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [4.5, 2.36, 5.72]},
                {"kind": "nod", "f": "@went", "n": 1},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
            "nb4": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": "@went", "len": 20}],
            "nb7": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headShake", "f": "@went+4", "len": 18}],
            "nbm": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lookUp", "f": "@still", "len": 18}],
            "nb5": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": "@went", "len": 20}],
            "nb3": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headShake", "f": "@went", "len": 18}],
            "nb1": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 0, "expr": "worried"}],
            "nb6": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lean", "f": "@still", "len": 18}],
            "nb2": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": "@went+2", "len": 20}],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,elder,nb4", az_a=-8, az_b=6, el_a=8, el_b=5,
                       subj_b="two:hero,elder"),
        raw={
            "cam": cam2([4.7, 2.6, 10.85], [5.55, 0.96, 4.9], 51,
                        [4.72, 2.56, 10.62], [5.55, 0.98, 4.9], 50.5),
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static([4.5, 1.55, 5.72], lit=True),
                lantern_static([5.1, 0.02, 5.68], lit=False),
            ],
            "rims": [
                rim_fixed("crowd", [5.5, 2.2, 7.2], color="#cfe0ff", i=1.05, reach=9.5, flicker=0.03),
                rim_fixed("crowd", [5.2, 1.8, 6.6], color="#ffcf9a", i=0.9, reach=8.0, flicker=0.05),
                rim_fixed("elder", [4.55, 1.6, 6.0], color="#ffcf9a", i=1.0, reach=4.6, flicker=0.06),
                rim_fixed("hero", [5.45, 1.75, 6.6], color="#ffcf9a", i=0.95, reach=4.8, flicker=0.05),
                rim_fixed("hero", [5.3, 1.75, 6.2], color="#cfe0ff", i=0.85, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 28 — "I opened my fist, and the torn paper point lay on my palm."
    hero28 = [6.0, 0.0, 5.05]
    p28 = loff(hero28, -10, 0.44, 0.16, 0.29)
    p28_f = [p28[0], 1.52, p28[2]]
    sb.add_shot(
        "28", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=47,
        figs={"hero": {"at": hero28, "facing": -10, "look": [6.3, 1.25, 5.37]}},
        acts={
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "expr", "f": "@torn", "expr": "sad"},
                {"kind": "headDrop", "f": "@torn+2", "len": 20},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-5, az_b=5, el_a=4, el_b=3),
        raw={
            "cam": cam2([6.12, 1.39, 8.44], [6.28, 0.80, 5.51], 47,
                        [6.12, 1.37, 8.26], [6.28, 0.82, 5.51], 46.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.58, 0.02, 4.8], lit=False),
                star_point_big(k=1.3, path=[
                    bkey(0, [p28_f[0], 1.44, p28_f[2]], hidden=True),
                    bkey("@opened-1", [p28_f[0], 1.44, p28_f[2]], hidden=True),
                    bkey("@opened", [p28_f[0], 1.44, p28_f[2]], ease="cubicOut", hidden=False),
                    bkey("@opened+8", p28_f, ease="cubicOut", hidden=False),
                    bkey("end", p28_f, hidden=False),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [6.4, 1.55, 6.0], color="#ffe0b0", i=0.9, reach=4.6, flicker=0.04),
                rim_fixed("hero", [5.9, 1.6, 6.3], color="#cfe0ff", i=0.65, reach=4.8, flicker=0.03),
            ],
        },
    )

    # 29 — "Warm flame caught in the lantern again."
    hero29 = [6.0, 0.0, 4.95]
    p29 = loff(hero29, -10, 0.44, 1.36, 0.29)
    p29 = [p29[0], 1.53, p29[2]]
    lan29 = [6.55, 0.02, 4.7]
    sb.add_shot(
        "29", set_name="square-night", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": hero29, "facing": -10, "look": [6.45, 1.05, 5.05]}},
        acts={
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@caught+4", "expr": "happy"},
                {"kind": "nod", "f": "@caught+6", "n": 2},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.7, 2.0, 8.9], [6.3, 0.65, 5.3], 46,
                        [4.65, 2.0, 9.05], [6.3, 0.65, 5.3], 45.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, lan29, hidden=False),
                    bkey("@caught", lan29, hidden=True),
                    bkey("end", lan29, hidden=True),
                ], lit=False),
                lantern_path([
                    bkey(0, lan29, hidden=True),
                    bkey("@caught", lan29, hidden=False),
                    bkey("end", lan29, hidden=False),
                ], lit=True),
                flame_prop([
                    bkey(0, [6.55, 0.22, 4.91], hidden=True),
                    bkey("@caught", [6.55, 0.22, 4.91], hidden=False),
                    bkey("end", [6.55, 0.22, 4.91], hidden=False),
                ], scale=1.9),
                star_point_big(at=p29, k=1.3),
            ],
            "rims": [
                rim_fixed("hero", [6.48, 1.1, 5.15], color="#ffd9a0", i=1.0, reach=4.8, flicker=0.08,
                          keys=[[0, 0.15], ["@caught", 1.3]]),
                rim_fixed("hero", [5.9, 1.7, 6.6], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
                rim_fixed("hand", [6.5, 1.5, 5.2], color="#ffe0b0", i=0.9, reach=2.6, flicker=0.06,
                          keys=[[0, 0.5], ["@caught", 1.1]]),
            ],
            "bursts": [dust("@caught", [6.55, 0.4, 4.87], colors=WARM, n=8, speed=1.2)],
        },
    )

    # 30 — "Light spilled over the torn paper point."
    hero30 = [6.0, 0.0, 4.9]
    p30 = [6.46, 1.53, 5.24]
    sb.add_shot(
        "30", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=45,
        figs={"hero": {"at": hero30, "facing": 0, "look": [6.46, 1.3, 5.24]}},
        acts={
            "hero": [
                {"kind": "palms", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@spilled", "n": 2},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@spilled", "expr": "happy"},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=4, el_b=3),
        raw={
            "cam": cam2([7.25, 1.6, 8.9], [6.3, 0.62, 5.3], 45,
                        [7.25, 1.58, 8.76], [6.3, 0.64, 5.3], 44.7),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.5, 0.02, 4.4], lit=True),
                flame_prop([bkey(0, [6.5, 0.2, 4.62], hidden=False), bkey("end", [6.5, 0.2, 4.62], hidden=False)], scale=1.6),
                star_point_big(at=p30, k=1.3),
            ],
            "rims": [
                rim_fixed("hero", [6.5, 1.2, 4.9], color="#ffd9a0", i=1.25, reach=4.8, flicker=0.07),
                rim_fixed("hero", [5.9, 1.65, 6.3], color="#cfe0ff", i=0.55, reach=5.0, flicker=0.03),
                rim_fixed("hand", [6.46, 1.5, 5.35], color="#ffe0b0", i=1.1, reach=2.6, flicker=0.05),
            ],
            "bursts": [dust("@spilled", [6.5, 0.4, 4.55], colors=WARM, n=8, speed=1.2)],
        },
    )

    # 31 — the elder nods toward the mine road: "Go."
    hero31 = [6.05, 0.0, 4.95]
    elder31 = [4.95, 0.0, 4.7]
    lan31a = [6.436, 0.95, 5.298]
    lan31b = [6.068, 0.95, 4.43]
    lan31c = [6.318, 0.95, 4.48]
    sb.add_shot(
        "31", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=51,
        figs={
            "elder": {"at": elder31, "facing": -58, "look": [6.05, 1.35, 4.95]},
            "hero": {
                "at": hero31, "facing": 42, "look": [5.62, 1.15, 4.78],
                "keys": [{"f": 0, "at": hero31, "facing": 42, "look": [5.62, 1.15, 4.78]},
                         {"f": "@go-2", "at": hero31, "facing": 42, "look": [5.62, 1.15, 4.78]},
                         {"f": "@go+2", "at": hero31, "facing": -88, "look": [8.0, 1.4, 5.0]},
                         {"f": "end", "at": [6.3, 0.0, 5.0], "facing": -88, "look": [8.2, 1.4, 5.0]}]},
        },
        acts={
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [4.87, 2.23, 5.3]},
                {"kind": "point", "f": "@toward-4", "len": 30, "side": "l", "target": [7.3, 1.35, 5.0]},
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "nod", "f": "@nodded", "n": 2},
                {"kind": "lean", "f": "@go-4", "len": 16},
                {"kind": "expr", "f": 2, "expr": "worried"},
            ],
            "hero": [
                {"kind": "lookHands", "f": 0, "len": "@go-8"},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "nod", "f": "@go", "n": 2},
                {"kind": "expr", "f": "@go", "expr": "neutral"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([5.6, 1.9, 10.7], [5.9, 0.8, 4.68], 51,
                        [5.6, 1.88, 10.48], [5.9, 0.82, 4.68], 50.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([4.87, 1.42, 5.3], lit=True),
                lantern_static([5.35, 0.02, 4.75], lit=True),
                lantern_path([
                    bkey(0, lan31a, hidden=False),
                    bkey("@go-2", lan31a, hidden=False),
                    bkey("@go+2", lan31a, ease="inOut", hidden=False),
                    bkey("@go+8", lan31b, ease="inOut", hidden=False),
                    bkey("end", lan31c, ease="inOut", hidden=False),
                ], lit=True),
                star_point_big(k=1.25, path=[
                    bkey(0, [5.616, 0.98, 4.775], hidden=False),
                    bkey("@go", [5.616, 0.98, 4.775], hidden=False),
                    bkey("@go+2", [5.616, 0.98, 4.775], hidden=True),
                    bkey("end", [5.616, 0.98, 4.775], hidden=True),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [6.1, 1.7, 6.3], color="#ffcf9a", i=1.0, reach=4.8, flicker=0.06),
                rim_fixed("hero", [5.8, 1.75, 6.4], color="#cfe0ff", i=0.7, reach=5.0, flicker=0.03),
                rim_fixed("elder", [5.0, 1.75, 6.0], color="#ffcf9a", i=0.85, reach=4.6, flicker=0.05),
                rim_fixed("elder", [4.9, 1.8, 6.3], color="#cfe0ff", i=0.5, reach=4.8, flicker=0.03),
            ],
        },
    )

    # 32 — the tunnel collapses; hero runs in with the lit lantern
    h32 = [[0.55, 0.0, 2.2], [0.55, 0.0, 0.8], [0.55, 0.0, -0.05], [0.55, 0.0, -0.45]]
    sb.add_shot(
        "32", set_name="mine-tunnel", cut=True, subject="hero", shot="three_quarter", fov=56,
        figs={
            "hero": {
                "at": h32[0], "facing": 180, "look": [0.55, 1.5, -5.0],
                "keys": [{"f": 0, "at": h32[0], "facing": 180, "ease": "linear"},
                         {"f": "@collapse", "at": h32[1], "facing": 180, "ease": "linear"},
                         {"f": "@ran", "at": h32[2], "facing": 180, "ease": "linear"},
                         {"f": "end", "at": h32[3], "facing": 180}],
            },
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@collapse", "expr": "shock"},
                {"kind": "lookUp", "f": "@collapse", "len": 22},
                {"kind": "lean", "f": "@collapse+2", "len": 18},
                {"kind": "expr", "f": "@ran-6", "expr": "worried"},
                {"kind": "headShake", "f": "@ran-2", "len": 18},
                {"kind": "expr", "f": "@bright", "expr": "worried"},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.55, 1.66, -5.42], [0.55, 0.84, -0.3], 56,
                        [0.55, 1.64, -5.24], [0.55, 0.85, -0.3], 56),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, hp(h32[0], 180, y=1.05, fwd=0.12, right=0.52), ease="linear", hidden=False),
                    bkey("@collapse", hp(h32[1], 180, y=1.05, fwd=0.12, right=0.52), ease="linear", hidden=False),
                    bkey("@ran", hp(h32[2], 180, y=1.05, fwd=0.12, right=0.52), ease="linear", hidden=False),
                    bkey("end", hp(h32[3], 180, y=1.05, fwd=0.12, right=0.52), hidden=False),
                ], lit=True),
                rock_prop([
                    bkey(0, [-0.35, 3.4, 1.5], hidden=False),
                    bkey("@collapse-8", [-0.35, 3.3, 1.5], ease="linear", hidden=False),
                    bkey("@collapse+2", [-0.35, 0.15, 1.5], ease="expoIn", hidden=False),
                    bkey("end", [-0.35, 0.15, 1.5], hidden=False),
                ], variant=0, scale=1.35),
                rock_prop([
                    bkey(0, [1.35, 3.5, 1.0], hidden=False),
                    bkey("@collapse", [1.35, 3.4, 1.0], ease="linear", hidden=False),
                    bkey("@collapse+10", [1.35, 0.15, 1.0], ease="expoIn", hidden=False),
                    bkey("end", [1.35, 0.15, 1.0], hidden=False),
                ], variant=1, scale=1.35),
                rock_prop([
                    bkey(0, [-0.25, 3.6, 0.2], hidden=False),
                    bkey("@ran-2", [-0.25, 3.4, 0.2], ease="linear", hidden=False),
                    bkey("@ran+8", [-0.25, 0.15, 0.2], ease="expoIn", hidden=False),
                    bkey("end", [-0.25, 0.15, 0.2], hidden=False),
                ], variant=2, scale=1.35),
                rock_prop([
                    bkey(0, [1.3, 3.2, 0.0], hidden=False),
                    bkey("@bright-14", [1.3, 3.0, 0.0], ease="linear", hidden=False),
                    bkey("@bright-6", [1.3, 0.15, 0.0], ease="expoIn", hidden=False),
                    bkey("end", [1.3, 0.15, 0.0], hidden=False),
                ], variant=0, scale=1.35),
                rock_prop([
                    bkey(0, [0.85, 3.2, 2.4], hidden=False),
                    bkey(6, [0.85, 3.1, 2.4], ease="linear", hidden=False),
                    bkey(14, [0.85, 0.15, 2.4], ease="expoIn", hidden=False),
                    bkey("end", [0.85, 0.15, 2.4], hidden=False),
                ], variant=1, scale=1.35),
                rock_prop([bkey(0, [-0.45, 0.1, 2.9], hidden=False), bkey("end", [-0.45, 0.1, 2.9], hidden=False)], variant=2, scale=1.2),
                rock_prop([bkey(0, [1.4, 0.1, 2.9], hidden=False), bkey("end", [1.4, 0.1, 2.9], hidden=False)], variant=0, scale=1.2),
            ],
            "rims": [
                rim_actor("hero", color="#ffd9a0", i=1.0, back=1.05, up=1.7, reach=5.5, flicker=0.07,
                          keys=[[0, 0.55], ["@collapse", 0.85], ["@ran", 1.0], ["@bright", 1.6]]),
                rim_actor("hero", color="#cfe0ff", i=0.85, back=1.2, up=1.85, reach=5.5, flicker=0.03),
            ],
            "bursts": [
                dust(14, [0.85, 0.9, 2.35], colors=GRAY, n=8, speed=1.6),
                dust("@collapse+2", [-0.35, 0.9, 1.45], colors=("#a0a0a0", "#7a7a7a", "#c4c4c4"), n=10, speed=2.0),
                dust("@collapse+10", [1.35, 0.9, 0.95], colors=("#a0a0a0", "#7a7a7a", "#b0b0b0"), n=10, speed=2.0),
                dust("@ran+8", [-0.25, 0.9, 0.15], colors=GRAY, n=9, speed=2.0),
                dust("@bright-6", [1.3, 0.9, -0.05], colors=GRAY, n=9, speed=2.0),
            ],
        },
    )

    # 33 — hero finds Mira trapped behind falling rock holding her torn star
    hero33 = [1.35, 0.0, -2.75]
    mira33 = [2.6, 0.0, -3.8]
    lan33 = hp(hero33, -128, y=0.86, fwd=0.12, right=0.40)
    sb.add_shot(
        "33", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="over_shoulder", fov=60,
        figs={
            "hero": {"at": hero33, "facing": -128, "look": [2.6, 0.95, -3.8]},
            "mira": {"at": mira33, "facing": 52, "look": [1.35, 0.95, -2.75]},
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
                {"kind": "reach", "f": "@found+6", "len": 26, "target": [2.35, 1.15, -2.9]},
                {"kind": "expr", "f": "@mira", "expr": "shock"},
                {"kind": "lean", "f": "@falling", "len": 26},
            ],
        },
        sub_shots=subs("over_shoulder", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([1.5, 1.82, 2.7], [1.95, 0.86, -3.3], 60,
                        [1.5, 1.8, 2.5], [1.95, 0.87, -3.3], 59.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(lan33, lit=True),
                star_torn(at=[2.5, 0.66, -3.53]),
                rock_prop([bkey(0, [3.3, 0.2, -3.9], hidden=False), bkey("end", [3.3, 0.2, -3.9], hidden=False)], variant=1, scale=1.2),
                rock_prop([bkey(0, [3.3, 0.95, -4.6], hidden=False), bkey("end", [3.3, 0.95, -4.6], hidden=False)], variant=2, scale=1.2),
                rock_prop([bkey(0, [1.1, 0.1, -4.2], hidden=False), bkey("end", [1.1, 0.1, -4.2], hidden=False)], variant=1, scale=1.2),
                rock_prop([bkey(0, [3.6, 0.1, -4.5], hidden=False), bkey("end", [3.6, 0.1, -4.5], hidden=False)], variant=0, scale=1.2),
                rock_prop([bkey(0, [2.2, 1.5, -5.0], hidden=False), bkey("end", [2.2, 1.5, -5.0], hidden=False)], variant=1, scale=1.0),
                rock_prop([
                    bkey(0, [2.2, 3.2, -4.2], hidden=False),
                    bkey("@falling", [2.2, 1.9, -4.2], ease="linear", hidden=False),
                    bkey("@rock", [2.2, 0.25, -4.2], ease="expoIn", hidden=False),
                    bkey("end", [2.2, 0.25, -4.2], hidden=False),
                ], variant=0, tags=["rock", "rockfall", "falling-rock"], scale=1.4),
            ],
            "rims": [
                rim_fixed("hero", [1.6, 1.5, -1.4], color="#ffd9a0", i=1.15, reach=5.0, flicker=0.06),
                rim_actor("hero", color="#cfe0ff", i=0.8, back=1.2, up=1.85, reach=5.2, flicker=0.03),
                rim_fixed("mira", [2.5, 1.4, -2.4], color="#ffcf9a", i=1.15, reach=4.8, flicker=0.05),
                rim_fixed("mira", [2.7, 1.7, -2.1], color="#cfe0ff", i=0.55, reach=4.5, flicker=0.03),
            ],
            "bursts": [
                dust("@falling", [2.2, 2.0, -4.2], colors=GRAY, n=8, speed=1.6),
                dust("@rock", [2.2, 1.2, -3.95], colors=("#a0a0a0", "#8a847b"), n=8, speed=1.3),
            ],
        },
    )

    # 34 — hero kneels and ties the paper point back on
    hero34 = [2.25, 0.0, -3.35]
    mira34 = [3.15, 0.0, -3.35]
    star34 = [2.72, 0.68, -3.12]
    sb.add_shot(
        "34", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=47,
        figs={
            "mira": {"at": mira34, "facing": 15, "look": [2.72, 0.7, -3.12]},
            "hero": {"at": hero34, "facing": -30, "look": [2.72, 0.62, -3.1]},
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
                {"kind": "reach", "f": "@tied-10", "len": 22, "side": "r", "target": [2.64, 0.47, -3.08]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@paper", "len": 20},
                {"kind": "expr", "f": "@tied+6", "expr": "sad"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.98, 1.68, 2.15], [2.66, 0.92, -3.28], 47,
                        [0.98, 1.66, 1.98], [2.66, 0.94, -3.28], 46.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.75, 0.02, -2.65], lit=True),
                star_full(path=[
                    bkey(0, star34, hidden=True),
                    bkey("@tied-1", star34, hidden=True),
                    bkey("@tied", star34, hidden=False),
                    bkey("end", star34, hidden=False),
                ]),
                star_torn(path=[
                    bkey(0, star34, hidden=False),
                    bkey("@tied-1", star34, hidden=False),
                    bkey("@tied", star34, hidden=True),
                    bkey("end", star34, hidden=True),
                ]),
                star_point(path=[
                    bkey(0, [2.42, 0.58, -2.99], hidden=False),
                    bkey("@tied-4", [2.64, 0.47, -3.08], ease="inOut", hidden=False),
                    bkey("@tied", [2.72, 0.392, -3.12], ease="cubicOut", hidden=False),
                    bkey("@tied+1", [2.72, 0.392, -3.12], hidden=True),
                    bkey("end", [2.72, 0.392, -3.12], hidden=True),
                ]),
                rock_prop([bkey(0, [3.9, 0.2, -4.0], hidden=False), bkey("end", [3.9, 0.2, -4.0], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [1.3, 0.1, -4.6], hidden=False), bkey("end", [1.3, 0.1, -4.6], hidden=False)], variant=1, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [1.85, 1.1, -2.3], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("hero", [2.2, 1.5, -1.9], color="#cfe0ff", i=0.7, reach=4.8, flicker=0.03),
                rim_fixed("mira", [2.8, 1.1, -2.4], color="#ffcf9a", i=1.15, reach=4.6, flicker=0.05),
                rim_fixed("mira", [3.0, 1.55, -2.1], color="#cfe0ff", i=0.55, reach=4.4, flicker=0.03),
            ],
            "bursts": [dust("@tied", [2.7, 0.6, -3.1], colors=WARM, n=6, speed=0.8)],
        },
    )

    # 35 — "I'm sorry," I said. Mira smiled through tears and hugged me.
    sb.add_shot(
        "35", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=46,
        figs={
            "mira": {"at": [3.15, 0.0, -3.35], "facing": 62, "look": [2.5, 0.95, -3.35]},
            "hero": {"at": [2.35, 0.0, -3.35], "facing": -62, "look": [3.05, 0.95, -3.35]},
        },
        acts={
            "hero": [
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "talk", "f": 0, "len": "@smiled"},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@smiled", "expr": "happy"},
                {"kind": "lean", "f": "@hugged-4", "len": 30},
                {"kind": "reach", "f": "@hugged-2", "len": 30, "side": "r", "target": [2.82, 0.95, -3.45]},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "sniff", "f": 0, "len": 30},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@smiled", "expr": "happy"},
                {"kind": "nod", "f": "@smiled", "n": 2},
                {"kind": "lean", "f": "@hugged-4", "len": 30},
                {"kind": "lift", "f": "@hugged-2", "len": 42},
            ],
        },
        sub_shots=subs("two_shot", "reaction_closeup", "two:hero,mira", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([2.78, 1.42, 1.35], [2.78, 0.90, -3.35], 48.5,
                        [2.78, 1.38, 0.95], [2.78, 0.92, -3.35], 48),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([2.1, 0.02, -2.9], lit=True),
                star_full(at=[2.88, 0.74, -3.08]),
                rock_prop([bkey(0, [3.9, 0.2, -4.0], hidden=False), bkey("end", [3.9, 0.2, -4.0], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [1.3, 0.1, -4.6], hidden=False), bkey("end", [1.3, 0.1, -4.6], hidden=False)], variant=1, scale=1.2),
            ],
            "rims": [
                rim_fixed("hero", [2.05, 1.1, -2.2], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("hero", [2.3, 1.4, -1.9], color="#cfe0ff", i=0.7, reach=4.8, flicker=0.03),
                rim_fixed("mira", [2.75, 1.1, -2.3], color="#ffcf9a", i=1.15, reach=4.6, flicker=0.05),
                rim_fixed("mira", [3.0, 1.4, -2.1], color="#cfe0ff", i=0.55, reach=4.4, flicker=0.03),
            ],
        },
    )

    # 36 — hero lifts the lantern high and carries Mira out through falling rocks
    hero36 = [[1.2, 0.0, -2.8], [1.2, 0.0, -1.2], [1.2, 0.0, -0.2]]
    mira36 = [[1.58, 0.0, -2.72], [1.58, 0.56, -1.12], [1.58, 0.56, -0.12]]
    sb.add_shot(
        "36", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=62,
        figs={
            "hero": {
                "at": hero36[0], "facing": 0, "look": [1.35, 1.5, 3.0],
                "keys": [{"f": 0, "at": hero36[0], "facing": 0, "ease": "inOut"},
                         {"f": "@carried", "at": hero36[1], "facing": 0, "ease": "inOut"},
                         {"f": "end", "at": hero36[2], "facing": 0}],
            },
            "mira": {
                "at": mira36[0], "facing": 0, "look": [1.35, 1.45, 3.0],
                "keys": [{"f": 0, "at": mira36[0], "facing": 0, "ease": "inOut"},
                         {"f": "@carried", "at": mira36[1], "facing": 0, "ease": "inOut"},
                         {"f": "end", "at": mira36[2], "facing": 0}],
            },
        },
        acts={
            "hero": [
                {"kind": "pose", "f": 0, "len": 9999, "joints": CARRY},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@carried", "expr": "happy"},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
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
                    bkey(0, [0.75, 1.20, -2.64], ease="inOut", hidden=False),
                    bkey("@carried", [0.75, 1.20, -1.04], ease="inOut", hidden=False),
                    bkey("end", [0.75, 1.20, -0.04], hidden=False),
                ], lit=True),
                star_full(path=[
                    bkey(0, [1.74, 0.66, -2.5], ease="inOut", hidden=False),
                    bkey("@carried", [1.74, 1.22, -0.9], ease="inOut", hidden=False),
                    bkey("end", [1.74, 1.22, 0.1], hidden=False),
                ]),
                rock_prop([
                    bkey(0, [-0.15, 3.4, -1.6], hidden=False),
                    bkey("@carried+2", [-0.15, 3.3, -1.6], ease="linear", hidden=False),
                    bkey("@carried+8", [-0.15, 0.15, -1.6], ease="expoIn", hidden=False),
                    bkey("end", [-0.15, 0.15, -1.6], hidden=False),
                ], variant=0, scale=1.3),
                rock_prop([
                    bkey(0, [2.55, 3.5, -0.6], hidden=False),
                    bkey("@falling-8", [2.55, 3.3, -0.6], ease="linear", hidden=False),
                    bkey("@falling", [2.55, 0.15, -0.6], ease="expoIn", hidden=False),
                    bkey("end", [2.55, 0.15, -0.6], hidden=False),
                ], variant=1, scale=1.3),
                rock_prop([
                    bkey(0, [2.4, 3.2, -2.6], hidden=False),
                    bkey("@rocks-8", [2.4, 3.0, -2.6], ease="linear", hidden=False),
                    bkey("@rocks", [2.4, 0.15, -2.6], ease="expoIn", hidden=False),
                    bkey("end", [2.4, 0.15, -2.6], hidden=False),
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
                dust("@carried+8", [-0.15, 0.9, -1.55], colors=GRAY, n=9, speed=1.8),
                dust("@falling", [2.55, 0.9, -0.55], colors=("#a0a0a0", "#8a847b"), n=9, speed=1.8),
                dust("@rocks", [2.4, 0.9, -2.55], colors=GRAY, n=9, speed=1.6),
            ],
        },
    )

    # 37 — Dad and the neighbors see hero carry Mira out of the collapsing mine
    hero37 = [0.45, 0.0, 0.65]
    mira37 = [0.883, 0.58, 0.711]
    star37 = [0.994, 0.86, 0.928]
    lan37 = [0.014, 1.24, 0.853]
    sb.add_shot(
        "37", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad", shot="wide", fov=54,
        figs={
            "hero": {"at": hero37, "facing": -8, "look": [0.55, 1.35, 6.5]},
            "mira": {"at": mira37, "facing": -8, "look": [0.55, 1.3, 6.5]},
            "dad": {"at": [-0.66, 0.0, 0.15], "facing": -18, "look": [0.45, 1.25, 0.65]},
            "nb1": {"at": [0.05, 0.0, 0.7], "facing": -10, "look": [0.45, 1.25, 0.65]},
            "elder": {"at": [1.52, 0.0, 0.05], "facing": 16, "look": [0.45, 1.25, 0.65]},
        },
        acts={
            "hero": [
                {"kind": "pose", "f": 0, "len": 9999, "joints": CARRY},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@saw+10", "expr": "happy"},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@out", "expr": "happy"},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
            "dad": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lean", "f": "@saw", "len": 26},
                {"kind": "expr", "f": "@saw", "expr": "shock"},
                {"kind": "armsUp", "f": "@carry", "len": 24},
                {"kind": "expr", "f": "@out", "expr": "happy"},
            ],
            "nb1": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": "@saw+4", "len": 20},
                {"kind": "armsUp", "f": "@out", "len": 22},
            ],
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [1.06, 2.23, 0.038]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "nod", "f": "@saw", "n": 2},
                {"kind": "expr", "f": "@out", "expr": "happy"},
            ],
        },
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad", az_a=-10, az_b=8, el_a=7, el_b=4,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.6, 1.86, 6.9], [0.62, 1.08, 0.55], 54,
                        [0.6, 1.84, 6.65], [0.62, 1.10, 0.55], 53),
            "tags": ["_scene", "airborne:mira@0-end"],
            "blockProps": [
                lantern_static(lan37, lit=True),
                lantern_static([1.06, 1.42, 0.038], lit=True),
                star_full(at=star37),
                rock_prop([bkey(0, [-2.05, 0.15, -1.5], hidden=False), bkey("end", [-2.05, 0.15, -1.5], hidden=False)], variant=0, scale=1.3),
                rock_prop([bkey(0, [3.05, 0.15, -1.35], hidden=False), bkey("end", [3.05, 0.15, -1.35], hidden=False)], variant=1, scale=1.3),
                rock_prop([bkey(0, [3.1, 0.7, -1.7], hidden=False), bkey("end", [3.1, 0.7, -1.7], hidden=False)], variant=2, scale=1.2),
                rock_prop([
                    bkey(0, [2.4, 3.2, -1.0], hidden=False),
                    bkey("@collapsing-8", [2.4, 3.0, -1.0], ease="linear", hidden=False),
                    bkey("@collapsing", [2.4, 0.2, -1.0], ease="expoIn", hidden=False),
                    bkey("end", [2.4, 0.2, -1.0], hidden=False),
                ], variant=0, scale=1.4),
            ],
            "rims": [
                rim_fixed("hero", [0.45, 1.6, 1.5], color="#ffd9a0", i=1.2, reach=5.5, flicker=0.07),
                rim_fixed("hero", [0.4, 1.75, 1.9], color="#cfe0ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("mira", [0.9, 1.5, 1.6], color="#ffd9a0", i=1.1, reach=5.2, flicker=0.06),
                rim_fixed("crowd", [0.5, 1.9, 3.0], color="#cfe0ff", i=0.95, reach=9.0, flicker=0.03),
                rim_fixed("crowd", [-0.3, 1.7, 2.2], color="#ffcf9a", i=0.7, reach=7.0, flicker=0.05),
            ],
            "bursts": [
                dust("@collapsing", [2.4, 1.0, -1.0], colors=GRAY, n=10, speed=1.8),
                dust("@mine", [1.5, 2.6, -2.0], colors=("#8c8c8c", "#6f6d68"), n=9, speed=1.6),
            ],
        },
    )

    # 38 — the whole town raises their lanterns and lights the way home
    town38 = [
        ("dad", [-0.42, 0.0, 0.9], -6, 1.30),
        ("nb7", [1.64, 0.0, 0.9], 8, 1.24),
        ("nb1", [-0.88, 0.0, 0.3], -8, 1.26),
        ("nb4", [1.38, 0.0, 0.3], 8, 1.18),
        ("nb5", [-1.38, 0.0, -0.15], -8, 1.26),
        ("elder", [-0.14, 0.0, -0.15], -4, 1.30),
    ]

    def _lan_low_high(at, fc, hi):
        return (hp(at, fc, y=0.18, fwd=0.24, right=0.40), hp(at, fc, y=hi, fwd=0.24, right=0.40))

    hero38 = [0.32, 0.0, 0.95]
    lo_h, hi_h = _lan_low_high(hero38, 0, 1.32)
    props38 = [
        lantern_path([
            bkey(0, lo_h, hidden=False),
            bkey("@raised-12", lo_h, hidden=False),
            bkey("@raised", hi_h, ease="cubicOut", hidden=False),
            bkey("end", hi_h, hidden=False),
        ], lit=True),
        star_full(at=[0.82, 1.05, 1.15]),
    ]
    acts38 = {
        "hero": [
            {"kind": "reach", "f": "@raised-9", "len": 9999, "side": "r", "target": [hi_h[0], hi_h[1] + 0.81, hi_h[2]]},
            {"kind": "expr", "f": 0, "expr": "happy"},
            {"kind": "nod", "f": "@home", "n": 2},
        ],
        "mira": [
            {"kind": "armsCrossed", "f": 0, "len": 9999},
            {"kind": "expr", "f": 0, "expr": "happy"},
            {"kind": "nod", "f": "@lit", "n": 2},
        ],
    }
    fig38 = {
        "hero": {"at": hero38, "facing": 0, "look": [0.35, 1.25, 8.0]},
        "mira": {"at": [0.78, 0.0, 0.95], "facing": 5, "look": [0.35, 1.25, 8.0]},
    }
    for fid, at, fc, hi in town38:
        lo, h = _lan_low_high(at, fc, hi)
        props38.append(lantern_path([
            bkey(0, lo, hidden=False),
            bkey("@raised-12", lo, hidden=False),
            bkey("@raised", h, ease="cubicOut", hidden=False),
            bkey("end", h, hidden=False),
        ], lit=True))
        fig38[fid] = {"at": at, "facing": fc, "look": [0.35, 1.25, 8.0]}
        acts38[fid] = [
            {"kind": "reach", "f": "@raised-9", "len": 9999, "side": "r", "target": [h[0], h[1] + 0.81, h[2]]},
            {"kind": "expr", "f": 0, "expr": "happy"},
            {"kind": "nod", "f": "@home", "n": 2},
        ]
    acts38["nb1"].append({"kind": "nod", "f": "@lit", "n": 2})
    acts38["elder"].insert(2, {"kind": "nod", "f": "@raised", "n": 2})

    sb.add_shot(
        "38", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad", shot="wide", fov=57,
        figs=fig38,
        acts=acts38,
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad", az_a=-8, az_b=8, el_a=8, el_b=4,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.55, 2.30, 8.2], [0.55, 1.12, 0.7], 58,
                        [0.55, 2.26, 7.88], [0.55, 1.14, 0.7], 57.5),
            "tags": ["_scene"],
            "blockProps": props38,
            "rims": [
                rim_fixed("hero", [0.35, 1.65, 1.9], color="#ffd9a0", i=1.25, reach=5.5, flicker=0.07,
                          keys=[[0, 0.9], ["@lit", 1.25]]),
                rim_fixed("hero", [0.3, 1.8, 2.3], color="#cfe0ff", i=0.75, reach=5.5, flicker=0.03),
                rim_fixed("mira", [0.85, 1.6, 2.0], color="#ffd9a0", i=1.15, reach=5.4, flicker=0.06,
                          keys=[[0, 0.85], ["@lit", 1.15]]),
                rim_fixed("crowd", [0.35, 2.2, 4.2], color="#cfe0ff", i=1.05, reach=10.0, flicker=0.03),
                rim_fixed("crowd", [0.3, 2.0, 3.0], color="#ffcf9a", i=0.95, reach=8.0, flicker=0.05,
                          keys=[[0, 0.75], ["@lit", 1.1]]),
            ],
            "bursts": [
                dust("@lit", [0.35, 1.5, 1.1], colors=WARM, n=12, speed=1.2),
            ],
        },
    )

    # 39 — "In this town, a lantern only burns for the truth."
    hero39 = [0.63, 0.0, 1.53]
    lan39_lo = [0.248, 0.50, 1.868]
    lan39_hi = [0.248, 1.10, 1.868]
    sb.add_shot(
        "39", set_name="mine-road-night", cut=True, subject="group:hero,mira,elder", shot="two_shot", fov=48,
        figs={
            "hero": {"at": hero39, "facing": -4, "look": [1.0, 1.45, 7.5]},
            "mira": {"at": [1.52, 0.0, 1.53], "facing": 5, "look": [1.0, 1.45, 7.5]},
            "elder": {"at": [2.0, 0.0, 1.85], "facing": 12, "look": [1.2, 1.5, 7.5]},
            "dad": {"at": [0.05, 0.0, 1.3], "facing": -8, "look": [1.0, 1.45, 7.5]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@lantern-9", "len": 9999, "side": "r", "target": [0.248, 1.91, 1.868]},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "mira": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [2.48, 1.91, 2.05]},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "dad": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": "@truth", "n": 2}],
        },
        sub_shots=subs("two_shot", "medium", "group:hero,mira,elder", az_a=-7, az_b=7, el_a=4, el_b=3,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([0.93, 1.64, 8.3], [1.28, 1.05, 1.7], 50,
                        [0.93, 1.62, 8.05], [1.28, 1.07, 1.7], 49.5),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, lan39_lo, hidden=False),
                    bkey("@lantern-9", lan39_lo, hidden=False),
                    bkey("@lantern", lan39_hi, ease="cubicOut", hidden=False),
                    bkey("end", lan39_hi, hidden=False),
                ], lit=True),
                lantern_static([2.48, 1.10, 2.05], lit=True),
                star_full(at=[1.54, 1.05, 1.78]),
            ],
            "rims": [
                rim_fixed("hero", [0.45, 1.5, 2.6], color="#ffd9a0", i=1.2, reach=4.8, flicker=0.07),
                rim_fixed("hero", [0.7, 1.7, 3.0], color="#cfe0ff", i=0.7, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.55, 1.5, 2.6], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("mira", [1.6, 1.65, 3.0], color="#cfe0ff", i=0.65, reach=5.0, flicker=0.03),
                rim_fixed("elder", [2.4, 1.5, 2.7], color="#ffd9a0", i=1.15, reach=4.8, flicker=0.06),
                rim_fixed("crowd", [1.2, 1.85, 4.0], color="#cfe0ff", i=0.95, reach=7.5, flicker=0.03),
                rim_fixed("crowd", [1.0, 1.7, 3.4], color="#ffcf9a", i=0.8, reach=7.0, flicker=0.05),
            ],
        },
    )

    # 40 — "My lantern stayed dark until I told the truth."
    hero40 = [0.78, 0.0, 1.5]
    lan40 = [0.22, 1.18, 1.68]
    sb.add_shot(
        "40", set_name="mine-road-night", cut=True, subject="group:hero,mira,elder", shot="two_shot", fov=45,
        figs={
            "hero": {"at": hero40, "facing": -4, "look": [1.2, 1.45, 7.0]},
            "mira": {"at": [1.55, 0.0, 1.5], "facing": 4, "look": [1.2, 1.45, 7.0]},
            "elder": {"at": [2.02, 0.0, 1.95], "facing": 12, "look": [1.2, 1.45, 7.0]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [0.22, 1.99, 1.68]},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lean", "f": "@told-4", "len": 18},
                {"kind": "expr", "f": "@truth", "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "mira": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
            "elder": [
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [2.41, 1.91, 2.29]},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@truth", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "reaction_closeup", "group:hero,mira,elder", az_a=-7, az_b=7, el_a=4, el_b=3,
                       subj_b="two:hero,mira"),
        raw={
            "cam": cam2([1.6, 1.45, 7.9], [1.38, 0.95, 1.5], 49,
                        [1.59, 1.44, 7.75], [1.38, 0.96, 1.5], 48.7),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, lan40, hidden=False),
                    bkey("@truth", lan40, hidden=True),
                    bkey("end", lan40, hidden=True),
                ], lit=False),
                lantern_path([
                    bkey(0, lan40, hidden=True),
                    bkey("@truth", lan40, hidden=False),
                    bkey("end", lan40, hidden=False),
                ], lit=True),
                flame_prop([
                    bkey(0, [0.22, 1.38, 1.89], hidden=True),
                    bkey("@truth", [0.22, 1.38, 1.89], hidden=False),
                    bkey("end", [0.22, 1.38, 1.89], hidden=False),
                ], scale=1.8),
                lantern_static([2.41, 1.10, 2.29], lit=True),
                star_full(at=[1.55, 1.06, 1.78]),
            ],
            "rims": [
                rim_fixed("hero", [0.4, 1.5, 1.9], color="#ffd9a0", i=1.0, reach=4.8, flicker=0.08,
                          keys=[[0, 0.12], ["@truth", 1.35]]),
                rim_fixed("hero", [1.0, 1.7, 2.6], color="#cfe0ff", i=0.8, reach=5.0, flicker=0.03),
                rim_fixed("mira", [1.55, 1.5, 2.5], color="#ffd9a0", i=1.0, reach=4.8, flicker=0.06,
                          keys=[[0, 0.7], ["@truth", 1.15]]),
                rim_fixed("mira", [1.6, 1.65, 2.9], color="#cfe0ff", i=0.75, reach=5.0, flicker=0.03),
                rim_fixed("elder", [2.4, 1.5, 2.7], color="#ffd9a0", i=1.1, reach=4.8, flicker=0.06),
                rim_fixed("crowd", [1.2, 1.8, 3.6], color="#cfe0ff", i=0.85, reach=7.0, flicker=0.03),
            ],
            "bursts": [
                dust("@truth", [0.22, 1.55, 1.84], colors=WARM, n=10, speed=1.2),
            ],
        },
    )
