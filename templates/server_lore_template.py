#!/usr/bin/env python3
"""
Runnable starter for a `server-lore` story in the current reference shape
(see topics/server-lore/SCRIPT.md):
  hook (forbidden action + emotional goal, Frame 0) -> rule + repeated failure montage ->
  ritual calls/messages + dead-end quiet -> parent/person reversal -> warm payoff -> story-locked CTA.

The sample below is ONE fresh example ("built straight up to reach Mom") that demonstrates the engine:
bright SMP spawn, nametags, chatHud, a staged dirt tower, body acting, walk paths, endToast.
Replace the story/sets for your own premise; never copy a reference plot.
Faces are vanilla skins: `expr` acts stay for gates, but emotion must read from body acting, camera, props and light.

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
from prefabs import (
    build_cast,
    glyph_line,
    make_crown_prop,
    make_sign_board,
    sub_shot,
    walk_path,
)


def build_sets(proj_dir: Path) -> None:
    """Film #4-density enclosed village sets (deep ground, 360° tree ring, market stall, library, glass cage)."""
    TOWER = (3, 1)  # 1x1 dirt/plank tower in the plaza; actor spots stay clear of this column
    sets_dir = proj_dir / "sets"
    spots_map = {}
    for set_id, sky, seed in (("spawn", "day", 77), ("spawn-night", "night", 78)):
        st = Stage(sky=sky)
        plaza = st.add_dressed_plaza(sky=sky)
        stall = st.add_market_stall(x0=6, z0=-2, display_block="diamond_block")
        lib = st.add_library(x0=-12, z0=-5, w=9, d=6)
        # visible block tower the hero keeps building (0..7 high) so "built straight up" is on screen
        for y in range(0, 8):
            st.set(TOWER[0], y, TOWER[1], "dirt" if y % 3 else "oak_planks")
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
        spots_map = {
            "spawn_center": plaza["plaza_front"],
            "stall_counter": stall["counter"],
            "library_door": lib["door_front"],
            "sign_board": lib["sign_board"],
        }
    shot_sets = {"01": "spawn", "02": "spawn", "03": "spawn", "04": "spawn-night", "05": "spawn-night", "06": "spawn", "07": "spawn"}
    Stage.write_anchors(
        sets_dir,
        "spawn",
        ["01", "02", "03", "04", "05", "06", "07"],
        {
            "hero": spots_map["spawn_center"],
            "mom": [1.8, 0.0, 4.8],
            "friend": [2.4, 0.0, 3.2],
            "tower": [TOWER[0], 4.0, TOWER[1]],
        },
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots_map, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    TOWER = (3, 1)
    cast = build_cast({
        "hero": "server_hero",
        "mom": "server_friend_b",
        "friend": "server_friend_a",
        "villager": "server_griefer",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)
    TOP = [TOWER[0], 6.0, TOWER[1]]

    # 01 HOOK: forbidden build + goal right on Frame 0 (Film #4 sign board, glyph_line, multi-act life)
    sb.add_shot(
        "01",
        set_name="spawn",
        subject="two:hero,friend",
        shot="three_quarter",
        elevation=6,
        fov=48,
        fov_to=44,
        figs={
            "hero": {"at": [-0.5, 0.0, 4.8], "facing": -137, "tag": "Leo", "look": TOP},
            "friend": {"at": [1.5, 0.0, 5.0], "facing": 95, "tag": "Mia", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "point", "f": 8, "len": 28, "target": TOP}, {"kind": "nod", "f": 38, "n": 2}, {"kind": "expr", "f": 6, "expr": "excited"}],
            "friend": [{"kind": "doubleTake", "f": 6, "len": 16}, {"kind": "wave", "f": 20, "len": 22}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
        actions=[{"do": "pickup", "who": "hero", "item": "dirt", "from": [0.6, 0.0, 4.4], "f": 8}],
        raw={
            "blockProps": [make_sign_board([-8.5, 2.125, 1.03])],
            "worldMarks": glyph_line("OPEN", -8.5, 2.62, 1.12, 0.34, "#facc15"),
            "chatHud": {"lines": [
                {"f": 4, "text": "Leo joined the game"},
                {"f": 20, "sender": "Mia", "senderColor": "#fde047", "text": "you built straight up again?!"},
            ]},
        },
    )

    # 02 RULE: friend points at the tower; hero looks up at the sky where Mom is
    sb.add_shot(
        "02",
        set_name="spawn",
        subject="friend",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -137, "tag": "Leo", "look": TOP},
            "friend": {"at": "prev", "facing": -159, "tag": "Mia", "look": "hero"},
        },
        acts={
            "friend": [{"kind": "point", "f": 6, "len": 30, "target": TOP}, {"kind": "headShake", "f": 18, "len": 18}, {"kind": "expr", "f": 8, "expr": "worried"}],
            "hero": [{"kind": "nod", "f": 16, "n": 2}, {"kind": "expr", "f": 20, "expr": "worried"}],
        },
        raw={"worldMarks": [{"at": [TOWER[0], 7.4, TOWER[1]], "text": "!", "color": "#ffd84d", "scale": 1.1, "from": 8}]},
    )

    # 03 FAIL MONTAGE: quick repeat of climbing/falling attempts (same action, faster)
    sb.add_shot(
        "03",
        set_name="spawn",
        subject="hero",
        shot="wide",
        elevation=12,
        figs={
            "hero": walk_path(["prev", [1.0, 0.0, 4.3]], speed=0.10, facing=-137, tag="Leo", look=TOP),
            "friend": {"at": "prev", "facing": 95, "tag": "Mia", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "panicJump", "f": 10, "len": 20}, {"kind": "headDrop", "f": 26, "len": 24}, {"kind": "expr", "f": 12, "expr": "shock"}],
            "friend": [{"kind": "headShake", "f": 12, "len": 20}],
        },
        raw={"chatHud": {"lines": [
            {"f": 8, "sender": "Mia", "senderColor": "#fde047", "text": "that's the third tower today"},
        ]}},
    )

    # 04 RITUAL: every night he messages Mom how high he got (chatHud shows the call ritual)
    sb.add_shot(
        "04",
        set_name="spawn-night",
        subject="face:hero",
        shot="reaction_closeup",
        cut=True,
        figs={
            "hero": {"at": [-0.5, 0.0, 4.8], "facing": -137, "tag": "Leo", "look": TOP},
            "friend": {"at": [1.5, 0.0, 5.0], "facing": 95, "tag": "Mia", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 14, "len": 24}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "friend": [{"kind": "nod", "f": 20, "n": 2}],
        },
        raw={"chatHud": {"lines": [
            {"f": 4, "sender": "Leo", "senderColor": "#4ade80", "text": "hi mom, 6 blocks high today"},
            {"f": 22, "text": "Leo ran out of blocks."},
        ]}},
    )

    # 05 DEAD END QUIET: no message tonight; Mom types that she is logging in
    sb.add_shot(
        "05",
        set_name="spawn-night",
        subject="hero",
        shot="over_shoulder",
        elevation=6,
        sub_shots=[
            sub_shot("over_shoulder", "hero", 0, "mid", azimuth=14, elevation=6, fov=46),
            sub_shot("three_quarter", {"at": TOP, "h": 7}, "mid", azimuth=-16, elevation=8, fov=50),
        ],
        figs={
            "hero": {"at": "prev", "facing": -137, "tag": "Leo", "look": TOP},
            "friend": {"at": "prev", "facing": 95, "tag": "Mia", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 6, "len": 28}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "friend": [{"kind": "wave", "f": 24, "len": 20}],
        },
        raw={"chatHud": {"lines": [
            {"f": 4, "text": "Mom joined the game"},
            {"f": 18, "sender": "Mom", "senderColor": "#f472b6", "text": "I know the rule. Watch me."},
        ]}},
    )

    # 06 PAYOFF: Mom lands right beside him (same forbidden tower behind them)
    sb.add_shot(
        "06",
        set_name="spawn",
        cut=True,
        subject="two:hero,mom",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": [0.0, 0.0, 4.8], "facing": -10, "tag": "Leo", "look": "mom"},
            "mom": {"at": [1.8, 0.0, 4.8], "facing": 20, "tag": "Mom", "look": "hero"},
            "friend": {"at": [3.0, 0.0, 5.2], "facing": 30, "tag": "Mia", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 8, "len": 28}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "mom": [{"kind": "reach", "f": 10, "len": 22, "target": [0.4, 1.1, 4.8]}, {"kind": "expr", "f": 8, "expr": "happy"}],
            "friend": [{"kind": "thumbsUp", "f": 12, "len": 26}],
        },
        raw={"worldMarks": [{"at": [TOWER[0], 7.4, TOWER[1]], "text": "!", "color": "#4ade80", "scale": 1.1, "from": 4}]},
    )

    # 07 STORY CTA: final warm two-shot + Subscribed toast (CTA only in final beat)
    sb.add_shot(
        "07",
        set_name="spawn",
        cut=True,
        subject="two:hero,mom",
        shot="reaction_closeup",
        elevation=4,
        figs={
            "hero": {"at": [0.0, 0.0, 4.8], "facing": -5, "tag": "Leo", "look": "mom"},
            "mom": {"at": [1.8, 0.0, 4.8], "facing": 15, "tag": "Mom", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "thumbsUp", "f": 8, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "mom": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
        raw={"endToast": {"f": 12, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "server-lore-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
