#!/usr/bin/env python3
"""
new_short.py — Weak-model-friendly Minecraft short scaffolder.

Creates projects/<slug>/ powered by scripts/safecraft.py:
  - narration.md        (clean 6-beat starter script)
  - sound.json          (exact topic BGM + beds + valid SFX + loop:false sad rule for in-this-town)
  - sets/build_sets.py  (open-+Z Stage builder — never generates inverted -Z coords!)
  - anim/build_autokey.py (ShotBuilder choreography — auto-guards cracks/facing/exit/sitting)
  - anim/project.json   (synced sections & skins)
  - Registers <Composition id="..." /> in src/Root.tsx
  - Immediately builds sets/*.voxel.json + anim/autokey.json so preflight passes out of the box!

Usage:
  python3 scripts/new_short.py "In This Town, Nobody Opens Red Doors" --topic in-this-town
  python3 scripts/new_short.py "Why Stairs Feel Harder Downhill" --topic explainer
  python3 scripts/new_short.py "The Player Who Guarded One Chest" --topic server-lore
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import TOPIC_CONFIGS  # noqa: E402

TEMPLATE_SCRIPTS = {
    "in-this-town": [
        "[01] In this town, everyone avoided the crooked bell at the end of our street.",
        "[02] One morning I stepped up close, only to watch the older kids snatch my lantern and run.",
        "[03] Behind the baker's fence, I spotted dusty chalk marks leading toward the quiet pine hills.",
        "[04] Cold dusk rain washed the chalk away right as I realized who had been leaving bread there.",
        "[05] My hands shook when the quiet builder opened the cottage door without a single angry word.",
        "[06] By sunrise the whole street walked beside us, and I finally belonged here too.",
    ],
    "explainer": [
        "[01] Why does printing more emeralds suddenly make a cheap loaf of bread cost a fortune?",
        "[02] Watch how dumping free emeralds into one small village flips every market stall upside down.",
        "[03] At first every farmer sees fifty extra coins, while the actual wheat harvest stays tiny.",
        "[04] So villagers double their emerald trade price, until one piece of bread empties your pouch.",
        "[05] Printing paper never grows extra grain, it only makes every coin worth half as much.",
        "[06] Which leaves Felint staring at a mountain of useless gems, wondering why.",
    ],
    "server-lore": [
        "[01] Everyone on the server mocked the quietest builder for hoarding useless buckets of mud.",
        "[02] Every afternoon, griefers laughed in chat while he carried mud blocks across the bridge.",
        "[03] Until late one night, the server Owner followed his trail behind the hospital hill.",
        "[04] Bucket by bucket, the mud walls were quietly sealing a deep lava crack under spawn.",
        "[05] When the red warning hit chat, the Owner rallied every teammate to finish the shield together.",
        "[06] From that sunrise on, every player crouched hello beside his bridge, thankful he never quit.",
    ],
}


def slugify(title: str) -> str:
    s = re.sub(r"[^\w\s-]", "", title.lower()).strip()
    return re.sub(r"[\s_]+", "-", s).strip("-")


def comp_id(slug: str) -> str:
    return "".join(p.capitalize() for p in re.split(r"[^a-zA-Z0-9]+", slug) if p)


def build_sound_config(slug: str, topic: str) -> dict:
    if topic == "in-this-town":
        return {
            "film": slug,
            "music": {
                "track": "assets/music/InThisTownMusic.aac",
                "gain": -16,
                "sections": [
                    {"from": "01", "mood": "town", "track": "assets/music/InThisTownMusic.aac", "gain": 0},
                    {"from": "05", "mood": "sad", "track": "assets/music/in_this_town_sad.m4a", "loop": False, "gain": -2},
                    {"from": "06", "mood": "town", "track": "assets/music/InThisTownMusic.aac", "gain": 0},
                ],
            },
            "beds": [
                {"from": "01", "to": "04", "bed": "night"},
                {"from": "05", "to": "05", "bed": "cave"},
                {"from": "06", "to": "06", "bed": "night"},
            ],
            "sfx": [
                {"cue": "01", "sfx": "sparkle"},
                {"cue": "04", "sfx": "crack"},
                {"cue": "06", "sfx": "chime"},
            ],
        }
    if topic == "server-lore":
        return {
            "film": slug,
            "music": {
                "track": "assets/music/up_happy.m4a",
                "trackFrom": 2.5,
                "gain": -14,
                "sections": [
                    {"from": "01", "mood": "hope", "track": "assets/music/up_happy.m4a", "gain": 0},
                    {"from": "03", "mood": "sad", "track": "assets/music/up_sad.m4a", "gain": 0.5},
                    {"from": "05", "mood": "hope", "track": "assets/music/up_happy.m4a", "gain": 0.8},
                ],
            },
            "beds": [
                {"from": "01", "to": "02", "bed": "village", "gain": -26},
                {"from": "03", "to": "04", "bed": "night", "gain": -26},
                {"from": "05", "to": "06", "bed": "village", "gain": -25},
            ],
            "sfx": [
                {"cue": "01", "sfx": "whoosh"},
                {"cue": "04", "sfx": "place", "repeat": 3, "every": 0.16},
                {"cue": "06", "sfx": "chime"},
            ],
        }
    return {
        "film": slug,
        "music": {
            "track": "assets/music/explainer_bgm_loop.wav",
            "gain": -12,
            "sections": [
                {"from": "01", "mood": "explain", "gain": 0},
                {"from": "03", "mood": "curious", "gain": -2},
                {"from": "05", "mood": "explain", "gain": 0},
            ],
        },
        "beds": [{"from": "01", "to": "06", "bed": "room"}],
        "sfx": [
            {"cue": "01", "sfx": "pop"},
            {"cue": "03", "sfx": "stamp"},
            {"cue": "06", "sfx": "ding"},
        ],
    }


def write_builders_from_template(proj: Path, topic: str) -> None:
    tpl_map = {
        "in-this-town": ROOT / "templates" / "in_this_town_template.py",
        "explainer": ROOT / "templates" / "explainer_template.py",
        "server-lore": ROOT / "templates" / "server_lore_template.py",
    }
    tpl_file = tpl_map[topic]
    tpl_src = tpl_file.read_text(encoding="utf-8")

    # Split clean single-responsibility builders for sets/build_sets.py and anim/build_autokey.py
    sets_wrapper = f'''#!/usr/bin/env python3
"""Rebuild voxel sets for `{proj.name}` using scripts/safecraft.py."""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "templates"))
from {tpl_file.stem} import build_sets  # edit inline here anytime!

if __name__ == "__main__":
    build_sets(PROJ)
'''
    ak_wrapper = f'''#!/usr/bin/env python3
"""Rebuild anim/autokey.json for `{proj.name}` using scripts/safecraft.py."""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "templates"))
from {tpl_file.stem} import build_autokey  # edit inline here anytime!

if __name__ == "__main__":
    build_autokey(PROJ)
'''
    # Better yet: copy the template functions directly into sets/build_sets.py and anim/build_autokey.py
    # so editing one project NEVER leaks into templates/!
    _extract_and_write_standalone(tpl_src, proj)
    _ = sets_wrapper, ak_wrapper


def _extract_and_write_standalone(tpl_src: str, proj: Path) -> None:
    m_ak = tpl_src.index("\ndef build_autokey(")
    m_main = tpl_src.index("\nif __name__ ==")
    sets_body = tpl_src[tpl_src.index("def build_sets(") : m_ak].rstrip()
    ak_body = tpl_src[m_ak + 1 : m_main].rstrip()

    sets_code = f'''#!/usr/bin/env python3
"""Voxel sets builder for `{proj.name}` (edit coordinates & props freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


{sets_body}


if __name__ == "__main__":
    build_sets(PROJ)
'''
    ak_code = f'''#!/usr/bin/env python3
"""Shot choreography builder for `{proj.name}` (edit shots, acts, and FX freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder


{ak_body}


if __name__ == "__main__":
    build_autokey(PROJ)
'''
    (proj / "sets" / "build_sets.py").write_text(sets_code, encoding="utf-8")
    (proj / "anim" / "build_autokey.py").write_text(ak_code, encoding="utf-8")


def register_in_root(cid: str, slug: str) -> None:
    root_tsx = ROOT / "src" / "Root.tsx"
    src = root_tsx.read_text(encoding="utf-8")
    if f'id="{cid}"' in src:
        return
    line = (
        f'    <Composition id="{cid}" component={{McShort}} durationInFrames={{300}} fps={{30}} '
        f'width={{1080}} height={{1920}} defaultProps={{{{ ...McShortDefaults, base: "mc-preview/{slug}/short", tail: 0 }}}} '
        f'calculateMetadata={{mcShortMetadata}} />\n'
    )
    src = src.replace("  </>\n);", f"{line}  </>\n);")
    root_tsx.write_text(src, encoding="utf-8")
    print(f'registered <Composition id="{cid}" /> in src/Root.tsx')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("--topic", choices=sorted(TEMPLATE_SCRIPTS), default="explainer")
    args = ap.parse_args()

    slug = slugify(args.title)
    if not slug:
        raise SystemExit("Invalid title")
    proj = ROOT / "projects" / slug
    if proj.exists():
        raise SystemExit(f"projects/{slug} already exists")

    cfg = TOPIC_CONFIGS[args.topic]
    cid = comp_id(slug)
    (proj / "sets").mkdir(parents=True)
    (proj / "anim").mkdir(parents=True)
    (proj / "audio").mkdir(parents=True)

    nar_lines = "\n".join(TEMPLATE_SCRIPTS[args.topic])
    (proj / "narration.md").write_text(
        f"# {args.title}\n\n```narration\n# clip 01-hook\n{nar_lines}\n```\n",
        encoding="utf-8",
    )
    (proj / "sound.json").write_text(
        json.dumps(build_sound_config(slug, args.topic), indent=2) + "\n",
        encoding="utf-8",
    )

    cast_items = list(cfg["cast"].items())
    lead_skin = cast_items[0][1]["skin"]
    colead_skin = next((v["skin"] for _, v in cast_items[1:] if "skin" in v), lead_skin)
    proj_cfg = {
        "slug": slug,
        "topic": args.topic,
        "stage": f"public/mc-preview/{slug}",
        "voice": "audio/vo.wav",
        "comp": cid,
        "comp60": f"{cid}-60",
        "sections": {"1": ["01", "06"]},
        "skins": {"hero": lead_skin, "colead": colead_skin},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": cfg["maxCuts"],
            "shader": cfg["shader"],
            "cameraStyle": cfg["cameraStyle"],
            "captions": cfg["captions"],
        },
    }
    (proj / "anim" / "project.json").write_text(json.dumps(proj_cfg, indent=2) + "\n", encoding="utf-8")

    write_builders_from_template(proj, args.topic)
    subprocess.run([sys.executable, str(proj / "sets" / "build_sets.py")], cwd=ROOT, check=True)
    subprocess.run([sys.executable, str(proj / "anim" / "build_autokey.py")], cwd=ROOT, check=True)
    register_in_root(cid, slug)

    print(f"\nCreated projects/{slug}/ (topic={args.topic}, comp={cid})")
    print("Next steps:")
    print(f"  1. Edit projects/{slug}/narration.md & projects/{slug}/sound.json")
    print(f"  2. Edit projects/{slug}/sets/build_sets.py & projects/{slug}/anim/build_autokey.py")
    print(f"  3. python3 scripts/tts.py {slug} && python3 scripts/narration.py build {slug} --require-alignment")
    print(f"  4. python3 scripts/sound.py build {slug}")
    print(f"  5. python3 scripts/stage_composition.py {cid}")
    print(f"  6. npm run smoke -- {cid}   # inspect out/smoke/{slug}/sheet.png!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
