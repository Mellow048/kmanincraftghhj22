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
import reference_gate  # noqa: E402

TEMPLATE_SCRIPTS = {
    "in-this-town": [
        "[01] Why does every villager in town hide whenever my dad sneezes?",
        "[02] He's a creeper who guards our gate, and one hiss clears the whole street.",
        "[03] Out by the dark oak gate, I grabbed a stray cat to prove he's gentle.",
        "[04] Dad froze, puffed white, and backed straight behind the stone wall.",
        "[05] Then night hit, and a zombie rushed right toward the open bakery door.",
        "[06] Dad stepped out anyway, hissed loud, and stared down at our little cat.",
    ],
    "explainer": [
        "[01] Why did one loaf of bread double to twenty emeralds overnight?",
        "[02] Paul checked his Friday sign and wondered what broke.",
        "[03] Inside the Capitol, mods spawned a thousand free emeralds.",
        "[04] Everyone blamed greedy bakers, yet the sign was dead wrong.",
        "[05] Doubling emeralds against the same tools simply doubles every price.",
        "[06] When free cash prints, Paul still ends up charging twenty!",
    ],
    "server-lore": [
        "[01] This Minecraft kid broke the only rule in the village and built straight up.",
        "[02] He did it all just to reach his mom, who only lived on a sky island.",
        "[03] Every villager knows you never build straight up, because the fall breaks everything.",
        "[04] He fell with his dirt tower again, and again, and again.",
        "[05] Every night he messaged Mom his height, until he had no blocks left.",
        "[06] So she logged in, broke the same rule, and landed right next to him.",
        "[07] Subscribe if you love your mom.",
    ],
    "story-time": [
        "[01] Long before the headlines, [SUBJECT] started out making rough videos from a cramped bedroom desk.",
        "[02] The earliest uploads barely got noticed — real numbers go here once you verify them in RESEARCH-AND-MEDIA.md.",
        "[03] Even with a tiny audience, [SUBJECT] stayed at that desk studying titles and thumbnails late into the night.",
        "[04] After a stretch of failing uploads, momentum nearly broke when money ran low and people doubted the plan.",
        "[05] Then one stubborn experiment finally broke through and changed the whole trajectory.",
        "[06] Everything built later still traces back to that one creator typing alone after shutting the camera off.",
    ],
    "simulation": [
        "# SILENT VISUAL-STORYTELLING TOPIC — ZERO narration/TTS/talk acts! Each line below is a physical CAUSE -> EFFECT visual cue.",
        "# Use scripts/simkit.py (locked cuts, snap_zoom, vertical tilts — NO slow panning, NO random face-swap loops!):",
        "# [01-04] DAY 1: #001 looks up and spots apple in oak tree -> stomps trunk -> apple drops -> eats happily -> #002 peeks from woods (sneaky idea face!).",
        "# [05-11] SUNSET: #002 tries bigger tree -> #003 sneaks in & steals it -> alley chase -> anvil bonk -> chest emerald -> #004 peeks from woods.",
        "# [12-17] NIGHT: #003 opens rigged TNT chest (BOOM!) -> group cries in tears -> #005 spots last apple -> iron golem chase -> karma anvil bonk.",
        "# [18-20] DAY 2: #001 recovers apple -> shares with #002 (truce!) -> #003 peeks from woods and smirks (loop!).",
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
    if topic == "simulation":
        # Johnny-Test SFX spam: 1–2 real SFX every 2–3 seconds over upbeat chaotic music (ZERO TTS!)
        return {
            "film": slug,
            "silent": True,
            "music": {
                "track": "assets/music/up_happy.m4a",
                "gain": -13,
                "sections": [
                    {"from": "01", "mood": "playful", "track": "assets/music/up_happy.m4a", "gain": 0},
                ],
            },
            "beds": [
                {"from": "01", "to": "06", "bed": "village", "gain": -28},
            ],
            "sfx": [
                {"at": 0.4, "sfx": "whoosh"},
                {"at": 1.8, "sfx": "anime_wow"},
                {"at": 3.5, "sfx": "vine_boom"},
                {"at": 5.2, "sfx": "heheheha_laugh"},
                {"at": 7.0, "sfx": "mouth_pop"},
                {"at": 8.9, "sfx": "bruh"},
                {"at": 10.6, "sfx": "cartoon_boing"},
                {"at": 12.3, "sfx": "metal_pipe"},
                {"at": 14.1, "sfx": "boo_womp"},
                {"at": 16.0, "sfx": "record_scratch"},
                {"at": 17.8, "sfx": "squeak"},
                {"at": 19.6, "sfx": "rimshot"},
                {"at": 21.4, "sfx": "mc_oof"},
            ],
        }
    if topic == "story-time":
        return {
            "film": slug,
            "music": {
                "track": "assets/music/explainer_bgm_loop.wav",
                "gain": -15,
                "sections": [
                    {"from": "01", "mood": "curious", "track": "assets/music/explainer_bgm_loop.wav", "gain": 0},
                    {"from": "04", "mood": "sad", "track": "assets/music/up_sad.m4a", "gain": -2},
                    {"from": "05", "mood": "hope", "track": "assets/music/up_happy.m4a", "gain": -1},
                ],
            },
            "beds": [
                {"from": "01", "to": "03", "bed": "room", "gain": -28},
                {"from": "04", "to": "04", "bed": "night", "gain": -26},
                {"from": "05", "to": "06", "bed": "village", "gain": -27},
            ],
            "sfx": [
                {"cue": "01", "sfx": "pop"},
                {"cue": "05", "sfx": "chime"},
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
        "story-time": ROOT / "templates" / "story_time_template.py",
        "simulation": ROOT / "templates" / "simulation_template.py",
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
    import ast as _ast
    _mod = _ast.parse(tpl_src)
    _lines = tpl_src.splitlines(keepends=True)
    _sets_node = next(n for n in _mod.body if isinstance(n, _ast.FunctionDef) and n.name == "build_sets")
    _ak_node = next(n for n in _mod.body if isinstance(n, _ast.FunctionDef) and n.name == "build_autokey")

    def _is_helper_node(node: _ast.stmt) -> bool:
        if isinstance(node, (_ast.Import, _ast.ImportFrom)):
            return False
        if isinstance(node, _ast.Expr) and isinstance(getattr(node, "value", None), _ast.Constant) and isinstance(node.value.value, str):
            return False
        if isinstance(node, _ast.Assign):
            names = [t.id for t in node.targets if isinstance(t, _ast.Name)]
            if names and set(names) <= {"ROOT", "PROJ"}:
                return False
        return True

    pre_parts = [
        "".join(_lines[n.lineno - 1 : n.end_lineno]).rstrip()
        for n in _mod.body
        if n.lineno < _sets_node.lineno and _is_helper_node(n)
    ]
    pre_parts = [p for p in pre_parts if p and "sys.path.insert" not in p]
    pre_block = ("\n\n".join(pre_parts) + "\n\n") if pre_parts else ""
    sets_body = "".join(_lines[_sets_node.lineno - 1 : _sets_node.end_lineno]).rstrip()
    mid_parts = [
        "".join(_lines[n.lineno - 1 : n.end_lineno]).rstrip()
        for n in _mod.body
        if _sets_node.end_lineno < n.lineno < _ak_node.lineno and _is_helper_node(n)
    ]
    mid_block = ("\n\n".join(mid_parts) + "\n\n") if mid_parts else ""
    ak_body = "".join(_lines[_ak_node.lineno - 1 : _ak_node.end_lineno]).rstrip()
    uses_simkit = "simkit" in tpl_src
    sim_import = (
        "\nfrom simkit import (\n"
        "    SimShot, anvil_bonk_drop, build_simulation, chase_sprint, chest_surprise,\n"
        "    group_react, look_up_spot, payoff_share, pickup_and_eat, sneak_steal,\n"
        "    stomp_tree_drop, woods_peek_idea,\n"
        ")\n"
        if uses_simkit
        else ""
    )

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
from prefabs import *  # noqa: F403
{sim_import}

{pre_block}{sets_body}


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

from safecraft import ShotBuilder, MEME_FACES, meme_face, sim_toast, sim_sidebar
from prefabs import *  # noqa: F403
{sim_import}

{pre_block}{mid_block}{ak_body}


if __name__ == "__main__":
    build_autokey(PROJ)
'''
    (proj / "sets" / "build_sets.py").write_text(sets_code, encoding="utf-8")
    (proj / "anim" / "build_autokey.py").write_text(ak_code, encoding="utf-8")


def write_plan_template(proj: Path, title: str, topic: str) -> None:
    plan_path = proj / "PLAN.md"
    if plan_path.exists():
        return
    tpl_path = ROOT / "templates" / "PLAN_TEMPLATE.md"
    if not tpl_path.is_file():
        return
    txt = (
        tpl_path.read_text(encoding="utf-8")
        .replace("{{TITLE}}", title)
        .replace("{{SLUG}}", proj.name)
        .replace("{{TOPIC}}", topic)
    )
    plan_path.write_text(txt, encoding="utf-8")


def register_in_root(cid: str, slug: str, width: int = 1080, height: int = 1920) -> None:
    root_tsx = ROOT / "src" / "Root.tsx"
    src = root_tsx.read_text(encoding="utf-8")
    if f'id="{cid}"' in src:
        return
    line = (
        f'    <Composition id="{cid}" component={{McShort}} durationInFrames={{300}} fps={{30}} '
        f'width={{{width}}} height={{{height}}} defaultProps={{{{ ...McShortDefaults, base: "mc-preview/{slug}/short", tail: 0 }}}} '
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
    if args.topic == "story-time":
        (proj / "media").mkdir(parents=True)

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
    lead_skin = next((v.get("skin") for _, v in cast_items if v.get("skin")), None)
    colead_skin = next((v["skin"] for _, v in cast_items[1:] if v.get("skin")), lead_skin)
    proj_cfg = {
        "slug": slug,
        "topic": args.topic,
        "frameworkVersion": 4,
        **({"width": int(cfg["width"]), "height": int(cfg["height"])} if "width" in cfg else {}),
        "stage": f"public/mc-preview/{slug}",
        "voice": "audio/vo.wav",
        "comp": cid,
        "comp60": f"{cid}-60",
        "sections": {"1": ["01", "06"]},
        **({"skins": {"hero": lead_skin, "colead": colead_skin}} if lead_skin else {}),
        **({"silent": True} if cfg.get("silent") else {}),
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
    write_plan_template(proj, args.title, args.topic)
    rev_path = proj / "review.md"
    if not rev_path.exists():
        rev_path.write_text(
            f"# Review — {args.title}\n\n"
            "> **STATUS: DRAFT (NOT INSPECTED, NOT PASSED).** Inspect every CI smoke sheet or verified preview before shipping.\n\n"
            "## Visual Cause -> Effect Ledger\n"
            "- Fill in each gag chain (setup -> physical action -> prop consequence -> reaction -> witness).\n"
            "- Zero narration / zero `talk` acts / zero slow horizontal panning for `simulation`.\n\n"
            "## Gate / Preflight Output\n- Pending.\n\n"
            "## Per-Shot Visual Evidence\n- Replace DRAFT lines after inspecting real frames.\n",
            encoding="utf-8",
        )
    subprocess.run([sys.executable, str(proj / "sets" / "build_sets.py")], cwd=ROOT, check=True)
    subprocess.run([sys.executable, str(proj / "anim" / "build_autokey.py")], cwd=ROOT, check=True)
    register_in_root(cid, slug, width=int(cfg.get("width", 1080)), height=int(cfg.get("height", 1920)))

    print(f"\nCreated projects/{slug}/ (topic={args.topic}, comp={cid}, frameworkVersion=4)")
    print(reference_gate.format_reference_banner(slug))
    print("Next steps (laptop stays idle — NO local TTS/mix/smoke/render!):")
    if args.topic == "story-time":
        print(f"  0. Fetch verified photos/<=7s fair-use clips & subject skin via scripts/fetch_media.py into projects/{slug}/media/ (read topics/story-time/RESEARCH-AND-MEDIA.md!)")
    elif args.topic == "simulation":
        print(f"  0. ZERO narration/TTS! Read topics/simulation/README.md + SOUND.md — pack 1–2 SFX EVERY 2–3s (>=0.45 SFX/s), meme_face() swaps, sim_toast() popups, and sim_sidebar() counters!")
    print(f"  1. Fill projects/{slug}/PLAN.md §§1-5 FIRST (Reference Study Ledger >=2 folders, Scorecard >=5/6, 7-step verb plan)")
    print(f"  2. Edit projects/{slug}/narration.md, sound.json, sets/build_sets.py & anim/build_autokey.py")
    print(f"  3. Check workers (optional, 0 RPM): python3 scripts/nim_worker.py --status")
    print(f"  4. Run static checks (re-run once after your final edit!):")
    print(f"       python3 scripts/preflight.py {slug} --strict && python3 scripts/test_direction.py && npm run typecheck")
    print(f"  5. Push to main & dispatch CI smoke audit (0 NIM RPM by default on audit_only=true):")
    print(f"       gh workflow run render-chunked-tts.yml --ref main -f slug={slug} -f composition={cid} -f engine=edge -f audit_only=true")
    print(f"  6. Visually inspect EVERY downloaded sheet*.png tile, fill review.md, then dispatch final render (audit_only=false).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
