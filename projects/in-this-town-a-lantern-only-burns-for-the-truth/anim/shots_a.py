from itt_helpers import *


def add(sb):
    # 01 — hook: the rule beside the lit porch lantern and the full paper star
    sb.add_shot(
        "01", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=42.5,
        figs={
            "hero": {"at": [3.55, 0.0, 3.05], "facing": -50, "look": [4.05, 1.55, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@lantern-6", "len": 20, "side": "l", "target": [4.5, 1.55, 2.9]},
                {"kind": "nod", "f": "@lantern+12", "n": 2},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-10, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.05, 1.64, 8.4], [4.08, 1.34, 3.05], 42.5,
                        [4.06, 1.63, 8.02], [4.08, 1.35, 3.05], 41.5),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=True),
            ],
            "rims": [
                rim_fixed("hero", [4.4, 1.75, 5.5], color="#ffe0b0", i=1.15, reach=5.5, flicker=0.05),
                rim_fixed("hero", [3.2, 1.75, 5.5], color="#cfe0ff", i=0.5, reach=5.5, flicker=0.03),
                rim_fixed("hero", [4.0, 2.3, 3.6], color="#fff0c0", i=0.9, reach=3.6, flicker=0.04),
                rim_fixed("hero", [4.5, 1.5, 3.1], color="#ffcf7a", i=1.3, reach=4.0, flicker=0.06,
                          keys=[[0, 0.75], ["@lantern", 1.6], ["@lantern+12", 1.15]]),
            ],
            "bursts": [dust("@lantern", [4.5, 1.55, 2.82], colors=WARM, n=8, speed=1.0)],
        },
    )

    # 02 — Dad comes home and the hero lights the porch lantern
    sb.add_shot(
        "02", set_name="home-dusk", cut=True, subject="two:hero,dad", shot="two_shot", fov=43,
        figs={
            "hero": {"at": [3.68, 0.0, 2.95], "facing": -46, "look": [4.0, 1.5, 8.0]},
            "dad": {"at": [2.95, 0.0, 3.05], "facing": -30, "look": [3.5, 1.5, 8.0],
                    "keys": [{"f": 0, "at": [2.62, 0.0, 3.18], "facing": -70, "look": [3.5, 1.5, 7.9]},
                             {"f": 18, "at": [2.84, 0.0, 3.13], "facing": -70, "look": [3.5, 1.5, 7.9]},
                             {"f": 26, "at": [2.95, 0.0, 3.05], "facing": -30, "look": [3.5, 1.5, 8.0]},
                             {"f": "end", "at": [2.95, 0.0, 3.05], "facing": -30, "look": [3.5, 1.5, 8.0]}]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@lit-8", "len": 30, "side": "l", "target": [4.52, 1.56, 2.86]},
                {"kind": "talk", "f": "@lit-9", "len": 9999},
                {"kind": "nod", "f": "@lit+12", "n": 2},
            ],
            "dad": [
                {"kind": "talk", "f": 0, "len": 20, "amt": 0},
                {"kind": "wave", "f": "@lit+4", "len": 24, "side": "r"},
                {"kind": "nod", "f": "@lit+16", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,dad", az_a=-10, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.40, 1.66, 8.9], [3.45, 1.30, 3.15], 43,
                        [3.40, 1.65, 8.5], [3.45, 1.31, 3.15], 42.2),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, LANTERN_STAND, hidden=True), bkey("@lit", LANTERN_STAND, hidden=False)], lit=True),
            ],
            "rims": [
                rim_fixed("hero", [4.4, 1.75, 5.6], color="#ffe0b0", i=1.15, reach=5.5, flicker=0.05,
                          keys=[[0, 0.2], ["@lit", 1.2]]),
                rim_fixed("dad", [3.0, 1.75, 5.7], color="#ffd9a8", i=0.95, reach=5.2, flicker=0.04),
                rim_fixed("hero", [3.5, 1.75, 5.6], color="#cfe0ff", i=0.5, reach=5.5, flicker=0.03),
                rim_fixed("hero", [4.5, 1.5, 3.1], color="#ffcf7a", i=1.5, reach=4.2, flicker=0.06,
                          keys=[[0, 0.08], ["@lit", 1.5]]),
            ],
            "bursts": [dust("@lit", [4.5, 1.5, 2.8], colors=WARM, n=10, speed=1.5)],
        },
    )

    # 03 — Mira hangs the paper star beside the lantern
    sb.add_shot(
        "03", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="medium", fov=45,
        figs={
            "mira": {"at": [3.42, 0.0, 3.45], "facing": -34, "look": [4.0, 2.02, 4.05]},
            "hero": {"at": [2.82, 0.0, 3.20], "facing": -32, "look": [3.9, 1.62, 8.0]},
        },
        acts={
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@hung-14", "len": 26, "side": "r", "target": [4.02, 2.02, 3.36]},
                {"kind": "nod", "f": "@hung+14", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@hung+12", "n": 2},
            ],
        },
        sub_shots=subs("medium", "closeup", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.50, 1.66, 8.3], [3.55, 1.42, 3.08], 45,
                        [3.50, 1.65, 7.98], [3.55, 1.43, 3.08], 44),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=True),
                star_full(path=[bkey(0, [4.04, 1.88, 3.38]),
                                bkey("@hung-6", [4.05, 1.98, 3.22]),
                                bkey("@hung+4", [4.0, 2.38, 3.10], ease="cubicOut"),
                                bkey("end", STAR)]),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("mira", [4.4, 1.78, 5.7], color="#ffe0b0", i=1.05, reach=5.5, flicker=0.05),
                rim_fixed("hero", [4.3, 1.78, 5.7], color="#ffd9a8", i=0.95, reach=5.5, flicker=0.04),
                rim_fixed("mira", [3.2, 1.75, 5.6], color="#cfe0ff", i=0.5, reach=5.5, flicker=0.03),
                rim_fixed("mira", [4.0, 2.3, 3.7], color="#fff0c0", i=0.9, reach=3.6, flicker=0.04),
            ],
            "bursts": [dust("@hung+4", [4.0, 2.34, 3.2], colors=WARM, n=8, speed=1.0)],
        },
    )

    # 04 — the promise: nobody crosses the porch guard line
    sb.add_shot(
        "04", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=44,
        figs={
            "hero": {"at": [3.24, 0.0, 3.05], "facing": -22, "look": [3.9, 1.45, 8.0]},
            "mira": {"at": [3.92, 0.0, 3.30], "facing": 20, "look": [3.9, 1.45, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@guard-8", "len": 26, "side": "l", "target": [4.0, 2.04, 3.2]},
                {"kind": "nod", "f": "@guard+4", "n": 2},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "nod", "f": "@guard+10", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.86, 1.64, 7.8], [3.88, 1.47, 3.05], 44,
                        [3.86, 1.63, 7.5], [3.88, 1.48, 3.05], 42.8),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=True),
                star_full(),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("hero", [3.7, 1.75, 5.5], color="#ffe0b0", i=1.1, reach=5.5, flicker=0.05),
                rim_fixed("hero", [3.0, 1.75, 5.5], color="#cfe0ff", i=0.5, reach=5.5, flicker=0.03),
                rim_fixed("mira", [4.55, 1.6, 3.2], color="#fff0c0", i=0.85, reach=4.0, flicker=0.04),
            ],
            "bursts": [dust("@guard", [3.98, 2.05, 3.22], colors=WARM, n=7, speed=0.8)],
        },
    )

    # 05 — the porch shutter bangs and the hero jumps
    sb.add_shot(
        "05", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {
            "at": [2.90, 0.0, 2.35], "facing": -24, "look": [2.95, 1.48, 7.5],
            "keys": [
                {"f": 0, "at": [2.92, 0.0, 2.35], "facing": -24, "look": [3.0, 1.48, 7.5]},
                {"f": "@banged-2", "at": [2.92, 0.0, 2.35], "facing": -24, "look": [3.0, 1.48, 7.5]},
                {"f": "@banged+3", "at": [2.74, 0.0, 2.46], "facing": -14, "look": [1.1, 1.62, 8.0]},
                {"f": "@banged+10", "at": [2.72, 0.0, 2.48], "facing": -18, "look": [0.9, 1.6, 8.0]},
                {"f": "@banged+20", "at": [2.80, 0.0, 2.40], "facing": -22, "look": [2.9, 1.5, 8.0]},
                {"f": "end", "at": [2.86, 0.0, 2.36], "facing": -24, "look": [2.95, 1.48, 7.5]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "panicJump", "f": "@banged-1", "len": 8},
                {"kind": "shrug", "f": "@banged+14", "len": 18},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([2.98, 1.58, 6.65], [2.32, 1.42, 2.22], 46,
                        [2.98, 1.57, 6.4], [2.34, 1.43, 2.22], 45.3),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=True),
                star_full(),
                cord_prop(),
                shutter_prop(scale=1.15),
            ],
            "rims": [
                rim_fixed("hero", [2.95, 1.72, 5.2], color="#ffe0b0", i=1.05, reach=5.2, flicker=0.05),
                rim_fixed("hero", [2.15, 1.68, 5.0], color="#cfe0ff", i=0.5, reach=5.2, flicker=0.03),
                rim_fixed("hero", [1.6, 1.75, 3.2], color="#ffe3c0", i=0.95, reach=4.0, flicker=0.04),
            ],
            "bursts": [dust("@banged+2", [1.55, 1.6, 1.55], colors=("#d8b48a", "#b98f62", "#f0d0a8"), n=10, speed=1.5)],
        },
    )

    # 06 — the hero swats the lantern and it dies
    sb.add_shot(
        "06", set_name="home-dusk", cut=True, subject="hero", shot="low_angle", fov=46,
        figs={"hero": {
            "at": [3.70, 0.0, 2.96], "facing": -38, "look": [4.05, 1.55, 8.0],
            "keys": [
                {"f": 0, "at": [3.70, 0.0, 2.96], "facing": -36, "look": [4.05, 1.55, 8.0]},
                {"f": "@struck-3", "at": [3.70, 0.0, 2.96], "facing": -36, "look": [4.05, 1.55, 8.0]},
                {"f": "@struck+2", "at": [3.50, 0.0, 2.70], "facing": -48, "look": [4.3, 1.45, 8.0]},
                {"f": "@died+2", "at": [3.60, 0.0, 2.88], "facing": -38, "look": [4.05, 1.55, 8.0]},
                {"f": "end", "at": [3.62, 0.0, 2.90], "facing": -38, "look": [4.05, 1.55, 8.0]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "knock", "f": "@struck-2", "len": 8, "n": 2, "every": 6, "side": "l", "target": [4.3, 1.35, 2.68]},
                {"kind": "sigh", "f": "@died+1", "len": 16},
                {"kind": "headShake", "f": "@died+6", "len": 14},
            ],
        },
        sub_shots=subs("low_angle", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.28, 1.62, 8.2], [3.92, 1.25, 2.86], 46,
                        [4.28, 1.61, 7.95], [3.92, 1.26, 2.86], 45.2),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, LANTERN_STAND),
                              bkey("@struck-2", LANTERN_STAND),
                              bkey("@struck+1", LANTERN_STAND, rot=[0, 0, 16], ease="expoOut"),
                              bkey("@struck+8", LANTERN_STAND, rot=[0, 0, -12]),
                              bkey("@struck+16", LANTERN_STAND, rot=[0, 0, 8]),
                              bkey("@died", LANTERN_STAND, hidden=True)], lit=True),
                lantern_path([bkey(0, LANTERN_STAND, hidden=True),
                              bkey("@died", LANTERN_STAND, hidden=False)], lit=False),
                smoke_prop([bkey(0, [4.5, 1.72, 2.55], hidden=True),
                            bkey("@died", [4.5, 1.72, 2.55], hidden=False),
                            bkey("end", [4.44, 2.2, 2.52])]),
                star_full(),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("hero", [4.0, 1.75, 5.5], color="#ffe0b0", i=1.0, reach=5.2, flicker=0.05),
                rim_fixed("hero", [3.2, 1.75, 5.5], color="#cfe0ff", i=0.5, reach=5.2, flicker=0.03),
                rim_fixed("hero", [4.5, 1.55, 3.1], color="#ffcf7a", i=1.4, reach=4.2, flicker=0.07,
                          keys=[[0, 1.0], ["@struck", 1.6], ["@died-4", 1.2], ["@died", 0.12]]),
                rim_fixed("hero", [4.0, 2.3, 3.6], color="#fff0c0", i=0.8, reach=3.6, flicker=0.04),
            ],
            "bursts": [dust("@died", [4.5, 1.5, 2.7], colors=GRAY, n=8, speed=1.0)],
        },
    )

    # 07 — the top point tears off the star and falls
    sb.add_shot(
        "07", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {
            "at": [3.18, 0.0, 2.92], "facing": -16, "look": [4.05, 1.35, 4.2],
            "keys": [
                {"f": 0, "at": [3.18, 0.0, 2.92], "facing": -16, "look": [4.0, 2.26, 3.1]},
                {"f": "@tore+2", "at": [3.18, 0.0, 2.92], "facing": -16, "look": [4.02, 2.3, 3.12]},
                {"f": "@fell-8", "at": [3.18, 0.0, 2.92], "facing": -16, "look": [4.02, 2.1, 3.15]},
                {"f": "@fell-2", "at": [3.18, 0.0, 2.92], "facing": -16, "look": [4.05, 1.4, 4.1]},
                {"f": "end", "at": [3.18, 0.0, 2.92], "facing": -16, "look": [4.05, 1.35, 4.2]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@tore-10", "len": 14, "side": "l", "target": [4.02, 2.15, 3.14]},
                {"kind": "headShake", "f": "@tore+4", "len": 16},
                {"kind": "reach", "f": "@fell-8", "len": 18, "side": "l", "target": [4.08, 1.15, 3.4]},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.1, 1.72, 8.3], [3.95, 1.55, 2.95], 46,
                        [4.1, 1.7, 8.0], [3.98, 1.5, 2.95], 45.2),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_full(path=[bkey(0, STAR), bkey("@tore", STAR, hidden=True)]),
                star_torn(path=[bkey(0, STAR, hidden=True), bkey("@tore", STAR, hidden=False)]),
                star_point_big(path=[bkey(0, POINT_AT_STAR, hidden=True),
                                     bkey("@tore", POINT_AT_STAR),
                                     bkey("@fell-4", [4.0, 2.18, 3.12]),
                                     bkey("@fell+10", [4.08, 0.22, 3.42], ease="expoIn"),
                                     bkey("end", [4.08, 0.22, 3.42])], k=1.6),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("hero", [3.8, 1.78, 5.4], color="#ffe0b0", i=1.05, reach=5.2, flicker=0.05),
                rim_fixed("hero", [2.8, 1.7, 5.3], color="#cfe0ff", i=0.5, reach=5.2, flicker=0.03),
                rim_fixed("hero", [4.0, 2.3, 3.65], color="#ffe9b0", i=0.95, reach=3.8, flicker=0.04,
                          keys=[[0, 0.9], ["@tore", 0.6], ["@fell+8", 0.15]]),
            ],
            "bursts": [
                dust("@tore", [4.02, 2.28, 3.12], colors=WARM, n=12, speed=1.6),
                dust("@fell+10", [4.08, 0.25, 3.42], colors=WARM, n=10, speed=1.3),
            ],
        },
    )

    # 08 — the hero catches the falling point in his left hand (clear of his face)
    sb.add_shot(
        "08", set_name="home-dusk", cut=True, subject="hero", shot="medium", fov=46,
        figs={"hero": {
            "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.4, 1.6, 6.0],
            "keys": [
                {"f": 0, "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.30, 1.92, 4.35]},
                {"f": "@caught-2", "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.48, 1.74, 4.32]},
                {"f": "@caught", "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.66, 1.50, 4.45]},
                {"f": "@caught+8", "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.66, 1.45, 4.40]},
                {"f": "@caught+16", "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.40, 1.60, 5.0]},
                {"f": "@caught+28", "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.42, 1.66, 5.6]},
                {"f": "end", "at": [4.02, 0.0, 3.50], "facing": -22, "look": [4.40, 1.62, 6.0]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "pose", "f": 0, "len": "@caught", "eout": 7,
                 "joints": {"r_arm": [0.0, 0.0, 0.0], "r_elbow": -1.5,
                            "l_arm": [0.0, 0.0, 0.0], "l_elbow": -1.5}},
                {"kind": "pose", "f": "@caught+1", "len": 9999, "ein": 7,
                 "joints": {"r_arm": [0.0, 0.0, 0.0], "r_elbow": -1.5,
                            "l_arm": [0.0, -0.9, 0.0], "l_elbow": -1.9}},
                {"kind": "nod", "f": "@caught+34", "n": 2},
            ],
        },
        sub_shots=subs("medium", "closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.30, 1.58, 7.9], [4.28, 1.30, 3.35], 46,
                        [4.30, 1.59, 7.58], [4.28, 1.34, 3.35], 45),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                star_torn(),
                lantern_static(LANTERN_STAND, lit=False),
                cord_prop(),
                star_point_big(path=[bkey(0, [4.30, 2.15, 4.05]),
                                     bkey("@caught-2", [4.55, 1.78, 3.85], ease="linear"),
                                     bkey("@caught", [4.68, 0.99, 3.48]),
                                     bkey("@caught+8", [4.67, 1.14, 3.42], ease="inOut"),
                                     bkey("end", [4.67, 1.14, 3.42])], k=1.5),
            ],
            "rims": [
                rim_fixed("hero", [4.1, 1.58, 5.4], color="#ffe0b0", i=1.05, reach=5.2, flicker=0.05),
                rim_fixed("hero", [3.6, 1.62, 5.4], color="#cfe0ff", i=0.45, reach=5.2, flicker=0.03),
                rim_fixed("hero", [3.55, 1.55, 4.75], color="#ffe9b0", i=0.6, reach=3.0, flicker=0.04),
            ],
            "bursts": [dust("@caught", [4.67, 1.00, 3.46], colors=WARM, n=10, speed=1.2)],
        },
    )

    # 09 — Mira runs up: what happened to the star?
    sb.add_shot(
        "09", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="two_shot", fov=49,
        figs={
            "mira": {"at": [2.70, 0.0, 3.02], "facing": -25, "look": [3.1, 1.46, 7.6],
                     "keys": [{"f": 0, "at": [2.16, 0.0, 2.70], "facing": -55, "look": [4.2, 1.5, 4.2]},
                              {"f": "@ran", "at": [2.38, 0.0, 2.83], "facing": -55, "look": [4.0, 1.5, 4.2]},
                              {"f": 20, "at": [2.54, 0.0, 2.94], "facing": -45, "look": [3.6, 1.48, 4.6]},
                              {"f": 28, "at": [2.62, 0.0, 3.01], "facing": -25, "look": [3.1, 1.46, 7.6]},
                              {"f": "@happened-1", "at": [2.70, 0.0, 3.02], "facing": -25, "look": [3.1, 1.46, 7.6]},
                              {"f": "end", "at": [2.70, 0.0, 3.02], "facing": -25, "look": [3.1, 1.46, 7.6]}]},
            "hero": {"at": [3.66, 0.0, 3.15], "facing": 22, "look": [3.15, 1.45, 7.6],
                     "keys": [{"f": 0, "at": [3.66, 0.0, 3.15], "facing": 22, "look": [2.85, 1.45, 4.6]},
                              {"f": 29, "at": [3.66, 0.0, 3.15], "facing": 22, "look": [2.85, 1.45, 4.6]},
                              {"f": 35, "at": [3.66, 0.0, 3.15], "facing": 22, "look": [3.15, 1.45, 7.6]},
                              {"f": "end", "at": [3.66, 0.0, 3.15], "facing": 22, "look": [3.15, 1.45, 7.6]}]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "shrug", "f": "@happened+2", "len": 20},
                {"kind": "headShake", "f": "@happened+8", "len": 18},
            ],
            "mira": [
                {"kind": "talk", "f": "@happened-8", "len": 9999},
                {"kind": "shrug", "f": "@happened-4", "len": 18},
                {"kind": "headShake", "f": "@star+6", "len": 16},
            ],
        },
        sub_shots=subs("medium", "closeup", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([2.97, 1.62, 8.2], [3.20, 1.40, 3.08], 50,
                        [2.97, 1.61, 8.05], [3.20, 1.41, 3.08], 49),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                star_torn(),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("mira", [3.0, 1.78, 5.6], color="#ffe0b0", i=1.05, reach=5.2, flicker=0.05),
                rim_fixed("hero", [4.2, 1.78, 5.6], color="#ffd9a8", i=0.95, reach=5.2, flicker=0.04),
                rim_fixed("mira", [3.6, 1.7, 5.5], color="#cfe0ff", i=0.5, reach=5.5, flicker=0.03),
                rim_fixed("hero", [3.2, 1.7, 5.5], color="#cfe0ff", i=0.45, reach=5.5, flicker=0.03),
            ],
            "bursts": [dust("@happened", [2.7, 0.25, 3.3], colors=WARM, n=8, speed=1.1)],
        },
    )

    # 10 — "The lantern never lied" — the hero looks at the dead lantern
    sb.add_shot(
        "10", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={"hero": {
            "at": [3.55, 0.0, 1.55], "facing": -28, "look": [4.05, 1.52, 7.5],
            "keys": [
                {"f": 0, "at": [3.55, 0.0, 1.55], "facing": -28, "look": [4.48, 1.42, 2.52]},
                {"f": "@lied-12", "at": [3.55, 0.0, 1.55], "facing": -28, "look": [4.48, 1.42, 2.52]},
                {"f": "@lied-2", "at": [3.55, 0.0, 1.55], "facing": -28, "look": [4.05, 1.52, 7.5]},
                {"f": "end", "at": [3.55, 0.0, 1.55], "facing": -28, "look": [4.05, 1.52, 7.5]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "shrug", "f": "@lied+1", "len": 16},
                {"kind": "headShake", "f": "@lied+6", "len": 14},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.95, 1.58, 7.0], [4.00, 1.30, 2.9], 44,
                        [3.95, 1.57, 6.72], [4.00, 1.31, 2.9], 43.2),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("hero", [4.3, 1.7, 4.8], color="#ffe0b0", i=1.05, reach=4.8, flicker=0.05),
                rim_fixed("hero", [3.3, 1.7, 4.6], color="#cfe0ff", i=0.5, reach=4.8, flicker=0.03),
            ],
        },
    )

    # 11 — the wind takes the lantern's word
    sb.add_shot(
        "11", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=44,
        figs={
            "hero": {"at": [3.29, 0.0, 3.05], "facing": -24, "look": [3.85, 1.45, 8.0]},
            "mira": {"at": [3.97, 0.0, 3.32], "facing": 20, "look": [3.85, 1.45, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "palms", "f": 28, "len": 22},
                {"kind": "headShake", "f": "@wind+14", "len": 16},
            ],
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headShake", "f": "@wind+22", "len": 16},
                {"kind": "nod", "f": "@wind+34", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.95, 1.55, 7.55], [3.88, 1.45, 3.05], 44,
                        [3.95, 1.54, 7.27], [3.88, 1.46, 3.05], 42.8),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                cord_prop(),
            ],
            "rims": [
                rim_fixed("hero", [3.8, 1.75, 5.5], color="#ffe0b0", i=1.1, reach=5.5, flicker=0.05),
                rim_fixed("mira", [4.55, 1.65, 5.5], color="#ffe0b0", i=0.95, reach=5.2, flicker=0.04),
                rim_fixed("hero", [3.0, 1.75, 5.5], color="#cfe0ff", i=0.5, reach=5.5, flicker=0.03),
                rim_fixed("mira", [3.2, 1.7, 5.5], color="#cfe0ff", i=0.45, reach=5.5, flicker=0.03),
            ],
        },
    )

    # 12 — the cold smoke curls up from the dead lantern
    sb.add_shot(
        "12", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=45,
        figs={
            "hero": {"at": [3.50, 0.0, 1.60], "facing": -30, "look": [4.2, 1.50, 7.5],
                     "keys": [
                         {"f": 0, "at": [3.50, 0.0, 1.60], "facing": -30, "look": [4.46, 1.56, 2.52]},
                         {"f": "@curled-6", "at": [3.50, 0.0, 1.60], "facing": -30, "look": [4.46, 1.62, 2.52]},
                         {"f": "@curled+2", "at": [3.50, 0.0, 1.60], "facing": -30, "look": [4.2, 1.5, 7.5]},
                         {"f": "end", "at": [3.50, 0.0, 1.60], "facing": -30, "look": [4.2, 1.5, 7.5]},
                     ]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "headShake", "f": "@curled", "len": 20},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.10, 1.35, 6.2], [4.05, 1.52, 2.85], 46,
                        [4.10, 1.36, 5.92], [4.05, 1.53, 2.85], 45.2),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                cord_prop(),
                smoke_prop([bkey(0, [4.52, 1.62, 2.58], hidden=True),
                            bkey(2, [4.52, 1.62, 2.58], hidden=False),
                            bkey("@curled", [4.50, 1.90, 2.56], ease="cubicOut"),
                            bkey("end", [4.46, 2.12, 2.52])], scale=1.05),
            ],
            "rims": [
                rim_fixed("hero", [4.25, 1.7, 4.6], color="#ffe0b0", i=1.05, reach=5.0, flicker=0.05),
                rim_fixed("hero", [3.35, 1.7, 4.8], color="#cfe0ff", i=0.5, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 13 — two matches, each spark dies
    sb.add_shot(
        "13", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={
            "hero": {"at": [3.62, 0.0, 2.95], "facing": -22, "look": [4.05, 1.42, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [4.07, 1.12, 3.21]},
                {"kind": "headShake", "f": "@two+2", "len": 16},
                {"kind": "headShake", "f": "@died+2", "len": 12},
            ],
        },
        sub_shots=subs("three_quarter", "closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.05, 1.42, 7.3], [4.05, 1.22, 3.0], 44,
                        [4.05, 1.43, 6.9], [4.05, 1.22, 3.0], 43.2),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                cord_prop(),
                match_prop([bkey(0, [4.07, 0.96, 3.21]),
                            bkey("@two", [4.07, 0.96, 3.21], hidden=True)], scale=1.6),
                match_prop([bkey(0, [4.07, 0.96, 3.21], hidden=True),
                            bkey("@two", [4.07, 0.96, 3.21], hidden=False),
                            bkey("@died+3", [4.07, 0.96, 3.21], hidden=True)], scale=1.6),
                flame_prop([bkey(0, [4.07, 1.35, 3.21], hidden=True),
                            bkey("@struck", [4.07, 1.35, 3.21], hidden=False),
                            bkey("@two", [4.07, 1.35, 3.21], hidden=True)], scale=0.95),
                flame_prop([bkey(0, [4.07, 1.35, 3.21], hidden=True),
                            bkey("@two", [4.07, 1.35, 3.21], hidden=False),
                            bkey("@spark", [4.07, 1.35, 3.21]),
                            bkey("@spark+2", [4.07, 1.37, 3.21]),
                            bkey("@spark+6", [4.07, 1.35, 3.21]),
                            bkey("@died", [4.07, 1.35, 3.21], hidden=True)], scale=0.95),
            ],
            "rims": [
                rim_fixed("hero", [3.85, 1.5, 5.3], color="#ffe2b4", i=1.0, reach=5.0, flicker=0.05),
                rim_fixed("hero", [3.3, 1.5, 5.2], color="#cfe0ff", i=0.45, reach=5.0, flicker=0.03),
                rim_fixed("hero", [4.07, 1.45, 3.4], color="#ffb04a", i=1.3, reach=3.6, flicker=0.08,
                          keys=[[0, 0.15], ["@struck", 1.15], ["@two", 1.15], ["@spark", 1.7],
                                ["@spark+4", 1.2], ["@died", 0.12]]),
            ],
            "bursts": [
                dust("@struck", [4.07, 1.38, 3.21], colors=WARM, n=8, speed=1.0),
                dust("@two", [4.07, 1.38, 3.21], colors=WARM, n=8, speed=1.0),
                dust("@died+1", [4.07, 1.4, 3.21], colors=GRAY, n=8, speed=0.9),
            ],
        },
    )

    # 14 — Mira needs the lantern to know which way is home
    sb.add_shot(
        "14", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="two_shot", fov=44,
        figs={
            "mira": {"at": [3.78, 0.0, 3.42], "facing": -14, "look": [4.18, 1.46, 7.8],
                     "keys": [{"f": 0, "at": [3.78, 0.0, 3.42], "facing": -14, "look": [3.9, 1.22, 5.7]},
                              {"f": 14, "at": [3.78, 0.0, 3.42], "facing": -14, "look": [4.0, 1.34, 6.1]},
                              {"f": "@needs-8", "at": [3.78, 0.0, 3.42], "facing": -14, "look": [4.18, 1.46, 7.8]},
                              {"f": "end", "at": [3.78, 0.0, 3.42], "facing": -14, "look": [4.18, 1.46, 7.8]}]},
            "hero": {"at": [4.93, 0.0, 3.45], "facing": 24, "look": [4.18, 1.50, 7.8],
                     "keys": [{"f": 0, "at": [4.93, 0.0, 3.45], "facing": 24, "look": [3.72, 1.45, 4.05]},
                              {"f": 24, "at": [4.93, 0.0, 3.45], "facing": 24, "look": [3.72, 1.45, 4.05]},
                              {"f": 34, "at": [4.93, 0.0, 3.45], "facing": 24, "look": [4.18, 1.50, 7.8]},
                              {"f": "end", "at": [4.93, 0.0, 3.45], "facing": 24, "look": [4.18, 1.50, 7.8]}]},
        },
        acts={
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "talk", "f": "@needs-8", "len": 9999},
                {"kind": "nod", "f": "@lantern+2", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headShake", "f": 6, "len": 18},
                {"kind": "headShake", "f": "@lantern-10", "len": 14},
            ],
        },
        sub_shots=subs("medium", "closeup", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.34, 1.62, 7.8], [4.38, 1.40, 3.15], 44,
                        [4.34, 1.61, 7.70], [4.38, 1.41, 3.15], 43.5),
            "light": HOME_L,
            "tags": ["_scene", "held_beat"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(path=[bkey(0, [3.88, 0.98, 3.64]), bkey("end", [3.88, 0.98, 3.64])]),
            ],
            "rims": [
                rim_fixed("mira", [3.7, 1.78, 5.6], color="#ffd9a8", i=1.05, reach=5.2, flicker=0.05),
                rim_fixed("hero", [4.9, 1.78, 5.6], color="#ffe0b0", i=0.95, reach=5.2, flicker=0.04),
                rim_fixed("mira", [3.1, 1.7, 5.4], color="#cfe0ff", i=0.45, reach=5.2, flicker=0.03),
                rim_fixed("mira", [3.8, 1.35, 4.1], color="#ffe9b0", i=0.75, reach=2.8, flicker=0.03),
            ],
        },
    )

    # 15 — Mira runs with the torn star; the hero chases after her
    sb.add_shot(
        "15", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="wide", fov=48,
        figs={
            "mira": {"at": [5.60, 0.0, 6.55], "facing": -68, "look": [8.4, 1.45, 8.5],
                     "keys": [{"f": 0, "at": [3.80, 0.0, 6.55], "facing": -68, "look": [6.60, 1.45, 8.5]},
                              {"f": "@ran", "at": [3.934, 0.0, 6.55], "facing": -68, "look": [6.734, 1.45, 8.5]},
                              {"f": "@chased-6", "at": [4.662, 0.0, 6.55], "facing": -68, "look": [7.462, 1.45, 8.5]},
                              {"f": "@chased", "at": [4.777, 0.0, 6.55], "facing": -68, "look": [7.577, 1.45, 8.5]},
                              {"f": "@chased+16", "at": [5.083, 0.0, 6.55], "facing": -68, "look": [7.883, 1.45, 8.5]},
                              {"f": "end", "at": [5.60, 0.0, 6.55], "facing": -68, "look": [8.4, 1.45, 8.5]}]},
            "hero": {"at": [4.80, 0.0, 7.05], "facing": -68, "look": [7.6, 1.45, 9.0],
                     "keys": [{"f": 0, "at": [3.00, 0.0, 7.05], "facing": -68, "look": [5.8, 1.45, 9.0]},
                              {"f": "@ran", "at": [3.134, 0.0, 7.05], "facing": -68, "look": [5.934, 1.45, 9.0]},
                              {"f": "@chased-6", "at": [3.862, 0.0, 7.05], "facing": -68, "look": [6.662, 1.45, 9.0]},
                              {"f": "@chased", "at": [3.977, 0.0, 7.05], "facing": -68, "look": [6.777, 1.45, 9.0]},
                              {"f": "@chased+16", "at": [4.283, 0.0, 7.05], "facing": -68, "look": [7.083, 1.45, 9.0]},
                              {"f": "end", "at": [4.80, 0.0, 7.05], "facing": -68, "look": [7.6, 1.45, 9.0]}]},
        },
        acts={
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "lift", "f": 0, "len": 9999},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "pose", "f": 0, "len": 9999, "joints": {"r_elbow": -1.5}},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:mira,hero", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([3.55, 1.56, 11.4], [3.48, 1.22, 6.6], 48,
                        [5.35, 1.56, 11.1], [5.28, 1.22, 6.6], 48),
            "light": HOME_L,
            "tags": ["_scene"],
            "blockProps": [
                star_torn(path=[bkey(0, [3.985, 0.98, 6.625]),
                                bkey("@ran", [4.119, 0.98, 6.625]),
                                bkey("@chased-6", [4.847, 0.98, 6.625]),
                                bkey("@chased", [4.962, 0.98, 6.625]),
                                bkey("@chased+16", [5.268, 0.98, 6.625]),
                                bkey("end", [5.785, 0.98, 6.625])]),
                lantern_path([bkey(0, [3.201, 0.29, 7.541]),
                              bkey("@ran", [3.335, 0.29, 7.541]),
                              bkey("@chased-6", [4.063, 0.29, 7.541]),
                              bkey("@chased", [4.178, 0.29, 7.541]),
                              bkey("@chased+16", [4.484, 0.29, 7.541]),
                              bkey("end", [5.001, 0.29, 7.541])], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [3.6, 1.65, 8.6], color="#ffd9a8", i=1.05, reach=6.0, flicker=0.04),
                rim_fixed("mira", [4.6, 1.65, 8.4], color="#ffe0b0", i=1.05, reach=6.0, flicker=0.05),
                rim_fixed("hero", [4.8, 1.7, 8.6], color="#ffe0b0", i=0.95, reach=6.0, flicker=0.05),
                rim_fixed("mira", [5.8, 1.7, 8.2], color="#ffe0b0", i=1.0, reach=6.0, flicker=0.05),
                rim_fixed("hero", [5.6, 1.7, 8.5], color="#cfe0ff", i=0.55, reach=6.0, flicker=0.03),
                rim_fixed("mira", [6.4, 1.7, 8.2], color="#cfe0ff", i=0.5, reach=6.0, flicker=0.03),
            ],
            "bursts": [
                dust("@ran+2", [4.0, 0.25, 6.55], colors=WARM, n=8, speed=1.2),
                dust("@chased", [4.85, 0.25, 6.55], colors=WARM, n=8, speed=1.2),
            ],
        },
    )

    # 16 — on the mine road the hero shouts for Mira
    sb.add_shot(
        "16", set_name="mine-road-night", cut=True, subject="hero", shot="medium", fov=52,
        figs={"hero": {
            "at": [0.45, 0.0, 3.35], "facing": 180, "look": [0.5, 1.5, -2.5],
            "keys": [
                {"f": 0, "at": [0.85, 0.0, 5.6], "facing": 180, "look": [0.5, 1.5, -2.5]},
                {"f": "@shouting-4", "at": [0.62, 0.0, 4.6], "facing": 180, "look": [0.5, 1.5, -2.5]},
                {"f": "@shouting", "at": [0.58, 0.0, 4.4], "facing": 180, "look": [0.5, 1.5, -2.5]},
                {"f": "@name", "at": [0.48, 0.0, 3.7], "facing": 180, "look": [0.5, 1.5, -2.5]},
                {"f": "end", "at": [0.45, 0.0, 3.35], "facing": 180, "look": [0.5, 1.5, -2.5]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": "@shouting-4", "len": 9999},
                {"kind": "headShake", "f": "@shouting+8", "len": 16},
            ],
        },
        sub_shots=subs("medium", "reaction_closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.35, 1.65, 0.2], [0.55, 1.15, 4.4], 50,
                        [0.42, 1.66, 0.5], [0.55, 1.15, 4.4], 48.5),
            "light": NIGHT_L_N,
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, hp([0.85, 0.0, 5.6], 180, 0.12, 0.18, 0.34)),
                              bkey("@shouting-4", hp([0.62, 0.0, 4.6], 180, 0.12, 0.18, 0.34)),
                              bkey("@shouting", hp([0.58, 0.0, 4.4], 180, 0.12, 0.18, 0.34)),
                              bkey("@name", hp([0.48, 0.0, 3.7], 180, 0.12, 0.18, 0.34)),
                              bkey("end", hp([0.45, 0.0, 3.35], 180, 0.12, 0.18, 0.34))], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [0.8, 1.6, -0.6], color="#ffd9b0", i=1.0, reach=4.5, flicker=0.05),
                rim_fixed("hero", [-1.8, 2.6, 3.0], color="#ffc078", i=0.9, reach=8.0, flicker=0.08),
                rim_fixed("hero", [1.8, 2.0, 2.8], color="#9fb8ff", i=0.75, reach=7.0, flicker=0.04),
                rim_fixed("hero", [0.0, 2.4, 3.4], color="#ffb060", i=0.75, reach=6.5, flicker=0.07),
            ],
            "bursts": [dust("@name", [0.48, 0.25, 3.7], colors=("#d8b48a", "#b98f62"), n=8, speed=1.1)],
        },
    )

    # 17 — Mira is found at the mine mouth, curled around the torn star
    sb.add_shot(
        "17", set_name="mine-road-night", cut=True, subject="two:hero,mira", shot="two_shot", fov=50,
        figs={
            "mira": {"at": [0.55, 0.0, -0.85], "facing": 12, "look": [1.1, 1.45, 0.7]},
            "hero": {"at": [1.05, 0.0, -1.6], "facing": 12, "look": [0.55, 1.3, -0.85]},
        },
        acts={
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headShake", "f": "@heard+2", "len": 14},
                {"kind": "sniff", "f": "@crying", "len": 22},
                {"kind": "sigh", "f": "@crying+10", "len": 14},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": "@heard+6", "len": 26, "side": "r", "target": [0.75, 1.12, -0.95]},
                {"kind": "headShake", "f": "@crying+4", "len": 14},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.78, 1.56, 2.25], [0.78, 0.95, -1.25], 50,
                        [1.78, 1.55, 1.95], [0.78, 0.96, -1.25], 49),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                star_torn(path=[bkey(0, [0.58, 0.50, -0.60])]),
                lantern_path([bkey(0, hp([1.05, 0.0, -1.6], 12, 0.08, 0.16, -0.34))], lit=False),
            ],
            "rims": [
                rim_fixed("mira", [0.9, 1.55, 0.4], color="#ffd9b0", i=1.15, reach=4.2, flicker=0.05),
                rim_fixed("hero", [1.55, 1.75, 0.1], color="#ffd9b0", i=1.05, reach=4.5, flicker=0.05),
                rim_fixed("mira", [0.0, 1.8, 0.8], color="#9fb8ff", i=0.6, reach=4.5, flicker=0.03),
                rim_fixed("hero", [0.3, 2.2, -1.6], color="#ffb060", i=0.85, reach=4.5, flicker=0.07),
            ],
        },
    )

    # 18 — he tries a match by the dead lantern on the road
    sb.add_shot(
        "18", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={
            "hero": {"at": [1.1, 0.0, 0.5], "facing": -8, "look": [1.28, 1.45, 5.4]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "l", "target": [1.52, 1.12, 0.76]},
                {"kind": "headShake", "f": "@died+1", "len": 14},
            ],
        },
        sub_shots=subs("three_quarter", "closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.18, 1.45, 5.2], [1.25, 1.15, 0.55], 44,
                        [1.18, 1.44, 4.85], [1.25, 1.15, 0.55], 43.4),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.92, 0.02, 0.6], lit=False),
                match_prop([bkey(0, [1.52, 0.96, 0.76]),
                            bkey("@died+2", [1.52, 0.96, 0.76], hidden=True)], scale=1.8),
                flame_prop([bkey(0, [1.51, 1.37, 0.76], hidden=True),
                            bkey("@struck", [1.51, 1.37, 0.76], hidden=False),
                            bkey("@spark", [1.51, 1.37, 0.76]),
                            bkey("@spark+3", [1.51, 1.39, 0.76]),
                            bkey("@spark+6", [1.51, 1.37, 0.76]),
                            bkey("@died", [1.51, 1.37, 0.76], hidden=True)], scale=0.95),
            ],
            "rims": [
                rim_fixed("hero", [1.6, 1.6, 2.7], color="#ffe0b4", i=1.0, reach=4.5, flicker=0.05),
                rim_fixed("hero", [1.9, 1.8, 2.9], color="#a8c0ff", i=0.55, reach=5.0, flicker=0.03),
                rim_fixed("hero", [1.52, 1.5, 1.0], color="#ffae48", i=1.25, reach=3.8, flicker=0.08,
                          keys=[[0, 0.1], ["@struck", 1.1], ["@spark", 1.6], ["@spark+4", 1.1], ["@died", 0.08]]),
            ],
            "bursts": [
                dust("@struck", [1.52, 1.46, 0.78], colors=WARM, n=8, speed=1.0),
                dust("@spark", [1.52, 1.48, 0.78], colors=WARM, n=10, speed=1.2),
                dust("@died+1", [1.52, 1.48, 0.78], colors=GRAY, n=8, speed=0.9),
            ],
        },
    )

    # 19 — something moves in the mine mouth; the hero freezes
    sb.add_shot(
        "19", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=50,
        figs={"hero": {
            "at": [1.38, 0.0, 0.95], "facing": 20, "look": [1.0, 1.52, 4.8],
            "keys": [
                {"f": 0, "at": [1.35, 0.0, 0.5], "facing": 16, "look": [1.0, 1.52, 4.8]},
                {"f": "@scared-2", "at": [1.35, 0.0, 0.5], "facing": 16, "look": [1.0, 1.52, 4.8]},
                {"f": "@scared+8", "at": [1.42, 0.0, 1.15], "facing": 24, "look": [1.02, 1.55, 4.8]},
                {"f": "@froze-2", "at": [1.38, 0.0, 0.95], "facing": 20, "look": [1.0, 1.52, 4.8]},
                {"f": "end", "at": [1.38, 0.0, 0.95], "facing": 20, "look": [1.0, 1.52, 4.8]},
            ],
        }},
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "panicJump", "f": "@scared-1", "len": 20},
                {"kind": "crouch", "f": "@froze", "len": 9999},
                {"kind": "armsCrossed", "f": "@froze", "len": 9999},
                {"kind": "headShake", "f": "@froze+4", "len": 16},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.55, 1.6, 5.0], [0.9, 1.2, -1.0], 50,
                        [0.55, 1.59, 4.7], [0.9, 1.21, -1.0], 49),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, hp([1.35, 0.0, 0.5], 16, 0.10, 0.16, 0.34)),
                              bkey("@scared-2", hp([1.35, 0.0, 0.5], 16, 0.10, 0.16, 0.34)),
                              bkey("@scared+8", hp([1.42, 0.0, 1.15], 24, 0.10, 0.16, 0.34)),
                              bkey("@froze-2", hp([1.38, 0.0, 0.95], 20, 0.10, 0.16, 0.34)),
                              bkey("end", hp([1.38, 0.0, 0.95], 20, 0.10, 0.16, 0.34))], lit=False),
            ],
            "rims": [
                rim_fixed("hero", [0.8, 1.7, 2.8], color="#ffd9b0", i=0.95, reach=4.5, flicker=0.05),
                rim_fixed("hero", [1.6, 1.8, 3.4], color="#a8c0ff", i=0.55, reach=5.0, flicker=0.03),
                rim_fixed("hero", [0.3, 2.3, -0.5], color="#ffb060", i=0.85, reach=5.0, flicker=0.07),
                rim_fixed("hero", [-4.0, 3.5, 2.5], color="#ffc078", i=0.9, reach=8.0, flicker=0.08),
            ],
            "bursts": [
                dust("@scared", [1.4, 0.2, 0.9], colors=("#d8b48a", "#b98f62"), n=8, speed=1.2),
                dust("@froze", [1.4, 0.2, 1.1], colors=("#b0b0b0", "#8a8a8a"), n=6, speed=0.9),
            ],
        },
    )

    # 20 — the hero runs into the square: the town has gathered
    sb.add_shot(
        "20", set_name="square-night", cut=True, subject="two:elder,hero", shot="wide", fov=49,
        figs={
            "elder": {"at": [-0.20, 0.0, 5.22], "facing": 20, "look": [-0.69, 1.45, 6.5]},
            "nb1": {"at": [0.32, 0.0, 5.35], "facing": 16, "look": [-0.3, 1.45, 6.6]},
            "nbm": {"at": [0.80, 0.0, 5.20], "facing": 26, "look": [-0.05, 1.45, 6.6]},
            "hero": {"at": [-0.69, 0.0, 5.15], "facing": -55, "look": [0.05, 1.42, 7.3],
                     "keys": [{"f": 0, "at": [-0.99, 0.0, 4.15], "facing": -24, "look": [0.05, 1.42, 6.6]},
                              {"f": "@ran", "at": [-0.98, 0.0, 4.22], "facing": -24, "look": [0.05, 1.42, 6.6]},
                              {"f": 30, "at": [-0.88, 0.0, 4.65], "facing": -18, "look": [0.05, 1.42, 6.8]},
                              {"f": "@gathered-8", "at": [-0.75, 0.0, 5.02], "facing": -45, "look": [0.05, 1.42, 7.2]},
                              {"f": "@gathered", "at": [-0.69, 0.0, 5.15], "facing": -55, "look": [0.05, 1.42, 7.3]},
                              {"f": "end", "at": [-0.69, 0.0, 5.15], "facing": -55, "look": [0.05, 1.42, 7.3]}]},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "reach", "f": 0, "len": 9999, "side": "r", "target": [-0.571, 1.11, 5.362]},
                {"kind": "nod", "f": "@gathered", "n": 2},
            ],
            "nb1": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "nod", "f": "@gathered+2", "n": 2},
            ],
            "nbm": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "nod", "f": "@gathered+4", "n": 2},
            ],
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999, "amt": 0},
                {"kind": "nod", "f": "@gathered", "n": 2},
            ],
        },
        sub_shots=subs("wide", "medium", "two:elder,hero", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([0.05, 1.68, 9.8], [0.05, 1.17, 4.8], 49,
                        [0.05, 1.67, 9.68], [0.05, 1.19, 4.8], 48.8),
            "light": NIGHT_L,
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([-0.571, 0.30, 5.362], lit=True),
                flame_prop([bkey(0, [-0.571, 0.58, 5.582])], scale=1.4),
                lantern_path([bkey(0, hp([-0.99, 0.0, 4.15], -24, 0.12, 0.16, -0.30)),
                              bkey("@ran", hp([-0.98, 0.0, 4.22], -24, 0.12, 0.16, -0.30)),
                              bkey(30, hp([-0.88, 0.0, 4.65], -18, 0.12, 0.16, -0.30)),
                              bkey("@gathered-8", hp([-0.75, 0.0, 5.02], -45, 0.12, 0.16, -0.30)),
                              bkey("@gathered", hp([-0.69, 0.0, 5.15], -55, 0.12, 0.16, -0.30)),
                              bkey("end", hp([-0.69, 0.0, 5.15], -55, 0.12, 0.16, -0.30))], lit=False),
            ],
            "rims": [
                rim_fixed("elder", [-0.1, 1.85, 6.4], color="#ffcf9a", i=1.1, reach=5.5, flicker=0.06),
                rim_fixed("elder", [-1.2, 1.95, 6.2], color="#9fb8ff", i=0.55, reach=5.5, flicker=0.03),
                rim_fixed("nb1", [0.4, 1.85, 6.5], color="#ffcf9a", i=0.9, reach=5.2, flicker=0.05),
                rim_fixed("nbm", [0.9, 1.85, 6.5], color="#ffcf9a", i=1.0, reach=5.2, flicker=0.05),
                rim_fixed("nbm", [1.7, 1.95, 6.4], color="#9fb8ff", i=0.6, reach=5.2, flicker=0.03),
                rim_fixed("hero", [-0.6, 1.85, 6.5], color="#ffd9b0", i=1.15, reach=5.5, flicker=0.05),
                rim_fixed("hero", [-1.5, 1.9, 6.3], color="#9fb8ff", i=0.65, reach=5.5, flicker=0.03),
                rim_fixed("elder", [-0.571, 0.62, 5.85], color="#ffc46a", i=1.25, reach=4.2, flicker=0.1),
                rim_fixed("hero", [-0.9, 0.9, 5.8], color="#ffc46a", i=0.6, reach=4.5, flicker=0.08),
            ],
            "bursts": [dust("@gathered", [-0.69, 0.25, 5.15], colors=("#d8b48a", "#b98f62"), n=8, speed=1.0)],
        },
    )
