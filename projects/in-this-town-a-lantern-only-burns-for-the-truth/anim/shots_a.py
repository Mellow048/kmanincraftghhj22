from itt_helpers import *


def add(sb):
    # 01 — hook: the rule beside the lit porch lantern and full paper star
    sb.add_shot(
        "01", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={
            "hero": {"at": [3.68, 0.0, 3.2], "facing": -45, "look": [4.45, 1.5, 8.0]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@lantern-6", "len": 20, "target": [4.5, 1.5, 2.9]},
                {"kind": "expr", "f": 4, "expr": "happy"},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-10, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.57, 1.75, 8.89], [4.32, 0.96, 2.9], 44,
                        [4.49, 1.71, 8.4], [4.32, 0.98, 2.9], 42),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=True), star_full()],
            "rims": [
                rim_fixed("hero", [4.4, 1.7, 5.6], color="#ffe0b0", i=0.75, reach=5.5, flicker=0.06),
                rim_fixed("hero", [3.9, 1.8, 6.4], color="#cfe0ff", i=0.45, reach=5.5, flicker=0.03),
            ],
            "bursts": [dust("@lantern", [4.5, 1.5, 2.62], colors=WARM, n=6, speed=1.0)],
        },
    )

    # 02 — Dad comes home and hero lights the porch lantern
    sb.add_shot(
        "02", set_name="home-dusk", cut=True, subject="two:hero,dad", shot="wide", fov=53,
        figs={
            "hero": {"at": [4.02, 0.0, 3.05], "facing": -52, "look": [4.6, 1.4, 8.0]},
            "dad": {"at": [1.15, 0.0, 3.5], "facing": -95, "look": [4.1, 1.4, 3.0],
                    "keys": [{"f": 0, "at": [1.15, 0.0, 3.5], "facing": -95},
                             {"f": 28, "at": [2.3, 0.0, 3.2], "facing": -95},
                             {"f": "end", "at": [2.3, 0.0, 3.2], "facing": -95}]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@lit-8", "len": 20, "target": [4.62, 1.35, 3.0]},
                {"kind": "expr", "f": "@lit", "expr": "happy"},
                {"kind": "nod", "f": "@lit+8", "n": 2},
            ],
            "dad": [
                {"kind": "wave", "f": "@lit+2", "len": 22, "side": "r"},
                {"kind": "expr", "f": "@lit+6", "expr": "happy"},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,dad", az_a=-12, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([5.23, 1.98, 11.27], [2.93, 1.1, 3], 53,
                        [5.17, 1.96, 11.05], [2.95, 1.12, 3], 51),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([bkey(0, LANTERN_STAND, hidden=False), bkey("@lit", LANTERN_STAND, hidden=True)], lit=False),
                lantern_path([bkey(0, LANTERN_STAND, hidden=True), bkey("@lit", LANTERN_STAND, hidden=False)], lit=True),
                star_full(),
            ],
            "rims": [
                rim_fixed("hero", [4.5, 1.7, 3.4], color="#ffcf8a", i=1.0, reach=4.5, flicker=0.08,
                          keys=[[0, 0.15], ["@lit", 1.0]]),
                rim_fixed("dad", [2.8, 1.8, 5.8], color="#d8e4ff", i=0.65, reach=5.5, flicker=0.03),
            ],
            "bursts": [dust("@lit", [4.5, 1.42, 2.62], colors=WARM, n=10, speed=1.6)],
        },
    )

    # 03 — Mira hangs the paper star beside the lantern
    sb.add_shot(
        "03", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="two_shot", fov=46,
        figs={
            "mira": {"at": [5.45, 0.0, 3.25], "facing": 110, "look": [5.0, 1.75, 3.1]},
            "hero": {"at": [3.95, 0.0, 3.45], "facing": -55, "look": [5.0, 1.75, 3.1]},
        },
        acts={
            "mira": [
                {"kind": "reach", "f": "@hung-8", "len": 16, "target": [5.0, 1.55, 3.1]},
                {"kind": "reach", "f": "@hung+4", "len": 16, "target": [5.0, 2.15, 3.08]},
                {"kind": "expr", "f": "@hung+6", "expr": "happy"},
                {"kind": "nod", "f": "@hung+16", "n": 2},
            ],
            "hero": [
                {"kind": "expr", "f": "@hung+8", "expr": "happy"},
                {"kind": "nod", "f": "@hung+18", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.93, 1.8, 9.62], [4.88, 1.15, 3.21], 46,
                        [3.96, 1.77, 9.37], [4.88, 1.17, 3.21], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=True),
                star_full(path=[bkey(0, [5.02, 1.25, 3.14]), bkey("@hung", STAR, ease="cubicOut"), bkey("end", STAR)]),
            ],
            "rims": [
                rim_fixed("mira", [4.8, 1.8, 5.8], color="#ffe0b0", i=0.75, reach=5.0, flicker=0.05),
                rim_fixed("hero", [5.0, 1.8, 5.5], color="#cfe0ff", i=0.45, reach=5.0, flicker=0.03),
            ],
            "bursts": [dust("@hung", [5.0, 1.9, 3.15], colors=WARM, n=6, speed=1.0)],
        },
    )

    # 04 — the promise
    sb.add_shot(
        "04", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [4.1, 0.0, 3.45], "facing": -78, "look": [5.0, 1.45, 3.5]},
            "mira": {"at": [5.0, 0.0, 3.5], "facing": 78, "look": [4.1, 1.45, 3.45]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@guard-6", "len": 20, "target": [4.6, 1.7, 3.15]},
                {"kind": "expr", "f": "@guard", "expr": "happy"},
            ],
            "mira": [{"kind": "nod", "f": "@guard+10", "n": 2}, {"kind": "expr", "f": 4, "expr": "happy"}],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.55, 1.78, 8.79], [4.62, 1.05, 3.15], 48,
                        [4.55, 1.75, 8.58], [4.62, 1.07, 3.15], 47),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=True), star_full()],
            "rims": [
                rim_fixed("hero", [4.2, 1.8, 5.6], color="#ffe0b0", i=0.7, reach=5.0, flicker=0.05),
                rim_fixed("mira", [4.5, 1.8, 5.7], color="#d8e4ff", i=0.45, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 05 — shutter bangs and hero jumps
    sb.add_shot(
        "05", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=48,
        figs={"hero": {
            "at": [3.62, 0.0, 3.38], "facing": -22, "look": [3.8, 1.55, 8.0],
            "keys": [{"f": 0, "at": [3.62, 0.0, 3.38], "facing": -22, "look": [3.8, 1.55, 8.0]},
                     {"f": "@banged-2", "at": [3.62, 0.0, 3.38], "facing": -22, "look": [3.8, 1.55, 8.0]},
                     {"f": "@banged+2", "at": [3.62, 0.0, 3.38], "facing": 68, "look": [2.65, 1.5, 1.1]},
                     {"f": "end", "at": [3.62, 0.0, 3.38], "facing": 68, "look": [2.65, 1.5, 1.1]}]},
        },
        acts={
            "hero": [
                {"kind": "panicJump", "f": "@banged", "len": 22},
                {"kind": "expr", "f": "@banged", "expr": "shock"},
                {"kind": "doubleTake", "f": "@banged+6", "len": 18},
                {"kind": "armsUp", "f": "@banged+12", "len": 22},
                {"kind": "expr", "f": "@banged+30", "expr": "worried"},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([5.36, 1.82, 9.72], [3.4, 1.23, 1.85], 48,
                        [5.28, 1.78, 9.42], [3.42, 1.25, 1.85], 47),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=True), star_full(), shutter_prop()],
            "rims": [rim_fixed("hero", [3.8, 1.8, 5.5], color="#ffe0b0", i=0.7, reach=5.5, flicker=0.05)],
            "bursts": [dust("@banged", [2.6, 1.5, 1.15], colors=("#c9b18a", "#8a7250", "#e6d6b8"), n=6, speed=1.2)],
        },
    )

    # 06 — elbow strikes the lantern; the flame dies
    sb.add_shot(
        "06", set_name="home-dusk", cut=True, subject="hero", shot="reaction_closeup", fov=46,
        figs={"hero": {"at": [3.8, 0.0, 3.2], "facing": -65, "look": [4.5, 1.45, 2.6]}},
        acts={
            "hero": [
                {"kind": "knock", "f": "@struck", "len": 14, "target": [4.45, 1.35, 2.75]},
                {"kind": "expr", "f": "@struck", "expr": "shock"},
                {"kind": "headDrop", "f": "@died", "len": 26},
                {"kind": "expr", "f": "@died+6", "expr": "worried"},
                {"kind": "sigh", "f": "@died+20", "len": 22},
            ],
        },
        sub_shots=subs("reaction_closeup", "three_quarter", "hero", az_a=-8, az_b=8, el_a=4, el_b=3),
        raw={
            "cam": cam2([6.19, 1.63, 7.72], [4.2, 1.01, 2.9], 46,
                        [6.14, 1.61, 7.51], [4.2, 1.03, 2.9], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, LANTERN_STAND, rot=[0, 0, 0], hidden=False),
                    bkey("@struck-2", LANTERN_STAND, rot=[0, 0, 0], hidden=False),
                    bkey("@struck+1", LANTERN_STAND, rot=[0, 0, 16], ease="expoOut", hidden=False),
                    bkey("@struck+8", LANTERN_STAND, rot=[0, 0, -12], hidden=False),
                    bkey("@struck+16", LANTERN_STAND, rot=[0, 0, 6], hidden=False),
                    bkey("@struck+24", LANTERN_STAND, rot=[0, 0, 0], hidden=False),
                    bkey("@died", LANTERN_STAND, rot=[0, 0, 0], hidden=True),
                ], lit=True),
                lantern_path([bkey(0, LANTERN_STAND, hidden=True), bkey("@died", LANTERN_STAND, hidden=False)], lit=False),
                star_full(),
                smoke_prop([bkey(0, [4.5, 1.76, 2.5], hidden=True), bkey("@died", [4.5, 1.76, 2.5], hidden=False),
                            bkey("end", [4.44, 2.35, 2.48], ease="inOut")]),
            ],
            "rims": [
                rim_fixed("hero", [4.5, 1.65, 2.9], color="#ffcf8a", i=1.05, reach=4.5, flicker=0.08,
                          keys=[[0, 1.0], ["@struck", 1.25], ["@died", 0.12]]),
                rim_fixed("hero", [4.0, 1.85, 5.8], color="#cfe0ff", i=0.55, reach=5.0, flicker=0.03),
            ],
            "bursts": [
                dust("@struck", [4.5, 1.35, 2.6], colors=("#d8d0c0", "#a0a0a0"), n=5, speed=1.0),
                dust("@died", [4.5, 1.5, 2.6], colors=GRAY, n=9, speed=1.6),
            ],
        },
    )

    # 07 — the star tears and its bottom point falls
    sb.add_shot(
        "07", set_name="home-dusk", cut=True, subject="hero", shot="prop_closeup", fov=46,
        figs={"hero": {"at": [4.35, 0.0, 3.55], "facing": -52, "look": [4.9, 1.9, 3.25]}},
        acts={
            "hero": [
                {"kind": "reach", "f": "@tore-8", "len": 16, "target": [4.88, 1.95, 3.15]},
                {"kind": "expr", "f": "@tore", "expr": "shock"},
                {"kind": "armsUp", "f": "@fell", "len": 22},
                {"kind": "headDrop", "f": "@fell+10", "len": 22},
                {"kind": "expr", "f": "@fell+24", "expr": "sad"},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-7, az_b=7, el_a=5, el_b=3),
        raw={
            "cam": cam2([5.64, 1.74, 8.59], [4.84, 1, 3.32], 46,
                        [5.6, 1.7, 8.39], [4.84, 1.02, 3.32], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_full(path=[bkey(0, STAR, hidden=False), bkey("@tore", STAR, hidden=True), bkey("end", STAR, hidden=True)]),
                star_torn(path=[bkey(0, STAR, hidden=True), bkey("@tore", STAR, hidden=False), bkey("end", STAR, hidden=False)]),
                star_point(path=[
                    bkey(0, POINT_AT_STAR, hidden=True),
                    bkey("@tore", POINT_AT_STAR, hidden=False),
                    bkey("@fell", POINT_AT_STAR, hidden=False),
                    bkey("@fell+14", [4.94, 0.06, 3.35], ease="expoIn", hidden=False),
                    bkey("end", [4.94, 0.06, 3.35], hidden=False),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [4.7, 1.8, 5.6], color="#ffe0b0", i=0.8, reach=5.0, flicker=0.04),
                rim_fixed("star", [5.0, 2.2, 4.2], color="#ffe6b8", i=0.55, reach=2.5, flicker=0.02),
            ],
            "bursts": [dust("@tore", [5.0, 1.75, 3.1], colors=WARM, n=5, speed=1.0)],
        },
    )

    # 08 — hero catches the torn point (Mira absent)
    sb.add_shot(
        "08", set_name="home-dusk", cut=True, subject="hero", shot="reaction_closeup", fov=46,
        figs={"hero": {"at": [5.15, 0.0, 3.55], "facing": -4, "look": [5.05, 1.4, 6.4]}},
        acts={
            "hero": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "reach", "f": 0, "len": 14, "target": [4.98, 0.98, 3.74]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@caught+4", "len": 14},
                {"kind": "sigh", "f": "@caught+2", "len": 22},
                {"kind": "expr", "f": "@caught+14", "expr": "happy"},
                {"kind": "lookHands", "f": "@caught+4", "len": 24},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=4, el_b=3),
        raw={
            "cam": cam2([5.4, 1.42, 8.05], [5.08, 0.9, 3.6], 46,
                        [5.38, 1.4, 7.85], [5.08, 0.92, 3.6], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(path=[
                    bkey(0, [4.95, 1.15, 3.38], hidden=False),
                    bkey("@caught-2", [4.9, 1.05, 3.6], ease="inOut"),
                    bkey("@caught+2", [4.86, 0.98, 3.74], ease="linear"),
                    bkey("@caught+4", [4.84, 0.95, 3.75], ease="cubicOut"),
                    bkey("@caught+12", [4.98, 1.08, 3.66], ease="cubicOut"),
                    bkey("@caught+16", [4.98, 1.08, 3.66], hidden=True),
                    bkey("end", [4.98, 1.08, 3.66], hidden=True),
                ]),
            ],
            "rims": [rim_fixed("hero", [5.15, 1.6, 5.5], color="#ffe0b0", i=0.9, reach=4.5, flicker=0.04)],
            "bursts": [dust("@caught", [4.86, 1.0, 3.74], colors=WARM, n=4, speed=0.7)],
        },
    )

    # 09 — Mira runs out asking about her star; hero hides the point
    sb.add_shot(
        "09", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="wide", fov=56,
        figs={
            "mira": {
                "at": [1.75, 0.0, 2.8], "facing": -64, "look": [4.95, 1.6, 3.2],
                "keys": [{"f": 0, "at": [1.75, 0.0, 2.8], "facing": -64},
                         {"f": 26, "at": [3.15, 0.0, 3.45], "facing": -64},
                         {"f": 28, "at": [3.15, 0.0, 3.45], "facing": -95},
                         {"f": "end", "at": [3.15, 0.0, 3.45], "facing": -95}]},
            "hero": {"at": [4.45, 0.0, 3.5], "facing": 92, "look": [3.9, 1.4, 3.4]},
        },
        acts={
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "armsUp", "f": "@happened+6", "len": 24},
                {"kind": "expr", "f": "@star", "expr": "sad"},
            ],
            "hero": [
                {"kind": "handsBehindBack", "f": 0, "len": 9999},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "headDrop", "f": "@happened+8", "len": 24},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-12, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([3.84, 1.89, 10.33], [3.42, 1.11, 2.8], 56.1,
                        [3.84, 1.87, 10.14], [3.45, 1.13, 2.8], 55.1),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=False), star_torn()],
            "rims": [
                rim_fixed("mira", [3.2, 1.7, 5.5], color="#ffe0b0", i=0.7, reach=6.0, flicker=0.04),
                rim_fixed("hero", [4.4, 1.8, 5.6], color="#cfe0ff", i=0.55, reach=5.5, flicker=0.03),
            ],
        },
    )

    # 10 — hero looks at the dark lantern and lies
    sb.add_shot(
        "10", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=47,
        figs={"hero": {
            "at": [3.9, 0.0, 3.3], "facing": -38, "look": [4.5, 1.4, 2.6],
            "keys": [{"f": 0, "at": [3.9, 0.0, 3.3], "facing": -38, "look": [4.5, 1.4, 2.6]},
                     {"f": "@lied-6", "at": [3.9, 0.0, 3.3], "facing": -38, "look": [4.5, 1.4, 2.6]},
                     {"f": "@lied-4", "at": [3.9, 0.0, 3.3], "facing": -10, "look": [4.2, 1.5, 8.0]},
                     {"f": "end", "at": [3.9, 0.0, 3.3], "facing": -10, "look": [4.2, 1.5, 8.0]}]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": "@lied-10", "len": 24},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@lied+4", "len": 24},
                {"kind": "sigh", "f": "@lied+18", "len": 20},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.57, 1.65, 8.4], [4.22, 0.99, 2.95], 47,
                        [4.55, 1.63, 8.18], [4.23, 1.01, 2.95], 46),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=False), star_torn()],
            "rims": [
                rim_fixed("hero", [4.1, 1.65, 5.4], color="#ffe0b0", i=0.8, reach=4.5, flicker=0.04),
                rim_fixed("hero", [3.6, 1.7, 5.2], color="#cfe0ff", i=0.5, reach=4.5, flicker=0.03),
            ],
        },
    )

    # 11 — "The wind tore it. Just the wind."
    sb.add_shot(
        "11", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [4.05, 0.0, 3.5], "facing": -78, "look": [4.95, 1.35, 3.55]},
            "mira": {"at": [4.95, 0.0, 3.55], "facing": 78, "look": [4.05, 1.35, 3.5]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "headShake", "f": "@wind", "len": 20},
            ],
            "mira": [
                {"kind": "expr", "f": "@wind", "expr": "sad"},
                {"kind": "headShake", "f": "@wind+14", "len": 20},
                {"kind": "headDrop", "f": "@wind+26", "len": 24},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.5, 1.77, 8.81], [4.5, 1.05, 3.21], 48,
                        [4.5, 1.74, 8.61], [4.5, 1.07, 3.21], 47),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=False), star_torn()],
            "rims": [
                rim_fixed("hero", [4.1, 1.75, 5.6], color="#ffe0b0", i=0.65, reach=5.0, flicker=0.04),
                rim_fixed("mira", [4.55, 1.75, 5.7], color="#cfe0ff", i=0.5, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 12 — grey smoke curls from the dead wick
    sb.add_shot(
        "12", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=47,
        figs={"hero": {"at": [3.78, 0.0, 3.3], "facing": -45, "look": [4.5, 1.75, 2.55]}},
        acts={
            "hero": [
                {"kind": "headDrop", "f": 4, "len": 30},
                {"kind": "expr", "f": 6, "expr": "worried"},
                {"kind": "sigh", "f": "@curled", "len": 24},
                {"kind": "lookHands", "f": "@curled+12", "len": 28},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.67, 1.62, 9.18], [4.35, 1.14, 2.82], 47,
                        [4.62, 1.58, 8.95], [4.35, 1.16, 2.82], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                smoke_prop([
                    bkey(0, [4.5, 1.84, 2.52]),
                    bkey("@curled", [4.54, 2.1, 2.5], ease="cubicOut"),
                    bkey("end", [4.44, 2.65, 2.5], ease="inOut"),
                ]),
            ],
            "rims": [
                rim_fixed("hero", [4.1, 1.75, 5.5], color="#ffe0b0", i=0.8, reach=4.8, flicker=0.04),
                rim_fixed("hero", [3.7, 1.75, 5.5], color="#cfe0ff", i=0.45, reach=4.8, flicker=0.03),
            ],
        },
    )

    # 13 — two matches, each spark dies
    sb.add_shot(
        "13", set_name="home-dusk", cut=True, subject="hero", shot="prop_closeup", fov=45,
        figs={"hero": {"at": [3.95, 0.0, 3.45], "facing": 0, "look": [3.98, 1.0, 3.62]}},
        acts={
            "hero": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@struck-3", "len": 14, "target": [3.98, 1.0, 3.62]},
                {"kind": "lookHands", "f": "@struck", "len": 30},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@died-4", "len": 24},
                {"kind": "expr", "f": "@died", "expr": "sad"},
                {"kind": "sigh", "f": "@died+12", "len": 24},
            ],
        },
        sub_shots=subs("prop_closeup", "three_quarter", "hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.12, 1.08, 7.27], [4.06, 0.67, 3.05], 45,
                        [4.11, 1.06, 7.06], [4.06, 0.69, 3.05], 44),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                lantern_static([4.42, 0.02, 3.18], lit=False),
                match_prop([bkey(0, [3.86, 0.86, 3.64], hidden=False), bkey("@struck", [3.86, 0.86, 3.64], hidden=False),
                            bkey("@two", [3.86, 0.86, 3.64], hidden=True)], scale=1.5),
                flame_prop([bkey(0, [3.86, 1.08, 3.64], hidden=True), bkey("@struck", [3.86, 1.08, 3.64], hidden=False),
                            bkey("@two", [3.86, 1.08, 3.64], hidden=True)], scale=1.5),
                match_prop([bkey(0, [4.06, 0.86, 3.66], hidden=True), bkey("@two", [4.06, 0.86, 3.66], hidden=False),
                            bkey("@died+3", [4.06, 0.86, 3.66], hidden=True)], scale=1.5),
                flame_prop([bkey(0, [4.06, 1.08, 3.66], hidden=True), bkey("@two", [4.06, 1.08, 3.66], hidden=False),
                            bkey("@died", [4.06, 1.08, 3.66], hidden=True)], scale=1.5),
            ],
            "rims": [
                rim_fixed("hero", [4.0, 1.5, 5.2], color="#ffe0b0", i=0.85, reach=4.5, flicker=0.05),
                rim_fixed("hand", [3.98, 1.25, 3.85], color="#ffcf8a", i=0.85, reach=2.5, flicker=0.1,
                          keys=[[0, 0.2], ["@struck", 1.0], ["@two", 1.0], ["@died", 0.1]]),
            ],
            "bursts": [
                dust("@struck", [3.86, 1.15, 3.64], colors=WARM, n=5, speed=0.9),
                dust("@two", [4.06, 1.15, 3.66], colors=WARM, n=5, speed=0.9),
                dust("@died", [4.06, 1.15, 3.66], colors=GRAY, n=7, speed=1.1),
            ],
        },
    )

    # 14 — Mira hugs the torn star: "Dad needs a lantern."
    sb.add_shot(
        "14", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="two_shot", fov=48,
        figs={
            "mira": {"at": [3.9, 0.0, 3.55], "facing": -7, "look": [4.3, 1.5, 7.0]},
            "hero": {"at": [3.2, 0.0, 3.45], "facing": -13, "look": [4.0, 1.5, 7.0]},
        },
        acts={
            "mira": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "headDrop", "f": 6, "len": 24},
                {"kind": "lookUp", "f": "@needs+10", "len": 24},
                {"kind": "expr", "f": "@needs+4", "expr": "worried"},
            ],
            "hero": [
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "headDrop", "f": "@needs+14", "len": 26},
                {"kind": "sigh", "f": "@lantern", "len": 22},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.3, 1.62, 8.9], [4.0, 1.08, 3.15], 48,
                        [4.28, 1.6, 8.7], [4.0, 1.1, 3.15], 47),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(at=[3.9, 1.02, 3.83]),
            ],
            "rims": [
                rim_fixed("mira", [3.95, 1.6, 5.3], color="#ffe0b0", i=0.75, reach=5.0, flicker=0.04),
                rim_fixed("hero", [3.3, 1.65, 5.3], color="#cfe0ff", i=0.5, reach=5.0, flicker=0.03),
            ],
        },
    )

    # 15 — Mira runs toward the old mine; hero chases with the dead lantern
    sb.add_shot(
        "15", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="wide", fov=52,
        figs={
            "mira": {
                "at": [4.55, 0.0, 7.35], "facing": -136, "look": [7.6, 1.25, 4.4],
                "keys": [{"f": 0, "at": [4.55, 0.0, 7.35], "facing": -136},
                         {"f": 50, "at": [6.0, 0.0, 5.75], "facing": -136},
                         {"f": "end", "at": [7.15, 0.0, 4.65], "facing": -136}]},
            "hero": {
                "at": [3.45, 0.0, 8.15], "facing": -136, "look": [6.1, 1.15, 5.0],
                "keys": [{"f": 0, "at": [3.45, 0.0, 8.15], "facing": -136},
                         {"f": 50, "at": [4.9, 0.0, 6.55], "facing": -136},
                         {"f": "end", "at": [6.05, 0.0, 5.45], "facing": -136}]},
        },
        acts={
            "mira": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "armsCrossed", "f": 0, "len": 9999}],
            "hero": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "lookUp", "f": "@chased", "len": 22}],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": [
                {"f": 0, "pos": [10.59, 1.45, 9.28], "look": [4.15, 1.02, 7.57], "fov": 52, "ease": "linear"},
                {"f": "end", "pos": [13.19, 1.45, 6.58], "look": [6.75, 1.02, 4.87], "fov": 52, "ease": "linear"},
            ],
            "tags": ["_scene"],
            "blockProps": [
                star_torn(path=[
                    bkey(0, [5.019, 1.1, 7.469]),
                    bkey(25, [5.744, 1.1, 6.669], ease="inOut"),
                    bkey(50, [6.469, 1.1, 5.869], ease="inOut"),
                    bkey(75, [7.108, 1.1, 5.258], ease="inOut"),
                    bkey("end", [7.619, 1.1, 4.769], ease="inOut"),
                ]),
                lantern_path([
                    bkey(0, [3.802, 0.72, 8.255]),
                    bkey(25, [4.527, 0.62, 7.455], ease="inOut"),
                    bkey(50, [5.252, 0.72, 6.655], ease="inOut"),
                    bkey(75, [5.891, 0.62, 6.044], ease="inOut"),
                    bkey("end", [6.402, 0.72, 5.555], ease="inOut"),
                ], lit=False),
            ],
            "rims": [
                rim_fixed("mira", [5.5, 1.7, 7.6], color="#cfe0ff", i=0.75, reach=6.5, flicker=0.04),
                rim_fixed("hero", [4.6, 1.7, 8.0], color="#cfe0ff", i=0.65, reach=6.5, flicker=0.03),
            ],
        },
    )

    # 16 — hero runs down the dark mine road with the dead lantern, shouting
    sb.add_shot(
        "16", set_name="mine-road-night", cut=True, subject="hero", shot="wide", fov=54,
        figs={
            "hero": {"at": [0.8, 0.0, 7.8], "facing": 180, "look": [0.2, 1.5, -1.2],
                     "keys": [{"f": 0, "at": [0.8, 0.0, 7.8], "facing": 180},
                              {"f": "@name", "at": [0.4, 0.0, 2.6], "facing": 180, "ease": "linear"},
                              {"f": "end", "at": [0.4, 0.0, 2.4], "facing": 180}]},
        },
        acts={
            "hero": [
                {"kind": "scream", "f": "@shouting", "len": 26},
                {"kind": "talk", "f": "@shouting", "len": 40},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "armsUp", "f": "@shouting+10", "len": 22},
            ],
        },
        sub_shots=subs("wide", "medium", "hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.12, 1.8, -3.54], [0.4, 1.15, 5], 54,
                        [0.24, 1.77, -2.97], [0.45, 1.15, 4.6], 53),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, hp([0.8, 0.0, 7.8], 180, y=0.72)),
                    bkey("@name", hp([0.4, 0.0, 2.6], 180, y=0.72), ease="linear"),
                    bkey("end", hp([0.4, 0.0, 2.4], 180, y=0.72)),
                ], lit=False),
            ],
            "rims": [
                rim_actor("hero", color="#cfe0ff", i=1.55, back=1.15, up=1.7, reach=5.5, flicker=0.04),
                rim_fixed("hero", [0.3, 1.5, 0.2], color="#ffcf9a", i=1.05, reach=5.5, flicker=0.06),
            ],
        },
    )

    # 17 — at the mine mouth: Mira sits inside crying, torn star at her chest
    sb.add_shot(
        "17", set_name="mine-road-night", cut=True, subject="two:mira,hero", shot="two_shot", fov=63,
        figs={
            "mira": {"at": [-0.45, 0.0, -2.75], "facing": 8, "look": [0.4, 1.1, 0.6]},
            "hero": {"at": [-1.35, 0.0, -0.6], "facing": -125, "look": [-0.45, 1.0, -2.75]},
        },
        acts={
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headDrop", "f": 2, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "sniff", "f": "@crying", "len": 22},
                {"kind": "sigh", "f": "@crying+14", "len": 24},
            ],
            "hero": [
                {"kind": "expr", "f": 6, "expr": "worried"},
                {"kind": "headDrop", "f": "@crying", "len": 30},
                {"kind": "lean", "f": "@heard", "len": 24},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:mira,hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([3.39, 1.54, 1.94], [-1.16, 1.05, -2.07], 63,
                        [3.39, 1.52, 1.79], [-1.16, 1.05, -2.07], 62),
            "tags": ["_scene"],
            "blockProps": [
                star_torn(at=[-0.45, 0.60, -2.45]),
                lantern_static([-1.003, 0.68, -0.453], lit=False),
            ],
            "rims": [
                rim_actor("mira", color="#ffcf9a", i=1.45, back=0.8, up=1.25, reach=4.5, flicker=0.04),
                rim_fixed("hero", [-0.9, 1.7, 1.6], color="#bcd4ff", i=1.15, reach=6.0, flicker=0.03),
            ],
        },
    )

    # 18 — last match at the mine mouth
    sb.add_shot(
        "18", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": [1.2, 0.0, 0.35], "facing": 0, "look": [1.16, 1.0, 0.95]}},
        acts={
            "hero": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "reach", "f": 0, "len": 30, "target": [1.13, 0.95, 0.85]},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lookHands", "f": "@struck", "len": 26},
                {"kind": "headDrop", "f": "@died", "len": 24},
                {"kind": "expr", "f": "@died", "expr": "sad"},
                {"kind": "sigh", "f": "@died+8", "len": 24},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.18, 1.04, 4.35], [1.15, 0.72, 0.35], 46,
                        [1.18, 1.02, 4.15], [1.15, 0.74, 0.35], 45),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.72, 0.02, 0.5], lit=False),
                match_prop([bkey(0, [1.18, 0.86, 0.95], hidden=False), bkey("end", [1.18, 0.86, 0.95], hidden=False)], scale=1.6),
                flame_prop([bkey(0, [1.18, 1.10, 0.95], hidden=True), bkey("@struck", [1.18, 1.10, 0.95], hidden=False),
                            bkey("@died", [1.18, 1.10, 0.95], hidden=True)], scale=1.6),
            ],
            "rims": [
                rim_fixed("hero", [1.15, 1.4, 2.8], color="#cfe0ff", i=1.25, reach=5.0, flicker=0.03),
                rim_fixed("hand", [1.18, 1.15, 1.1], color="#ffcf8a", i=1.0, reach=2.5, flicker=0.12,
                          keys=[[0, 0.15], ["@struck", 1.0], ["@spark", 1.25], ["@died", 0.1]]),
            ],
            "bursts": [
                dust("@struck", [1.18, 1.12, 0.95], colors=WARM, n=5, speed=0.8),
                dust("@spark", [1.18, 1.12, 0.95], colors=WARM, n=7, speed=1.2),
                dust("@died", [1.18, 1.1, 0.95], colors=GRAY, n=7, speed=1.0),
            ],
        },
    )

    # 19 — the dark tunnel scares hero and he freezes
    sb.add_shot(
        "19", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=50,
        figs={"hero": {"at": [0.7, 0.0, 0.35], "facing": 0, "look": [0.72, 1.4, 5.5]}},
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "panicJump", "f": "@scared", "len": 22},
                {"kind": "expr", "f": "@scared", "expr": "shock"},
                {"kind": "armsUp", "f": "@scared+8", "len": 20},
                {"kind": "headShake", "f": "@froze", "len": 20},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.68, 1.57, 5.34], [0.72, 1.01, -0.4], 50,
                        [0.66, 1.55, 5.19], [0.72, 1.03, -0.4], 49),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.22, 0.02, 0.35], lit=False)],
            "rims": [
                rim_fixed("hero", [0.7, 1.5, 2.6], color="#cfe0ff", i=1.35, reach=5.0, flicker=0.03),
                rim_fixed("hero", [0.4, 1.6, 2.2], color="#ffcf9a", i=0.75, reach=4.8, flicker=0.04),
            ],
        },
    )

    # 20 — hero runs back to the night square where the neighbors gathered
    elder_pos = [-0.25, 0.0, 4.65]
    sb.add_shot(
        "20", set_name="square-night", cut=True, subject="group:elder,nb1,nbm", shot="wide", fov=56,
        figs={
            "hero": {"at": [0.35, 0.0, 3.4], "facing": -27.2, "look": [1.0, 1.5, 7.0],
                     "keys": [{"f": 0, "at": [0.35, 0.0, 3.4], "facing": -27.2},
                              {"f": "end", "at": [1.25, 0.0, 5.15], "facing": -27.2}]},
            "elder": {"at": elder_pos, "facing": -18, "look": [1.0, 1.5, 5.7]},
            "nb1": {"at": [-1.15, 0.0, 4.15], "facing": -15, "look": [0.9, 1.5, 5.3]},
            "nb2": {"at": [-0.35, 0.0, 3.45], "facing": 5, "look": [0.9, 1.5, 5.2]},
            "nbm": {"at": [2.35, 0.0, 4.55], "facing": 18, "look": [1.2, 1.5, 5.3]},
            "nb3": {"at": [2.75, 0.0, 4.0], "facing": 20, "look": [1.2, 1.5, 5.2]},
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@gathered", "len": 24},
                {"kind": "armsUp", "f": "@ran", "len": 18},
            ],
            "elder": [
                {"kind": "nod", "f": "@gathered", "n": 2},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lift", "f": "@gathered", "len": 18},
            ],
            "nb1": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "lookUp", "f": "@gathered+6", "len": 20}],
            "nb2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headShake", "f": "@gathered", "len": 22}],
            "nbm": [{"kind": "wave", "f": "@ran", "len": 20, "side": "r"}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "nb3": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "nod", "f": "@gathered+8", "n": 2}],
        },
        sub_shots=subs("wide", "two_shot", "group:elder,nb1,nbm", az_a=-10, az_b=6, el_a=8, el_b=5, subj_b="elder"),
        raw={
            "cam": cam2([1, 2.11, 14.2], [1.12, 1.25, 4.5], 56.1,
                        [1, 2.08, 13.98], [1.12, 1.27, 4.5], 55.1),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, hp([0.35, 0.0, 3.4], -27.2, y=0.66)),
                    bkey("end", hp([1.25, 0.0, 5.15], -27.2, y=0.66)),
                ], lit=False),
                lantern_static(hp(elder_pos, -18, y=1.02, fwd=0.24, right=0.34), lit=True),
            ],
            "rims": [
                rim_fixed("crowd", [1.0, 2.0, 7.0], color="#cfe0ff", i=1.05, reach=9.0, flicker=0.03),
                rim_fixed("hero", [1.25, 1.6, 6.0], color="#ffcf9a", i=1.1, reach=5.0, flicker=0.05),
                rim_fixed("elder", [-0.2, 1.7, 5.6], color="#ffcf9a", i=0.85, reach=4.5, flicker=0.06),
            ],
        },
    )
