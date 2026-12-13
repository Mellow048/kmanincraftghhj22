#!/usr/bin/env python3
"""36-shot Vampire Villager reworked choreography for `in-this-town-i-ran-from-the-sun`.

Replaces inaccurate Piglin-sun myth with uneven-skin Vampire Villagers (`vampire: True`)
who smoke & sizzle in Overworld sunlight, contrasting unmistakably against healthy tanned Pip
and sharp bright sand plaza (`sun_center`) vs deep awning/canopy/well shadows + visible sunDisc.
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402

CAST = {
    "kid": {"mob": "villager", "baby": True, "vampire": True, "overlays": ["type/taiga"], "h": 0.95},
    "mum": {"mob": "villager", "vampire": True, "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "pip": {"mob": "villager", "baby": True, "overlays": ["type/savanna"], "h": 0.95},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "vk1": {"mob": "villager", "baby": True, "overlays": ["type/plains"], "h": 0.95},
    "vk2": {"mob": "villager", "baby": True, "overlays": ["type/desert"], "h": 0.95},
    "vk3": {"mob": "villager", "overlays": ["type/savanna", "profession/farmer"], "h": 1.95},
}

NOON, DAWN, DUSK, H = "town-noon", "town-dawn", "town-sunset", "house-int"


def build(proj_dir: Path) -> None:
    f = Film(proj_dir.name, CAST, default_set=NOON, sets=[NOON, DAWN, DUSK, H])

    # ================= ACT I: VAMPIRE SKIN IN A SUN-DRENCHED TOWN =================
    # 01 HOOK Inside house peering out glass window at sunlit plaza, pulling hand back
    f.place("kid", [0.4, 0.0, -3.1], facing=175, look=[0.5, 1.5, -4.5], set_name=H)
    f.place("mum", [-2.2, 0.0, -2.0], facing=-45, look="kid", set_name=H)
    f.shot("01", set_name=H, scene=True, subject="kid", shot="medium",
        card="HOOK inside dark house: pale uneven vampire kid shrinks away from bright window sunbeam",
        figs={
            "kid": {"at": [0.4, 0.0, -3.1], "facing": 175, "look": [0.5, 1.5, -4.5]},
            "mum": {"at": [-2.2, 0.0, -2.0], "facing": -45, "look": "kid"},
        },
        acts={"kid": [{"kind": "doubleTake", "f": "@burns", "len": 20},
                      {"kind": "expr", "f": 4, "expr": "worried"}],
              "mum": [{"kind": "expr", "f": 4, "expr": "sad"}]},
        cam=dict(fov=46, fov_to=40, elevation=10, elevation_to=6, azimuth=-22, azimuth_to=-6))

    # 02 Everyone else loved dancing under blazing noon sun across open golden sand plaza
    f.place("baker", [2.5, 0.0, 3.0], facing=10, look="vk1", set_name=NOON)
    f.place("vk1", [-0.5, 0.0, 4.2], facing=-30, look="cam", set_name=NOON)
    f.place("vk2", [4.8, 0.0, 4.2], facing=35, look="vk1", set_name=NOON)
    f.place("vk3", [-3.8, 0.0, 3.6], facing=-45, look="vk1", set_name=NOON)
    f.shot("02", set_name=NOON, scene=True, subject=f.point([1.5, 1.4, 4.0], h=2.8), shot="wide",
        card="Glaring sunDisc over sunny sand plaza while tanned villagers & baker kids dance",
        figs={
            "baker": {"at": [2.5, 0.0, 3.0], "facing": 10, "look": "vk1"},
            "vk1": {"at": [-0.5, 0.0, 4.2], "facing": -30, "look": "cam"},
            "vk2": {"at": [4.8, 0.0, 4.2], "facing": 35, "look": "vk1"},
            "vk3": {"at": [-3.8, 0.0, 3.6], "facing": -45, "look": "vk1"},
        },
        acts={"vk1": [{"kind": "bounce", "f": 4, "n": 3, "every": 12, "hop": 0.28}],
              "vk2": [{"kind": "wave", "f": 8, "side": "r", "len": 24}],
              "baker": [{"kind": "nod", "f": 10, "len": 20}]},
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=12, elevation_to=8, azimuth=-20, azimuth_to=6))

    # 03 Inside doorway: close contrast showing Kid & Mum's pale blotchy uneven vampire skin!
    f.place("kid", [0.8, 0.0, -0.5], facing=-10, look="mum", set_name=H, cut=True)
    f.place("mum", [-1.2, 0.0, -0.7], facing=-25, look="kid", set_name=H, cut=True)
    f.shot("03", set_name=H, scene=True, subject="kid", shot="two_shot",
        card="Clear close two-shot of pale uneven vampire Mum & Kid inside cool dark house",
        figs={
            "kid": {"at": [0.8, 0.0, -0.5], "facing": -10, "look": "mum"},
            "mum": {"at": [-1.2, 0.0, -0.7], "facing": -25, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": "@smoked", "len": 22},
                      {"kind": "expr", "f": "@smoked", "expr": "sad"}],
              "mum": [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"bursts": [{"f": "@smoked", "at": [0.8, 0.9, -0.5], "colors": ["#e5e7ec", "#b8bac4"]}]},
        cam=dict(fov=42, fov_to=37, elevation=8, elevation_to=4, azimuth=16, azimuth_to=-6))

    # 04 Every morning Kid dashed cleanly from dark porch awning shadow -> bakery awning shadow
    f.place("kid", [-7.2, 0.0, -0.4], facing=-90, look=[-2.4, 0.8, -0.4], set_name=NOON, cut=True)
    f.shot("04", set_name=NOON, scene=True, subject={"targets": [[-7.2, 0.0, -0.4], [-2.8, 0.0, -0.4]], "facing": 0}, shot="wide",
        card="Kid sprints from dark vampire porch roof shadow across sunlit gap into dark bakery awning",
        figs={"kid": f.walk("kid", [-2.6, 0.0, -0.4], frames=68, start=4, gait="run", look=[-1.0, 0.8, -0.4], set_name=NOON)},
        acts={"kid": [{"kind": "bounce", "f": 10, "n": 2, "every": 16, "hop": 0.16}]},
        raw={"sunDisc": True},
        cam=dict(fov=58, fov_to=52, elevation=10, elevation_to=6, azimuth=-16, azimuth_to=14))

    # 05 Inside cool house: Mum hands heavy iron bucket full of water over to Kid
    f.place("mum", [-0.8, 0.0, -0.8], facing=-20, look="kid", set_name=H, cut=True)
    f.place("kid", [0.9, 0.0, -0.6], facing=25, look="mum", set_name=H, cut=True)
    f.shot("05", set_name=H, scene=True, subject="two:mum,kid", shot="two_shot",
        card="Mum reaches out handing heavy iron water bucket cleanly into Kid's hands",
        figs={
            "mum": {"at": [-0.8, 0.0, -0.8], "facing": -20, "look": "kid"},
            "kid": {"at": [0.9, 0.0, -0.6], "facing": 25, "look": "mum"},
        },
        acts={"mum": [{"kind": "present", "f": "@handed", "target": [0.9, 0.8, -0.6], "len": 24}],
              "kid": [{"kind": "reach", "f": "@handed", "target": [-0.8, 1.0, -0.8], "len": 24},
                      {"kind": "expr", "f": "@handed", "expr": "happy"}]},
        props=[{"id": "kidbucket", "item": "water_bucket", "heldBy": "kid"}],
        cam=dict(fov=52, fov_to=46, elevation=9, elevation_to=5, azimuth=14, azimuth_to=-6))

    # 06 Worked great until steep roof tipped bucket & splashed water over Kid outside bakery awning!
    f.place("kid", [-0.6, 0.0, -0.3], facing=-25, look=[1.0, 2.2, -1.2], set_name=NOON, cut=True)
    f.shot("06", set_name=NOON, scene=True, subject="kid", shot="medium",
        card="Bucket slips & tips off edge pouring splash particles onto porch floor below sunlit roof",
        figs={"kid": {"at": [-0.6, 0.0, -0.3], "facing": -25, "look": [0.2, 2.4, -0.6]}},
        acts={"kid": [{"kind": "doubleTake", "f": "@tipped", "len": 18},
                      {"kind": "expr", "f": "@tipped", "expr": "shock"}]},
        raw={"sunDisc": True,
             "items": [{"item": "water_bucket", "f": "@tipped", "from": [-0.6, 2.5, -0.5], "land": [0.4, 0.1, 0.8]}],
             "bursts": [{"f": "@tipped", "at": [-0.2, 0.8, 0.4], "colors": ["#4cb4ff", "#98d8ff", "#e8f8ff"]}]},
        cam=dict(fov=48, fov_to=42, elevation=14, elevation_to=9, azimuth=-22, azimuth_to=-4))

    # 07 Dawn & dusk safe vs glaring noon trapping Kid inside deep porch shadow
    f.place("kid", [2.0, 0.0, 2.5], facing=-90, look=[6.0, 0.9, 2.5], set_name=DAWN)
    f.shot("07", set_name=DAWN, scene=True, subject="kid", shot="wide",
        card="Soft cool dawn lets pale Kid step across square safely before blinding noon arrives",
        figs={"kid": f.walk("kid", [5.2, 0.0, 2.5], frames=48, look=[8.0, 1.0, 2.0], set_name=DAWN)},
        acts={"kid": [{"kind": "expr", "f": 4, "expr": "happy"}]},
        cam=dict(fov=54, fov_to=48, elevation=12, elevation_to=8, azimuth=-26, azimuth_to=4))

    # ================= ACT II: PIP ARRIVES & COPIES VAMPIRE HABITS =================
    # 08 Next morning cheerful warm-tan Pip moves in next door
    f.place("pip", [-8.2, 0.0, 1.2], facing=75, look="kid", set_name=NOON, cut=True)
    f.place("kid", [-13.2, 0.0, -0.4], facing=-70, look="pip", set_name=NOON, cut=True)
    f.shot("08", set_name=NOON, scene=True, subject="two:kid,pip", shot="wide",
        card="Warm tan neighbor Pip arrives smiling outside neighboring house while Kid watches from awning",
        figs={
            "pip": f.walk("pip", [-10.0, 0.0, 0.4], frames=48, start=4, look="kid", set_name=NOON),
            "kid": {"at": [-13.2, 0.0, -0.4], "facing": -70, "look": "pip"},
        },
        acts={"pip": [{"kind": "wave", "f": 10, "side": "r", "len": 24},
                      {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "badge", "f": 18, "badge": "?", "len": 26}]},
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=10, elevation_to=6, azimuth=-24, azimuth_to=-6))

    # 09 Strangely tanned Pip carries his own water bucket everywhere through town!
    f.shot("09", set_name=NOON, subject="pip", shot="three_quarter",
        card="Tracking Pip carrying gleaming iron water bucket across sunlit town street",
        figs={
            "pip": f.walk("pip", [-3.5, 0.0, 0.2], frames=62, start=2, look=[-2.0, 0.8, 0.2]),
        },
        acts={"pip": [{"kind": "nod", "f": 12, "len": 16}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=52, fov_to=46, elevation=9, elevation_to=6, azimuth=32, azimuth_to=12))

    # 10 Hugs cool wall shadow right beside vampire Kid's dark house porch
    f.place("pip", [-10.0, 0.0, 0.0], facing=75, look="kid", set_name=NOON, cut=True)
    f.shot("10", set_name=NOON, scene=True, subject="two:kid,pip", shot="two_shot",
        card="Side by side under dark awning eaves: tanned Pip & pale uneven Kid hugging wall",
        figs={
            "pip": f.walk("pip", [-12.0, 0.0, -0.2], frames=50, start=4, look="kid"),
            "kid": {"at": [-13.4, 0.0, -0.2], "facing": -30, "look": "pip"},
        },
        acts={"pip": [{"kind": "expr", "f": 16, "expr": "happy"}],
              "kid": [{"kind": "doubleTake", "f": 18, "len": 18}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=9, elevation_to=5, azimuth=-18, azimuth_to=4))

    # 11 When sudden sunbeam glares down, Pip covers face & hisses with Kid!
    f.shot("11", set_name=NOON, subject="two:kid,pip", shot="low_angle",
        card="Comedic tandem reaction: both Pip and pale Kid dodge/shield faces from sudden sun glare",
        figs={
            "pip": {"at": [-12.2, 0.0, -0.4], "facing": 15, "look": "kid"},
            "kid": {"at": [-13.4, 0.0, -0.4], "facing": -15, "look": "pip"},
        },
        acts={"pip": [{"kind": "headGrab", "f": "@flashed", "len": 24}, {"kind": "expr", "f": "@flashed", "expr": "shock"}],
              "kid": [{"kind": "twitch", "f": "@flashed", "len": 24}, {"kind": "expr", "f": "@flashed", "expr": "worried"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True, "bursts": [{"f": "@flashed", "at": [-12.8, 1.4, 0.4], "colors": ["#ffe66b", "#ffffff"]}]},
        cam=dict(fov=52, fov_to=47, elevation=8, elevation_to=5, azimuth=-14, azimuth_to=6))

    # 12 Kid maps out every cool shadow zone hidden across village
    f.shot("12", set_name=NOON, subject="two:kid,pip", shot="high_angle",
        card="Kid points proudly east toward bakery awning, huge oak canopy & stone well shadows",
        figs={
            "kid": f.walk("kid", [-5.2, 0.0, -0.2], frames=54, start=2, look=[2.0, 0.8, -0.4]),
            "pip": f.walk("pip", [-6.6, 0.0, -0.2], frames=54, start=2, look="kid"),
        },
        acts={"kid": [{"kind": "point", "f": "@shadow", "target": [2.0, 0.8, -0.4], "len": 26},
                      {"kind": "expr", "f": 4, "expr": "happy"}],
              "pip": [{"kind": "nod", "f": "@village", "len": 18}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=10, elevation_to=6, azimuth=24, azimuth_to=6))

    # 13 Zone 1: Dark cool awning hugging busy Bakery wall (`x=2.0`)
    f.place("kid", [0.4, 0.0, -0.2], facing=-20, look="pip", set_name=NOON, cut=True)
    f.place("pip", [2.0, 0.0, -0.2], facing=20, look="kid", set_name=NOON, cut=True)
    f.shot("13", set_name=NOON, scene=True, subject="two:kid,pip", shot="three_quarter",
        card="Shadow zone 1: dark cobbled_deepslate awning floor under bakery roof shadow",
        figs={
            "kid": f.walk("kid", [1.4, 0.0, -0.2], frames=38, start=4, look="pip"),
            "pip": f.walk("pip", [2.8, 0.0, -0.2], frames=38, start=4, look="kid"),
        },
        acts={"kid": [{"kind": "nod", "f": 10, "len": 18}],
              "pip": [{"kind": "nod", "f": 22, "len": 18}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=8, elevation_to=5, azimuth=-16, azimuth_to=8))

    # 14 Zone 2: Giant Oak Canopy shade (`x=10.0, z=0.4`)
    f.place("kid", [8.4, 0.0, 0.4], facing=-25, look="pip", set_name=NOON, cut=True)
    f.place("pip", [10.0, 0.0, 0.4], facing=25, look="kid", set_name=NOON, cut=True)
    f.shot("14", set_name=NOON, scene=True, subject="two:kid,pip", shot="low_angle",
        card="Shadow zone 2: wide mossy shade beneath massive dense oak tree leaves",
        figs={
            "kid": f.walk("kid", [9.6, 0.0, 0.4], frames=42, start=4, look=[10.0, 1.5, 0.4]),
            "pip": f.walk("pip", [11.0, 0.0, 0.4], frames=42, start=4, look=[10.0, 1.5, 0.4]),
        },
        acts={"kid": [{"kind": "lookUp", "f": 10, "len": 24}],
              "pip": [{"kind": "lookUp", "f": 16, "len": 24}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=58, fov_to=52, elevation=5, elevation_to=3, azimuth=-16, azimuth_to=8))

    # 15 Zone 3: Cold roofed shade pavilion beside Stone Town Well (`x=18.0, z=1.1` well clear of z=-1 pillars!)
    f.place("kid", [16.8, 0.0, 1.1], facing=-25, look="pip", set_name=NOON, cut=True)
    f.place("pip", [18.4, 0.0, 1.1], facing=25, look="kid", set_name=NOON, cut=True)
    f.shot("15", set_name=NOON, scene=True, subject="two:kid,pip", shot="two_shot",
        card="Shadow zone 3: cool stone well pavilion roof keeping shadow all day",
        figs={
            "kid": f.walk("kid", [17.4, 0.0, 1.1], frames=36, start=4, look="pip"),
            "pip": f.walk("pip", [19.0, 0.0, 1.1], frames=36, start=4, look="kid"),
        },
        acts={"kid": [{"kind": "sigh", "f": "@rested", "len": 22}],
              "pip": [{"kind": "nod", "f": "@well", "len": 18}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=7, elevation_to=4, azimuth=-14, azimuth_to=8))

    # ================= ACT III: NOON CHALLENGE & BURNING SMOKE =================
    # 16 Mum waves anxiously from far shaded vampire doorway across sunny sand square
    f.place("mum", [-14.8, 0.0, -0.5], facing=-35, look=[2.0, 0.4, 4.2], set_name=NOON, cut=True)
    f.place("kid", [-12.6, 0.0, -0.4], facing=-65, look="mum", set_name=NOON, cut=True)
    f.place("pip", [1.0, 0.0, -0.4], facing=55, look="mum", set_name=NOON, cut=True)
    f.shot("16", set_name=NOON, scene=True, subject="mum", shot="medium",
        card="Vampire Mum waves from dark porch shade pointing anxiously out toward blazing square",
        figs={
            "mum": {"at": [-14.8, 0.0, -0.5], "facing": -35, "look": [2.0, 0.4, 4.2]},
            "kid": {"at": [-12.6, 0.0, -0.4], "facing": -65, "look": "mum"},
            "pip": {"at": [1.0, 0.0, -0.4], "facing": 55, "look": "mum"},
        },
        acts={"mum": [{"kind": "wave", "f": "@waved", "side": "r", "len": 28},
                      {"kind": "expr", "f": 4, "expr": "worried"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [2.5, 0.0, 4.2], "facing": 20, "scale": 0.72},
               {"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=50, fov_to=44, elevation=10, elevation_to=6, azimuth=-24, azimuth_to=-6))

    # 17 Shiny golden lunch sitting out alone on blazing sunlit center sand (`z=4.2`)
    f.place("pip", [1.0, 0.0, 1.8], facing=25, look=[2.5, 0.3, 4.2], set_name=NOON, cut=True)
    f.shot("17", set_name=NOON, scene=True, subject="pip", shot="three_quarter",
        card="Golden lunch sits gleaming in bright midday sun square while Pip watches across square",
        figs={
            "pip": {"at": [1.0, 0.0, 1.8], "facing": 25, "look": [2.5, 0.3, 4.2]},
        },
        acts={"pip": [{"kind": "nod", "f": 12, "len": 16}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [2.5, 0.0, 4.2], "facing": 20, "scale": 0.78},
               {"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True, "glints": [{"f": 10, "actor": "pip", "color": "#ffd84d"}]},
        cam=dict(fov=54, fov_to=48, elevation=12, elevation_to=8, azimuth=-18, azimuth_to=6))

    # 18 Mum calls softly (talk on mum!)
    f.place("mum", [-14.8, 0.0, -0.5], facing=-35, look="kid", set_name=NOON, cut=True)
    f.place("kid", [-12.6, 0.0, -0.4], facing=-65, look="mum", set_name=NOON, cut=True)
    f.shot("18", set_name=NOON, scene=True, subject="mum", shot="medium", speak="mum",
        card="Close-up on pale uneven Vampire Mum speaking nervously across street",
        figs={
            "mum": {"at": [-14.8, 0.0, -0.5], "facing": -35, "look": "kid"},
            "kid": {"at": [-12.6, 0.0, -0.4], "facing": -65, "look": "mum"},
        },
        acts={"mum": [{"kind": "talk", "f": 0, "len": "end"}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [2.5, 0.0, 4.2], "facing": 20, "scale": 0.78}],
        raw={"sunDisc": True, "bells": [{"at": [18, 3, -2], "rings": [18, 30]}]},
        cam=dict(fov=44, fov_to=39, elevation=6, elevation_to=3, azimuth=-14, azimuth_to=4))

    # 19 Kid steps bravely one foot onto blazing sunny sand -> white smoke BURSTS!
    f.shot("19", set_name=NOON, subject="kid", shot="medium",
        card="Kid steps out from shadow edge onto sunny sand and white smoke explodes around head",
        figs={
            "kid": f.walk("kid", [-11.5, 0.0, 2.5], frames=34, look=[2.5, 0.4, 4.2]),
            "mum": {"at": "prev", "look": "kid"},
        },
        acts={"kid": [{"kind": "hurt", "f": "@smoke"},
                      {"kind": "badge", "f": "@smoke", "badge": "!", "len": 26},
                      {"kind": "expr", "f": "@smoke", "expr": "shock"}],
              "mum": [{"kind": "panicJump", "f": "@smoke", "len": 18}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [2.5, 0.0, 4.2], "facing": 20, "scale": 0.78}],
        raw={"sunDisc": True, "bursts": [{"f": "@smoke", "at": [-11.5, 0.9, 2.5], "colors": ["#f5f5f5", "#c8ccd4", "#ff7733"]},
                                       {"f": 42, "at": [-11.5, 1.05, 2.5], "colors": ["#f8f9fb", "#d2d6de", "#ff8844"]}]},
        cam=dict(fov=48, fov_to=43, elevation=10, elevation_to=7, azimuth=-22, azimuth_to=-4))

    # 20 Ears burn painfully -> Kid dives fast back under dark porch awning shadow!
    f.shot("20", set_name=NOON, subject="kid", shot="three_quarter",
        card="Smoking vampire kid bolts backward into cool dark porch shadow shielding head",
        figs={
            "kid": f.walk("kid", [-13.4, 0.0, -0.4], frames=30, gait="run", look=[2.5, 0.4, 4.2]),
            "mum": {"at": "prev", "look": "kid"},
        },
        acts={"kid": [{"kind": "headGrab", "f": 4, "len": 26}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [2.5, 0.0, 4.2], "facing": 20, "scale": 0.78}],
        raw={"sunDisc": True, "bursts": [{"f": 6, "at": [-12.2, 0.85, 1.2], "colors": ["#e6e9ef", "#b4b9c2"]}]},
        cam=dict(fov=50, fov_to=45, elevation=12, elevation_to=8, azimuth=16, azimuth_to=-4))

    # 21 From bakery shade edge, tanned Pip calmly steps forward reaching toward Mum's gold lunch
    f.place("pip", [1.6, 0.0, 2.2], facing=0, look=[2.5, 0.4, 4.2], set_name=NOON, cut=True)
    f.shot("21", set_name=NOON, scene=True, subject={"targets": ["pip", [2.5, 0.4, 4.2]], "facing": 0}, shot="wide",
        card="Pip leaves dark bakery awning walking boldly out into full sun toward gold lunch",
        figs={
            "pip": f.walk("pip", [2.3, 0.0, 3.6], frames=38, start=4, look=[2.5, 0.4, 4.2]),
        },
        acts={"pip": [{"kind": "reach", "f": "@reached", "target": [2.5, 0.4, 4.2], "len": 20},
                      {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [2.5, 0.0, 4.2], "facing": 20, "scale": 0.78},
               {"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=58, fov_to=52, elevation=10, elevation_to=6, azimuth=-14, azimuth_to=10))

    # 22 Pip walks steadily across blinding noon sand carrying Mum's gold lunch without smoking once!
    f.shot("22", set_name=NOON, subject="pip", shot="low_angle",
        card="Heroic track across sunny center plaza: Pip walks calmly holding gold block w/ ZERO smoke",
        figs={
            "pip": f.walk("pip", [-11.5, 0.0, 2.2], frames=68, start=2, look=[-12.0, 0.8, 4.5]),
            "vk1": {"at": [-4.0, 0.0, 0.2], "facing": 25, "look": "pip"},
            "vk2": {"at": [-0.5, 0.0, 0.2], "facing": 25, "look": "pip"},
        },
        acts={"pip": [{"kind": "present", "f": 6, "len": 9999}],
              "vk1": [{"kind": "doubleTake", "f": 20, "len": 18}],
              "vk2": [{"kind": "badge", "f": 24, "badge": "!", "len": 24}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 1.15}],
        raw={"sunDisc": True},
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=6, azimuth=-28, azimuth_to=-10))

    # 23 Pip hands shiny gold lunch into Mum's pale hands while kids gasp!
    f.shot("23", set_name=NOON, scene=True, subject="two:mum,pip", shot="two_shot",
        card="Pip sets shiny gold lunch safely to Mum as kids watch amazed",
        figs={
            "pip": f.walk("pip", [-13.2, 0.0, 0.4], frames=28, look="mum"),
            "mum": {"at": [-14.8, 0.0, -0.5], "facing": -10, "look": "cam"},
            "kid": {"at": [-13.4, 0.0, -0.4], "facing": -10, "look": "pip"},
        },
        acts={"pip": [{"kind": "present", "f": 0, "target": [-14.8, 1.0, -0.5], "len": 24}],
              "mum": [{"kind": "reach", "f": "@Mum's", "target": [-13.2, 0.8, 0.4], "len": 24},
                      {"kind": "expr", "f": "@Mum's", "expr": "happy"}],
              "kid": [{"kind": "expr", "f": "@gasped", "expr": "shock"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "mum", "scale": 1.15}],
        raw={"sunDisc": True},
        cam=dict(fov=50, fov_to=45, elevation=9, elevation_to=5, azimuth=-14, azimuth_to=8))

    # ================= ACT IV: WATER BUCKET UMBRELLA RESCUE =================
    # 24 Pip raises his dripping water bucket high above both their heads!
    f.shot("24", set_name=NOON, scene=True, subject="two:kid,pip", shot="three_quarter",
        card="Pip holds full iron water_bucket high overhead creating cascading shade water spray",
        figs={
            "pip": f.walk("pip", [-11.8, 0.0, 0.8], frames=20, look="kid"),
            "kid": {"at": [-13.0, 0.0, 0.8], "facing": -20, "look": "pip"},
        },
        acts={"pip": [{"kind": "lift", "f": "@raised", "len": 9999}],
              "kid": [{"kind": "lookUp", "f": "@raised", "len": 24}]},
        props=[{"id": "umbrellabucket", "item": "water_bucket", "at": [-12.4, 1.48, 0.8], "facing": 0, "scale": 1.15}],
        raw={"sunDisc": True,
             "bursts": [{"f": "@raised", "at": [-12.4, 1.38, 0.8], "colors": ["#4eb8ff", "#9ce0ff", "#e8f8ff"]},
                        {"f": 42, "at": [-12.4, 1.25, 0.8], "colors": ["#4eb8ff", "#9ce0ff", "#ffffff"]}]},
        cam=dict(fov=50, fov_to=45, elevation=7, elevation_to=4, azimuth=-14, azimuth_to=6))

    # 25 "Step right under the waterfall with me," Pip grins (talk on pip!)
    f.shot("25", set_name=NOON, subject="two:kid,pip", shot="medium", speak="pip",
        card="Close reaction on warm grinning Pip inviting pale vampire Kid under water canopy",
        figs={
            "pip": {"at": "prev", "facing": 15, "look": "kid"},
            "kid": {"at": "prev", "facing": -15, "look": "pip"},
        },
        acts={"pip": [{"kind": "talk", "f": 0, "len": "@grinned"},
                      {"kind": "expr", "f": 0, "expr": "happy"},
                      {"kind": "lift", "f": 0, "len": 9999}],
              "kid": [{"kind": "nod", "f": "@me", "len": 16}]},
        props=[{"id": "umbrellabucket", "item": "water_bucket", "at": [-12.4, 1.48, 0.8], "facing": 0, "scale": 1.15}],
        raw={"sunDisc": True,
             "bursts": [{"f": 12, "at": [-12.4, 1.35, 0.8], "colors": ["#57bfff", "#aee6ff"]},
                        {"f": 46, "at": [-12.4, 1.25, 0.8], "colors": ["#4eb8ff", "#9ce0ff", "#ffffff"]}]},
        cam=dict(fov=48, fov_to=43, elevation=7, elevation_to=4, azimuth=12, azimuth_to=-6))

    # 26 Cool water splashes across pale Kid as he steps boldly into bright noon!
    f.shot("26", set_name=NOON, subject="two:kid,pip", shot="two_shot",
        card="Kid steps smoothly from porch shadow under Pip's water splashes right into sun — NO smoke!",
        figs={
            "kid": f.walk("kid", [-11.8, 0.0, 2.2], frames=34, look="pip"),
            "pip": f.walk("pip", [-10.8, 0.0, 2.2], frames=34, look="kid"),
        },
        acts={"pip": [{"kind": "lift", "f": 0, "len": 9999}],
              "kid": [{"kind": "expr", "f": "@splashed", "expr": "happy_tears"}]},
        props=[{"id": "umbrellabucket", "item": "water_bucket", "at": [-11.3, 1.48, 2.2], "facing": 0, "scale": 1.15}],
        raw={"sunDisc": True,
             "props": {"umbrellabucket": [{"f": 0, "at": [-12.4, 1.48, 0.8]}, {"f": 34, "at": [-11.3, 1.48, 2.2]}]},
             "bursts": [{"f": "@splashed", "at": [-11.3, 1.35, 2.2], "colors": ["#4eb8ff", "#a4e2ff", "#ffffff"]},
                        {"f": 42, "at": [-11.3, 1.3, 2.2], "colors": ["#4eb8ff", "#9ce0ff", "#ffffff"]}]},
        cam=dict(fov=52, fov_to=46, elevation=9, elevation_to=5, azimuth=-16, azimuth_to=6))

    # 27 Together they walk triumphantly across bright sunlit plaza under water shield!
    f.place("kid", [-5.5, 0.0, 3.0], facing=-90, look="pip", set_name=NOON, cut=True)
    f.place("pip", [-4.3, 0.0, 3.0], facing=-90, look="kid", set_name=NOON, cut=True)
    f.shot("27", set_name=NOON, scene=True, subject="two:kid,pip", shot="wide",
        card="Side-by-side march across sunny golden sand square while blue water droplets shimmer",
        figs={
            "kid": f.walk("kid", [-1.0, 0.0, 3.0], frames=54, start=2, look="pip"),
            "pip": f.walk("pip", [0.2, 0.0, 3.0], frames=54, start=2, look="kid"),
            "vk1": {"at": [-2.5, 0.0, 0.0], "facing": -10, "look": "kid"},
        },
        acts={"pip": [{"kind": "lift", "f": 0, "len": 9999}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "bounce", "f": 10, "n": 3, "every": 14, "hop": 0.14}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "vk1": [{"kind": "badge", "f": 24, "badge": "heart", "len": 32}]},
        props=[{"id": "umbrellabucket", "item": "water_bucket", "at": [-2.5, 1.52, 3.0], "facing": 0, "scale": 1.15}],
        raw={"sunDisc": True,
             "props": {"umbrellabucket": [{"f": 2, "at": [-4.9, 1.52, 3.0]}, {"f": 56, "at": [-0.4, 1.52, 3.0]}]},
             "bursts": [{"f": 16, "at": [-3.6, 1.4, 3.0], "colors": ["#4cb4ff", "#a4e2ff"]},
                        {"f": 44, "at": [-1.4, 1.4, 3.0], "colors": ["#4cb4ff", "#ffffff"]}]},
        cam=dict(fov=56, fov_to=50, elevation=10, elevation_to=6, azimuth=32, azimuth_to=12))

    # 28 Mum claps by bakery awning while baker & cheering kids celebrate!
    f.place("baker", [4.2, 0.0, 1.5], facing=65, look="kid", set_name=NOON, cut=True)
    f.shot("28", set_name=NOON, scene=True, subject="mum", shot="three_quarter",
        card="Town cheering celebration: Mum beaming, baker & kids jumping with heart & cheer badges",
        figs={
            "mum": {"at": [1.8, 0.0, -0.2], "facing": 10, "look": "kid"},
            "kid": {"at": [0.5, 0.0, 2.8], "facing": -160, "look": "mum"},
            "pip": {"at": [2.2, 0.0, 2.8], "facing": 160, "look": "mum"},
            "baker": {"at": [4.2, 0.0, 1.5], "facing": 65, "look": "kid"},
            "vk1": {"at": [-2.0, 0.0, 2.2], "facing": -70, "look": "kid"},
            "vk2": {"at": [5.2, 0.0, 3.0], "facing": 75, "look": "kid"},
        },
        acts={"mum": [{"kind": "wave", "f": 4, "side": "r", "len": 28}, {"kind": "expr", "f": 0, "expr": "happy_tears"}],
              "vk1": [{"kind": "bounce", "f": 8, "n": 2, "every": 14, "hop": 0.25}],
              "vk2": [{"kind": "bounce", "f": 12, "n": 2, "every": 14, "hop": 0.25}],
              "baker": [{"kind": "wave", "f": 10, "side": "l", "len": 26}]},
        raw={"sunDisc": True},
        cam=dict(fov=56, fov_to=50, elevation=11, elevation_to=7, azimuth=-22, azimuth_to=8))

    # ================= ACT V: EMOTIONAL DUSK REVEAL & FRIENDSHIP =================
    # 29 Sunset glow by big shade oak tree (`town-sunset`, in_this_town_sad.m4a begins!)
    f.place("kid", [9.2, 0.0, 0.2], facing=-75, look="pip", set_name=DUSK)
    f.place("pip", [11.2, 0.0, 0.4], facing=75, look="kid", set_name=DUSK)
    f.shot("29", set_name=DUSK, scene=True, subject="kid", shot="two_shot",
        card="Quiet warm dusk under oak shade tree as pale vampire Kid turns gently to ask Pip",
        figs={
            "kid": {"at": [9.2, 0.0, 0.2], "facing": -75, "look": "pip"},
            "pip": {"at": [11.2, 0.0, 0.4], "facing": 75, "look": "kid"},
        },
        acts={"kid": [{"kind": "headDrop", "f": 6, "len": 22}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        cam=dict(fov=46, fov_to=40, elevation=8, elevation_to=5, azimuth=-22, azimuth_to=-6))

    # 30 Kid asks softly (talk on kid!)
    f.shot("30", set_name=DUSK, subject="kid", shot="over_shoulder", speak="kid",
        card="Intimate closeup on pale blotchy vampire Kid asking Pip softly in warm dusk light",
        figs={
            "kid": {"at": "prev", "look": "pip"},
            "pip": {"at": "prev", "look": "kid"},
        },
        acts={"kid": [{"kind": "talk", "f": 0, "len": "end"}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        cam=dict(fov=38, fov_to=34, elevation=5, elevation_to=2, azimuth=-14, azimuth_to=2))

    # 31 Following silent 1.2s breath pause: Pip smiles showing golden charm & water bucket
    f.shot("31", set_name=DUSK, subject="pip", shot="two_shot",
        card="Post-silence reveal: warm smiling Pip holds up bucket & golden charm against golden twilight",
        figs={
            "pip": {"at": "prev", "look": "kid"},
            "kid": {"at": "prev", "look": "pip"},
        },
        acts={"pip": [{"kind": "present", "f": 8, "target": [9.2, 0.8, 0.2], "len": 26},
                      {"kind": "expr", "f": 4, "expr": "happy"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"glints": [{"f": 12, "actor": "pip", "color": "#ffd84d"}]},
        cam=dict(fov=40, fov_to=35, elevation=5, elevation_to=2, azimuth=16, azimuth_to=-2))

    # 32 "I wanted to feel what your world felt like in bright daylight." (talk on pip!)
    f.shot("32", set_name=DUSK, subject="pip", shot="medium", speak="pip",
        card="Emotional face closeup on Pip speaking gently from the heart",
        figs={
            "pip": {"at": "prev", "look": "kid"},
            "kid": {"at": "prev", "look": "pip"},
        },
        acts={"pip": [{"kind": "talk", "f": 0, "len": "end"}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "expr", "f": "@bright", "expr": "happy_tears"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        cam=dict(fov=36, fov_to=33, elevation=4, elevation_to=1, azimuth=14, azimuth_to=-2))

    # 33 "Nobody should have to cross every sunny day entirely on their own." (two-shot heart!)
    f.shot("33", set_name=DUSK, subject="two:kid,pip", shot="two_shot", speak="pip",
        card="Warm emotional two-shot: tanned Pip & pale uneven Kid smiling side by side under shade oak",
        figs={
            "pip": {"at": [10.8, 0.0, 0.6], "facing": 25, "look": "kid"},
            "kid": {"at": [9.4, 0.0, 0.4], "facing": -25, "look": "pip"},
        },
        acts={"pip": [{"kind": "talk", "f": 0, "len": "end"}, {"kind": "badge", "f": "@own", "badge": "heart", "len": 32}],
              "kid": [{"kind": "nod", "f": "@sunny", "len": 20}, {"kind": "expr", "f": 0, "expr": "happy_tears"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        cam=dict(fov=54, fov_to=48, elevation=8, elevation_to=4, azimuth=-14, azimuth_to=8))

    # 34 Next day bright noon: Pip still chooses cool shady path right alongside Kid!
    f.place("kid", [-0.6, 0.0, -0.4], facing=-90, look=[4.0, 0.8, -0.4], set_name=NOON, cut=True)
    f.place("pip", [-1.8, 0.0, -0.4], facing=-90, look="kid", set_name=NOON, cut=True)
    f.shot("34", set_name=NOON, scene=True, subject={"targets": ["kid", "pip"], "facing": 0}, shot="three_quarter",
        card="Bright midday town: Pip & Kid happily walk cool bakery roof shade side-by-side",
        figs={
            "kid": f.walk("kid", [1.4, 0.0, -0.4], start=2, frames=56, look="pip", set_name=NOON),
            "pip": f.walk("pip", [0.2, 0.0, -0.4], start=2, frames=56, look="kid", set_name=NOON),
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}],
              "pip": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip"}],
        raw={"sunDisc": True},
        cam=dict(fov=60, fov_to=54, elevation=10, elevation_to=6, azimuth=-8, azimuth_to=8))

    # 35 Every glowing sunset: hang trusty water bucket beside big shade oak tree
    f.place("kid", [9.2, 0.0, 0.2], facing=-130, look=[10.0, 2.0, -1.8], set_name=DUSK, cut=True)
    f.place("pip", [11.0, 0.0, 0.4], facing=135, look=[10.0, 2.0, -1.8], set_name=DUSK, cut=True)
    f.shot("35", set_name=DUSK, scene=True, subject=f.point([10.0, 1.4, -0.8], h=2.4), shot="medium",
        card="Golden sunset under oak tree: Pip hangs bucket cleanly on post while Kid smiles up",
        figs={
            "pip": {"at": [11.0, 0.0, 0.4], "facing": 135, "look": [10.0, 2.0, -1.8]},
            "kid": {"at": [9.2, 0.0, 0.2], "facing": -130, "look": [10.0, 2.0, -1.8]},
        },
        acts={"pip": [{"kind": "reach", "f": "@hang", "target": [10.0, 2.0, -1.8], "len": 26},
                      {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "happy_tears"}]},
        props=[{"id": "treebucket", "item": "water_bucket", "at": [10.0, 2.1, -1.8], "facing": 0, "scale": 0.9}],
        cam=dict(fov=46, fov_to=41, elevation=10, elevation_to=6, azimuth=-20, azimuth_to=6))

    # 36 Behind walk side-by-side into glowing golden dusk horizon, fade cleanly to black
    f.place("kid", [7.6, 0.0, 2.6], facing=90, look=[2.0, 0.9, 3.0], set_name=DUSK, cut=True)
    f.place("pip", [7.8, 0.0, 3.7], facing=90, look=[2.0, 0.9, 3.0], set_name=DUSK, cut=True)
    f.shot("36", set_name=DUSK, scene=True, subject="kid", shot="wide",
        card="Wholesome ending: pale Kid & tanned Pip walk peacefully home together into glowing sunset",
        figs={
            "kid": f.walk("kid", [5.2, 0.0, 2.6], frames=72, start=2, look="pip"),
            "pip": f.walk("pip", [5.4, 0.0, 3.7], frames=72, start=2, look="kid"),
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}],
              "pip": [{"kind": "wave", "f": 16, "side": "l", "len": 20}]},
        props=[{"id": "treebucket", "item": "water_bucket", "at": [10.0, 2.1, -1.8], "facing": 0, "scale": 0.9}],
        raw={"fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]]},
        cam=dict(fov=56, fov_to=52, elevation=10, elevation_to=6, azimuth=162, azimuth_to=176))

    f.write(proj_dir)


def main() -> None:
    build(PROJ)


if __name__ == "__main__":
    main()
