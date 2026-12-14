#!/usr/bin/env python3
"""
Copy-paste runnable template for a `server-lore` SMP story matching `ServerLoreReference.mp4`:
  - Bright colorful SMP village spawn (`server-shaders`), player nametags (`tag`)
  - Translucent `chatHud` join/banter/live-typing lines
  - Circle of spawn Oak `signs` + clue sign (`Mi casa`) + floating `?` `worldMarks`
  - Natural crouch greeting bobs + real `sad`/`happy_tears` expressions (no `look: cam` spam!)
  - Rock-steady level camera (`roll=0`) + aerial sign reveal + ending `<Subscribed>` `endToast`

Usage:
  python3 templates/server_lore_template.py <slug>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder, Stage


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    st = Stage(sky="day", fog_near=28, fog_far=96)
    st.set_ground(x0=-20, x1=26, z0=-12, z1=14, path_z=(2, 7), path_block="cobblestone")
    st.add_trees([-14, -9, 14, 20], z=-8, h=5)
    h1 = st.add_house(-6, z0=-4, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    # Cozy cabin further down the trail for the personal clue discovery
    h2 = st.add_house(10, z0=-4, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)
    st.add_lamp(-1, 2, lit=True)
    st.add_lamp(8, 2, lit=True)
    Stage.write_variant(sets_dir, "spawn", st.build_voxel("spawn"), backdrop_seed=77)

    spots = {
        "spawn_center": [1.0, 0.0, 4.6],
        "cabin_door": h2["door_at"],
        "cabin_front": h2["front"],
        "h1_front": h1["front"],
    }
    Stage.write_anchors(
        sets_dir,
        "spawn",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["spawn_center"], "owner": spots["cabin_front"]},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("server-lore", slug=proj_dir.name)

    # 01 HOOK: Mateo joins spawn silently and crouches to greet everyone (no dialogue needed)
    sb.add_shot(
        "01",
        set_name="spawn",
        subject="hero",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": {"at": [-0.5, 0.0, 4.8], "facing": -20, "tag": "Mateo", "look": "friend"},
            "friend": {"at": [1.5, 0.0, 4.8], "facing": 40, "tag": "Sunny", "look": "hero"},
            "griefer": {"at": [3.0, 0.0, 5.2], "facing": 35, "tag": "Kai", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 10, "len": 28, "n": 2}],
            "friend": [{"kind": "wave", "f": 8, "len": 24}],
            "griefer": [{"kind": "expr", "f": 14, "expr": "worried"}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 4, "text": "Mateo joined the game"},
                {"f": 18, "sender": "Sunny", "senderColor": "#fde047", "text": "hi!"},
            ]},
        },
    )

    # 02 MISUNDERSTANDING: Kai mocks him in chat ("so rude") while Mateo walks home hurt
    sb.add_shot(
        "02",
        set_name="spawn",
        subject="two:hero,griefer",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"walk": {"via": ["prev", [2.0, 0.0, 5.0]], "start": 0, "speed": 0.06}, "facing": -50, "tag": "Mateo", "look": "griefer"},
            "griefer": {"at": "prev", "facing": 45, "tag": "Kai", "look": "hero"},
            "friend": {"at": "prev", "facing": 25, "tag": "Sunny", "look": "hero"},
        },
        acts={
            "griefer": [{"kind": "point", "f": 14, "target": [2.0, 1.1, 5.0], "len": 26}, {"kind": "expr", "f": 10, "expr": "angry"}],
            "hero": [{"kind": "expr", "f": 16, "expr": "sad"}],
        },
        raw={
            "worldMarks": [{"at": [2.0, 2.5, 5.0], "text": "?", "color": "#ffffff", "scale": 1.2, "from": 8}],
            "chatHud": {"lines": [
                {"f": 6, "text": "Mateo crouched again..."},
                {"f": 22, "sender": "Kai", "senderColor": "#fca5a5", "text": "so rude"},
            ]},
        },
    )

    # 03 OWNER DISCOVERS CLUE (cabin down the trail): "Mi casa" Oak sign unlocks the secret!
    sb.add_shot(
        "03",
        set_name="spawn",
        cut=True,
        subject="owner",
        shot="over_shoulder",
        elevation=6,
        figs={
            "owner": {"at": [11.2, 0.0, 4.6], "facing": 0, "tag": "Owner", "look": [12.4, 1.2, 1.2]},
            "hero": {"at": [13.8, 0.0, 4.8], "facing": 45, "tag": "Mateo", "look": "owner"},
        },
        acts={
            "owner": [{"kind": "badge", "f": 14, "len": 36, "badge": "!"}, {"kind": "expr", "f": 18, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "sad"}],
        },
        raw={
            "signs": [{"at": [12.4, 0.0, 1.2], "facing": 0, "text": "Mi casa", "w": 1.9, "h": 0.9, "post": 1.4, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
            "chatHud": {"lines": [{"f": 10, "sender": "Owner", "senderColor": "#ffd84d", "text": "he only speaks Spanish!"}]},
        },
    )

    # 04 HEARTFELT CRYING REACTION: Mateo turns around crying happy_tears when he reads Owner's welcome sign
    sb.add_shot(
        "04",
        set_name="spawn",
        subject="face:hero",
        shot="reaction_closeup",
        figs={
            "hero": {"at": "prev", "facing": 15, "tag": "Mateo", "look": "owner"},
            "owner": {"at": "prev", "facing": -35, "tag": "Owner", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 10, "expr": "happy_tears"}],
            "owner": [{"kind": "nod", "f": 16, "n": 2}],
        },
    )

    # 05 WHOLE-SPAWN SIGN REVEAL: Clean high-angle shot showing the town circle + Hola Mateo signs!
    sb.add_shot(
        "05",
        set_name="spawn",
        cut=True,
        subject={"targets": ["hero", "owner", "friend"], "pad": 2.4},
        shot="high_angle",
        elevation=28,
        figs={
            "hero": {"at": [-0.2, 0.0, 4.8], "facing": -10, "tag": "Mateo"},
            "owner": {"at": [1.8, 0.0, 4.8], "facing": 25, "tag": "Owner", "look": "hero"},
            "friend": {"at": [-2.2, 0.0, 4.8], "facing": -25, "tag": "Sunny", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 14, "len": 32, "n": 3}],
            "owner": [{"kind": "crouch", "f": 14, "len": 32, "n": 3}],
            "friend": [{"kind": "crouch", "f": 14, "len": 32, "n": 3}],
        },
        raw={
            "signs": [
                {"at": [0.0, 0.0, 1.8], "facing": 0, "text": "Hola Mateo!", "w": 2.1, "h": 0.9, "post": 1.6, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
                {"at": [2.6, 0.0, 1.8], "facing": 0, "text": "Amigos <3", "w": 1.9, "h": 0.9, "post": 1.6, "planks": "block/birch_planks", "lit": [[0, 0.95]]},
            ],
            "chatHud": {"lines": [{"f": 12, "sender": "Mateo", "senderColor": "#4ade80", "text": "Amigos_"}]},
        },
    )

    # 06 PAYOFF & SUBSCRIBED TOAST: Level celebratory farewell + Subscribed pill
    sb.add_shot(
        "06",
        set_name="spawn",
        subject="two:hero,owner",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": 0, "tag": "Mateo"},
            "owner": {"at": "prev", "facing": 15, "tag": "Owner", "look": "hero"},
            "friend": {"at": "prev", "facing": -15, "tag": "Sunny", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 8, "len": 30}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "owner": [{"kind": "thumbsUp", "f": 12, "len": 32}],
            "friend": [{"kind": "wave", "f": 10, "len": 30}],
        },
        raw={"endToast": {"f": 16, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "server-lore-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
