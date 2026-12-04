#!/usr/bin/env python3
"""
new_short.py — Scaffold an automated Minecraft-skill short under projects/<slug>/
using our signature main-character skins, skill side-character villagers/mobs,
direction.ts camera moves, and Edge-TTS + PocketSphinx + sound.py automation.

Usage:
  python3 scripts/new_short.py "Why Bread Costs More" --topic explainer
  python3 scripts/new_short.py "In This Town, Nobody Eats Honey" --topic in-this-town
  python3 scripts/new_short.py "The Player Who Built Half a Bridge" --topic server-lore
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TOPICS = {
    "explainer": {
        "lead": "wide/felint",
        "co_lead": "wide/sterling",
        "bgm": "assets/music/explainer_bgm_loop.wav",
        "voice": "en-US-GuyNeural",
        "hook": "This is why one loaf of bread suddenly costs twenty emeralds.",
    },
    "server-lore": {
        "lead": "wide/server_hero",
        "co_lead": "wide/server_owner",
        "bgm": "assets/music/up_happy.m4a",
        "voice": "en-US-GuyNeural",
        "hook": "Every day at dawn, this player walked to spawn and placed one block.",
    },
    "in-this-town": {
        "lead": "wide/itt_kid",
        "co_lead": "wide/steve",
        "bgm": "assets/music/InThisTownMusic.aac",
        "voice": "en-US-GuyNeural",
        "hook": "In this town, nobody was allowed to open the front door after dark.",
    },
    "story": {
        "lead": "wide/mv_hero",
        "co_lead": "slim/alex",
        "bgm": None,
        "voice": "en-US-GuyNeural",
        "hook": "Nobody believed what was waiting behind the cobblestone wall.",
    },
}


def slugify(title: str) -> str:
    s = re.sub(r"[^\w\s-]", "", title.lower()).strip()
    return re.sub(r"[\s_]+", "-", s).strip("-")


def comp_id(slug: str) -> str:
    return "".join(p.capitalize() for p in re.split(r"[^a-zA-Z0-9]+", slug) if p)


def build_starter_set(lead: str, co_lead: str) -> dict:
    pal = {
        "a": "air",
        "g": "grass_block", "d": "dirt", "p": "dirt_path", "c": "cobblestone",
        "w": "oak_planks", "l": "oak_log", "r": "spruce_planks", "gl": "glass",
        "lv": "oak_leaves", "sg": "short_grass", "po": "poppy",
        "tn": "wall_torch[facing=north]",
    }
    ops = [
        {"op": "fill", "from": [-24, -2, -24], "to": [24, -2, 24], "block": "d"},
        {"op": "fill", "from": [-24, -1, -24], "to": [24, -1, 24], "block": "g"},
        {"op": "fill", "from": [-1, -1, -18], "to": [1, -1, 4], "block": "p"},
        {"op": "fill", "from": [-4, -1, 5], "to": [4, -1, 10], "block": "w"},
        {"op": "walls", "from": [-4, 0, 5], "to": [4, 0, 10], "block": "c"},
        {"op": "walls", "from": [-4, 1, 5], "to": [4, 3, 10], "block": "w"},
        {"op": "fill", "from": [-4, 4, 5], "to": [4, 4, 10], "block": "r"},
        {"op": "fill", "from": [0, 0, 5], "to": [0, 1, 5], "block": "a"},
        {"op": "fill", "from": [-2, 1, 5], "to": [-2, 2, 5], "block": "gl"},
        {"op": "fill", "from": [2, 1, 5], "to": [2, 2, 5], "block": "gl"},
        {"op": "block", "at": [-1, 2, 4], "block": "tn"},
        {"op": "fill", "from": [-9, 3, 6], "to": [-5, 5, 10], "block": "lv"},
        {"op": "fill", "from": [-7, 0, 8], "to": [-7, 4, 8], "block": "l"},
        {"op": "block", "at": [3, 0, -2], "block": "po"},
        {"op": "block", "at": [-3, 0, -4], "block": "sg"},
    ]
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": "main",
        "theme": "village",
        "mcVersion": "any",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "day", "fogNear": 26, "fogFar": 70},
        "mobs": [
            {"id": "vil", "mob": "villager", "overlays": ["type/plains", "profession/librarian"], "at": [-2.4, 0, -2.5], "facing": 150, "action": "idle"},
        ],
        "props": [],
        "characters": [],
        "cameras": [
            {"id": "wide", "position": [0.8, 1.85, -10.5], "lookAt": [-0.3, 1.25, -3.8], "fov": 44},
            {"id": "close", "position": [-0.2, 1.55, -7.2], "lookAt": [-0.8, 1.32, -4.5], "fov": 36},
            {"id": "side", "position": [2.8, 1.65, -7.8], "lookAt": [0.0, 1.25, -3.6], "fov": 42},
        ],
    }


def register_in_root(cid: str, slug: str):
    root_tsx = ROOT / "src" / "Root.tsx"
    src = root_tsx.read_text(encoding="utf-8")
    if f'id="{cid}"' in src:
        return
    line = f'    <Composition id="{cid}" component={{McShort}} durationInFrames={{300}} fps={{30}} width={{1080}} height={{1920}} defaultProps={{{{ ...McShortDefaults, base: "mc-preview/{slug}/short", tail: 0 }}}} calculateMetadata={{mcShortMetadata}} />\n'
    src = src.replace("  </>\n);", f"{line}  </>\n);")
    root_tsx.write_text(src, encoding="utf-8")
    print(f"registered <Composition id=\"{cid}\" /> in src/Root.tsx")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("--topic", choices=sorted(TOPICS), default="explainer")
    args = ap.parse_args()

    slug = slugify(args.title)
    if not slug:
        raise SystemExit("Invalid title")
    proj = ROOT / "projects" / slug
    if proj.exists():
        raise SystemExit(f"projects/{slug} already exists")

    cfg = TOPICS[args.topic]
    cid = comp_id(slug)
    (proj / "sets").mkdir(parents=True)
    (proj / "anim").mkdir(parents=True)
    (proj / "audio").mkdir(parents=True)

    (proj / "narration.md").write_text(
        f"""# {args.title}

```narration
# clip 01-hook
[01] {cfg['hook']}
[02] Everyone in the village thought it was a joke at first.
[03] Then the numbers flipped overnight.
```
""",
        encoding="utf-8",
    )

    sound_mood = {"explainer": "explain", "server-lore": "hope", "in-this-town": "town", "story": "wonder"}[args.topic]
    sound = {
        "music": (
            {"track": cfg["bgm"], "gain": -16, "sections": [{"from": "01", "mood": sound_mood}]}
            if cfg["bgm"]
            else {"sections": [{"from": "01", "mood": sound_mood}]}
        ),
        "sfx": [{"cue": "01", "sfx": "whoosh", "trim": 0}],
    }
    (proj / "sound.json").write_text(json.dumps(sound, indent=2) + "\n", encoding="utf-8")

    (proj / "sets" / "main.voxel.json").write_text(
        json.dumps(build_starter_set(cfg["lead"], cfg["co_lead"]), indent=2) + "\n",
        encoding="utf-8",
    )
    anchors = {
        "defaultSet": "main",
        "defaultCamera": "wide",
        "shotSets": {"01": "main", "02": "main", "03": "main"},
        "spots": {"lead": [-0.8, 0, -4.5], "colead": [1.5, 0, -3.2], "vil": [-2.4, 0, -2.5]},
        "cameras": {
            "wide": {"pos": [0.8, 1.85, -10.5], "look": [-0.3, 1.25, -3.8], "fov": 44},
            "close": {"pos": [-0.2, 1.55, -7.2], "look": [-0.8, 1.32, -4.5], "fov": 36},
            "side": {"pos": [2.8, 1.65, -7.8], "look": [0.0, 1.25, -3.6], "fov": 42},
        },
    }
    (proj / "sets" / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")

    shots = {
        "fps": 30,
        "shots": [
            {"id": "01", "a": 0, "b": 89, "trans": "cut", "cam": "wide", "cues": []},
            {"id": "02", "a": 90, "b": 179, "trans": "cut", "cam": "close", "cues": []},
            {"id": "03", "a": 180, "b": 269, "trans": "cut", "cam": "side", "cues": []},
        ],
    }
    (proj / "anim" / "shots.json").write_text(json.dumps(shots, indent=2) + "\n", encoding="utf-8")

    autokey = {
        "continuous": True,
        "maxCuts": 1,
        "cast": {"lead": {"skin": cfg["lead"], "h": 1.8}, "colead": {"skin": cfg["co_lead"], "h": 1.8}, "vil": {"h": 1.95}},
        "shots": {
            "01": {
                "set": "main",
                "cam": {"from": "wide", "move": "push", "amt": 0.22, "ease": "inOut"},
                "figs": {"lead": {"at": "lead", "facing": 165, "look": "cam"}, "colead": {"at": "colead", "facing": -155, "look": "lead"}},
                "acts": {"lead": [{"kind": "talk", "f": 5, "len": 40}]},
                "frame": ["lead", "colead"],
                "compose": {"see": [{"id": "lead", "min": 0.25, "f": [0, "end"]}], "open": True},
            },
            "02": {
                "set": "main",
                "cam": {"from": "prev", "move": "arc", "amt": 14.0, "push": 0.15, "ease": "inOut"},
                "figs": {"lead": {"at": "lead", "facing": 170, "look": "cam"}},
                "acts": {"lead": [{"kind": "point", "f": 6, "len": 35, "target": "cam"}]},
                "compose": {"see": [{"id": "lead", "min": 0.30, "f": [0, "end"]}], "open": True},
            },
            "03": {
                "set": "main",
                "cam": {"from": "prev", "move": "fly", "pos2": "side", "aim": [-0.3, 1.25, -3.6], "lift": 0.4, "ease": "inOut"},
                "figs": {"lead": {"at": "lead", "facing": 150, "look": "colead"}, "colead": {"at": "colead", "facing": -140, "look": "lead"}},
                "compose": {"see": [{"id": "lead", "min": 0.20, "f": [0, "end"]}, {"id": "colead", "min": 0.20, "f": [0, "end"]}], "open": True},
            },
        },
    }
    (proj / "anim" / "autokey.json").write_text(json.dumps(autokey, indent=2) + "\n", encoding="utf-8")

    proj_cfg = {
        "slug": slug,
        "topic": args.topic,
        "stage": f"public/mc-preview/{slug}",
        "voice": "audio/vo.wav",
        "comp": cid,
        "comp60": f"{cid}-60",
        "sections": {"1": ["01", "03"]},
        "skins": {"lead": cfg["lead"], "colead": cfg["co_lead"]},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {"continuous": True, "maxCuts": 1},
    }
    (proj / "anim" / "project.json").write_text(json.dumps(proj_cfg, indent=2) + "\n", encoding="utf-8")

    register_in_root(cid, slug)
    print(f"Created projects/{slug}/ (topic={args.topic}, lead={cfg['lead']}, co_lead={cfg['co_lead']})")
    print("Next:")
    print(f"  npm run tts -- {slug}")
    print(f"  npm run narration -- build {slug} --require-alignment")
    print(f"  npm run stage -- {slug}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
