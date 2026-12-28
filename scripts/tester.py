#!/usr/bin/env python3
"""tester.py — Launch or duplicate the 3D Voxel Animation Pre-flight Tester.

`tools/tester/tester.html` is the CLEAN REUSABLE MASTER template — never bake a short into it.
For every short (especially when running 2-4 sessions in parallel), pass `--copy` to duplicate
it into a gitignored `tools/tester/tester-<slug>.html` with that short's project JSON +
narration embedded so the owner can even double-click it directly (`file://`) with zero server.

Multi-session safe:
  - Auto-picks the next free port starting at --port (8765, 8766, 8767, ...).
  - Isolates `localStorage` via `?session=<slug>` / preloaded slug.
  - `--copy` embeds raw voxel sets + autokey.json + shots.json + narration.md (+ words.json)
    into `tools/tester/tester-<slug>.html` (gitignored).
  - Over HTTP, if `public/mc-preview/<slug>/short/plan.json` exists and `--raw` is NOT passed,
    it also loads full PNG textures and synced `mix.mp3` via `?project=`.

Usage:
  python3 scripts/tester.py                                         # open clean master demo
  python3 scripts/tester.py <slug> --copy --raw --build-only        # create standalone tester-<slug>.html & exit
  python3 scripts/tester.py <slug> --copy --raw                     # duplicate + embed + open in browser
  python3 scripts/tester.py <slug> --copy --watch                   # duplicate + embed + live HTTP textures/audio
"""
from __future__ import annotations

import argparse
import base64
import functools
import http.server
import json
import re
import socketserver
import struct
import sys
import urllib.parse
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        if args and str(args[1]).startswith(("4", "5")):
            super().log_message(format, *args)


class ReuseTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def safe_session_name(raw: str) -> str:
    return re.sub(r"[^a-z0-9_-]+", "-", raw.lower()).strip("-") or "session"


def resolve_project_path(slug: str | None, force_raw: bool) -> tuple[str | None, str | None]:
    """Return (http_rel_path, raw_slug_dir_rel_path)."""
    if not slug:
        return None, None
    clean = slug.strip().strip("/")
    direct = ROOT / clean
    if direct.is_dir():
        rel = clean.rstrip("/") + "/"
        return rel, rel if (direct / "anim" / "autokey.json").is_file() else None
    staged = ROOT / "public" / "mc-preview" / clean
    raw = ROOT / "projects" / clean
    raw_rel = f"projects/{clean}/" if raw.is_dir() else None
    has_staged_dir = staged.is_dir() and (staged / "short" / "plan.json").is_file()
    if not force_raw and has_staged_dir:
        return f"public/mc-preview/{clean}/", raw_rel
    if raw_rel:
        return raw_rel, raw_rel
    raise SystemExit(f"Could not find project folder for '{slug}' (checked {staged} and {raw}).")


def collect_embed_files(slug: str, raw_rel: str | None, http_rel: str | None) -> list[list[str]]:
    """Collect compact JSON + narration files to embed directly into a standalone tester copy."""
    files: list[list[str]] = []
    seen: set[str] = set()

    def add_json(path: Path, rel_key: str) -> None:
        if rel_key in seen or not path.is_file():
            return
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
            files.append([rel_key, json.dumps(obj, separators=(",", ":"), ensure_ascii=False)])
            seen.add(rel_key)
        except Exception as exc:
            print(f"  Warning: skipped embedding {rel_key} ({exc})", file=sys.stderr)

    def add_text(path: Path, rel_key: str) -> None:
        if rel_key in seen or not path.is_file():
            return
        files.append([rel_key, path.read_text(encoding="utf-8")])
        seen.add(rel_key)

    base = ROOT / raw_rel if raw_rel else (ROOT / http_rel if http_rel else None)
    if base is None:
        return files

    # Always prefer raw voxel sets + autokey + shots when present so latest edits are immediately viewable
    if raw_rel:
        sets_dir = base / "sets"
        if sets_dir.is_dir():
            for p in sorted(sets_dir.glob("*.voxel.json")):
                add_json(p, f"sets/{p.name}")
            for p in sorted(sets_dir.glob("*.backdrop.json")):
                add_json(p, f"sets/{p.name}")
        add_json(base / "anim" / "autokey.json", "anim/autokey.json")
        add_json(base / "anim" / "shots.json", "anim/shots.json")
        add_json(base / "sound.json", "sound.json")
        add_text(base / "narration.md", "narration.md")
        # Include words.json from raw audio/ or staged short/ if present
        raw_words = base / "audio" / "words.json"
        staged_words = ROOT / "public" / "mc-preview" / slug / "short" / "words.json"
        if raw_words.is_file():
            add_json(raw_words, "audio/words.json")
        elif staged_words.is_file():
            add_json(staged_words, "short/words.json")
    elif http_rel:
        # Fallback: embed staged plan + direction + words if no raw folder exists
        staged_base = ROOT / http_rel
        add_json(staged_base / "short" / "plan.json", "short/plan.json")
        add_json(staged_base / "short" / "direction.json", "short/direction.json")
        add_json(staged_base / "short" / "words.json", "short/words.json")
        for wj in sorted(staged_base.glob("*/world.json"))[:12]:
            add_json(wj, f"{wj.parent.name}/world.json")

    return files


EXTRA_BLOCK_TEX: dict[str, tuple[str, ...]] = {
    "grass_block": ("grass_block_top", "grass_block_side", "grass_block_side_overlay", "dirt"),
    "dirt_path": ("dirt_path_top", "dirt_path_side", "dirt"),
    "oak_log": ("oak_log", "oak_log_top"),
    "spruce_log": ("spruce_log", "spruce_log_top"),
    "birch_log": ("birch_log", "birch_log_top"),
    "dark_oak_log": ("dark_oak_log", "dark_oak_log_top"),
    "acacia_log": ("acacia_log", "acacia_log_top"),
    "cherry_log": ("cherry_log", "cherry_log_top"),
    "deepslate": ("deepslate", "deepslate_top"),
    "quartz_block": ("quartz_block_top", "quartz_block_side", "quartz_block_bottom"),
    "cake": ("cake_top", "cake_side", "cake_bottom"),
    "oak_door": ("oak_door_top", "oak_door_bottom"),
    "spruce_door": ("spruce_door_top", "spruce_door_bottom"),
    "birch_door": ("birch_door_top", "birch_door_bottom"),
    "campfire": ("campfire_log", "campfire_log_lit", "campfire_fire"),
    "soul_campfire": ("campfire_log", "soul_campfire_log_lit", "soul_campfire_fire"),
    "water": ("water_still",),
}

ITEM_TEX_ALIASES: dict[str, str] = {
    "compass": "compass_00",
    "clock": "clock_00",
    "recovery_compass": "recovery_compass_00",
}

# Block PNGs used by the Mini Editor's Prop & Structure Templates (embedded ONLY in gitignored --copy files)
TEMPLATE_BLOCK_TEX: tuple[str, ...] = (
    # Workstations & interactables
    "crafting_table_top", "crafting_table_front", "crafting_table_side",
    "furnace_top", "furnace_front", "furnace_front_on", "furnace_side",
    "smoker_top", "smoker_front", "smoker_side", "smoker_bottom",
    "blast_furnace_top", "blast_furnace_front", "blast_furnace_side",
    "barrel_top", "barrel_side", "barrel_bottom",
    "anvil", "anvil_top",
    "enchanting_table_top", "enchanting_table_side", "enchanting_table_bottom",
    "lectern_top", "lectern_front", "lectern_sides", "lectern_base",
    "bookshelf", "jukebox_top", "jukebox_side", "note_block",
    "brewing_stand", "brewing_stand_base", "bell_side",
    "smithing_table_top", "smithing_table_front", "smithing_table_side",
    "cartography_table_top", "cartography_table_side1",
    "fletching_table_top", "fletching_table_front", "fletching_table_side",
    "loom_top", "loom_front", "loom_side",
    "grindstone_side",
    "composter_top", "composter_side", "composter_bottom",
    "stonecutter_top", "stonecutter_side",
    "cauldron_top", "cauldron_side",
    "hopper_outside",
    "respawn_anchor_top", "respawn_anchor_side0",
    "dispenser_front", "observer_front", "piston_top", "piston_side",
    "tnt_top", "tnt_side", "tnt_bottom",
    "target_top", "target_side",
    # Lighting & magic
    "lantern", "soul_lantern", "torch", "soul_torch",
    "campfire_log", "campfire_log_lit", "campfire_fire",
    "glowstone", "sea_lantern", "redstone_lamp_on", "beacon", "jack_o_lantern",
    # Woods, leaves, doors & nature
    "oak_log", "oak_log_top", "oak_planks", "oak_leaves", "oak_door_top", "oak_door_bottom",
    "spruce_log", "spruce_log_top", "spruce_planks", "spruce_leaves", "spruce_door_top", "spruce_door_bottom",
    "birch_log", "birch_log_top", "birch_planks", "birch_leaves", "birch_door_top", "birch_door_bottom",
    "dark_oak_log", "dark_oak_log_top", "dark_oak_planks",
    "acacia_log", "acacia_log_top", "acacia_planks",
    "cherry_log", "cherry_log_top", "cherry_planks", "cherry_leaves",
    "hay_block_top", "hay_block_side",
    "farmland", "wheat_stage7", "sand", "cactus_side", "cactus_top",
    "pumpkin_side", "pumpkin_top", "carved_pumpkin", "melon_side", "melon_top",
    "scaffolding_top", "scaffolding_side", "flower_pot",
    # Stones, portals, treasures & wool
    "cobblestone", "stone", "stone_bricks", "mossy_cobblestone", "mossy_stone_bricks", "cracked_stone_bricks",
    "deepslate", "deepslate_top", "cobbled_deepslate", "deepslate_bricks",
    "bricks", "glass", "iron_bars",
    "sandstone", "sandstone_top", "sandstone_bottom", "cut_sandstone", "terracotta",
    "dirt", "dirt_path_top", "dirt_path_side", "grass_block_top", "grass_block_side", "grass_block_side_overlay",
    "netherrack", "obsidian", "crying_obsidian", "nether_portal",
    "end_stone", "end_stone_bricks", "purpur_pillar",
    "gold_block", "diamond_block", "emerald_block", "iron_block", "redstone_block", "amethyst_block",
    "red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool", "white_wool", "blue_wool", "green_wool",
    "blue_concrete", "light_blue_concrete", "cyan_concrete", "lapis_block", "green_concrete", "lime_concrete",
    "green_terracotta", "brown_terracotta", "snow", "packed_ice",
    "cake_top", "cake_side", "cake_bottom", "water_still",
)


def collect_embed_textures(files: list[list[str]]) -> tuple[dict[str, str], dict[str, dict[str, int]]]:
    """Embed local mc-assets vanilla block PNGs into a GITIGNORED standalone tester copy only.

    Includes both the short's palette blocks and the Mini Editor's prop/structure template blocks.
    Never called on the tracked master tools/tester/tester.html.
    """
    tex_dir = ROOT / "mc-assets" / "vanilla" / "1.21.10" / "textures" / "block"
    if not tex_dir.is_dir():
        return {}, {}
    stems: set[str] = set(TEMPLATE_BLOCK_TEX)
    for key, text in files:
        if key.endswith(".voxel.json"):
            try:
                vj = json.loads(text)
            except Exception:
                continue
            for raw in (vj.get("palette") or {}).values():
                base = str(raw).split(":", 1)[-1].split("[", 1)[0]
                if base == "air":
                    continue
                stems.add(base)
                for extra in EXTRA_BLOCK_TEX.get(base, ()):
                    stems.add(extra)
        elif key.endswith("autokey.json"):
            try:
                ak = json.loads(text)
            except Exception:
                continue
            for sp in (ak.get("shots") or {}).values():
                if not isinstance(sp, dict):
                    continue
                raw_s = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
                for bp in raw_s.get("blockProps") or []:
                    if not isinstance(bp, dict):
                        continue
                    for bx in bp.get("boxes") or []:
                        if not isinstance(bx, dict) or not bx.get("tex"):
                            continue
                        t_clean = str(bx["tex"]).strip().removesuffix(".png").lstrip("/")
                        if t_clean.startswith("block/") or "/" not in t_clean:
                            stem = t_clean.removeprefix("block/")
                            stems.add(stem)
                            for extra in EXTRA_BLOCK_TEX.get(stem, ()):
                                stems.add(extra)
    textures: dict[str, str] = {}
    tex_meta: dict[str, dict[str, int]] = {}
    for stem in sorted(stems):
        p = tex_dir / f"{stem}.png"
        if not p.is_file():
            continue
        raw = p.read_bytes()
        textures[f"block/{stem}"] = "data:image/png;base64," + base64.b64encode(raw).decode("ascii")
        # Read PNG IHDR width/height to detect animated vertical strips (e.g. water_still, campfire_fire)
        if len(raw) >= 24 and raw[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", raw[16:24])
            if w > 0 and h > w and h % w == 0:
                tex_meta[f"block/{stem}"] = {"frames": h // w}
    return textures, tex_meta


def collect_embed_entity_textures(files: list[list[str]]) -> dict[str, str]:
    """Embed ALL 34 catalog mob textures + custom skins + chest into a GITIGNORED standalone copy only.

    Total size is only ~34 KB raw (~45 KB base64), so every mob added from the Templates tab
    renders with its real crisp 1.21.10 Minecraft texture even offline on file://.
    Never called on the tracked master tools/tester/tester.html.
    """
    ent_dir = ROOT / "mc-assets" / "vanilla" / "1.21.10" / "textures" / "entity"
    skin_dir = ROOT / "mc-assets" / "custom" / "skins"
    out: dict[str, str] = {}

    def add_png(key: str, path: Path) -> None:
        if key in out or not path.is_file():
            return
        out[key] = "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

    # Verified Java 1.21.10 paths matching tools/tester/rig_bridge.ts MOB_TEX_MAP + MOB_CATALOG
    catalog_ent_keys: tuple[str, ...] = (
        "entity/skeleton/skeleton",
        "entity/wolf/wolf_tame",
        "entity/iron_golem/iron_golem",
        "entity/villager/villager",
        "entity/villager/type/plains",
        "entity/villager/profession/farmer",
        "entity/villager/profession/librarian",
        "entity/player/wide/steve",
        "entity/player/slim/alex",
        "entity/cow/temperate_cow",
        "entity/pig/temperate_pig",
        "entity/sheep/sheep",
        "entity/sheep/sheep_wool",
        "entity/horse/horse_brown",
        "entity/chicken/temperate_chicken",
        "entity/cat/red",
        "entity/bat",
        "entity/creeper/creeper",
        "entity/zombie/zombie",
        "entity/zombie_villager/zombie_villager",
        "entity/witch",
        "entity/illager/pillager",
        "entity/illager/vindicator",
        "entity/illager/evoker",
        "entity/illager/ravager",
        "entity/illager/vex",
        "entity/piglin/zombified_piglin",
        "entity/piglin/piglin",
        "entity/piglin/piglin_brute",
        "entity/wandering_trader",
        "entity/llama/creamy",
        "entity/chest/normal",
    )
    for tk in catalog_ent_keys:
        add_png(tk, ent_dir / (tk.removeprefix("entity/") + ".png"))

    for sk in ("wide/server_hero", "wide/itt_girl", "wide/itt_kid", "wide/server_friend_a", "wide/server_bully"):
        add_png(f"entity/player/{sk}", skin_dir / f"{sk}.png")

    # Also pick up ANY cast overlays (villager professions, iron_golem crackiness, etc.) + custom skins
    for key, text in files:
        if not key.endswith("autokey.json"):
            continue
        try:
            ak = json.loads(text)
        except Exception:
            continue
        for c in (ak.get("cast") or {}).values():
            if not isinstance(c, dict):
                continue
            mob = str(c.get("mob") or "").lower()
            for ov in c.get("overlays") or []:
                ov_s = str(ov).removesuffix(".png").lstrip("/")
                if ov_s.startswith("entity/"):
                    add_png(ov_s, ent_dir / (ov_s.removeprefix("entity/") + ".png"))
                elif mob == "villager":
                    add_png(f"entity/villager/{ov_s}", ent_dir / "villager" / f"{ov_s}.png")
                elif mob:
                    add_png(f"entity/{mob}/{ov_s}", ent_dir / mob / f"{ov_s}.png")
                    add_png(f"entity/{ov_s}", ent_dir / f"{ov_s}.png")
            if mob == "player" and c.get("skin"):
                sk = str(c["skin"]).removesuffix(".png")
                add_png(f"entity/player/{sk}", skin_dir / f"{sk}.png")
    # Embed 2D villager meme/troll face decals (simulation topic) — ~36 KB raw total
    meme_dir = ROOT / "assets" / "faces" / "meme"
    if meme_dir.is_dir():
        for png in sorted(meme_dir.glob("*.png")):
            add_png(f"faces/meme/{png.stem}", png)
    return out


def collect_embed_item_textures(files: list[list[str]]) -> dict[str, str]:
    """Embed referenced vanilla item/block sprites into a GITIGNORED standalone copy only.

    Fixes the solid-yellow-cube fallback in tester.html for held/dropped items like emerald,
    diamond_sword, iron_pickaxe, iron_ingot, poppy (block/poppy.png), golden_apple, and potion.
    Never called on the tracked master tools/tester/tester.html.
    """
    tex_root = ROOT / "mc-assets" / "vanilla" / "1.21.10" / "textures"
    item_dir = tex_root / "item"
    block_dir = tex_root / "block"
    if not item_dir.is_dir() and not block_dir.is_dir():
        return {}
    names: set[str] = set()
    def _clean_item_name(raw_name: object) -> str:
        s = str(raw_name or "").strip().lower()
        for pref in ("fx:", "minecraft:", "item/", "block/"):
            if s.startswith(pref):
                s = s[len(pref):]
        return s.removesuffix(".png")

    for key, text in files:
        if not key.endswith("autokey.json"):
            continue
        try:
            ak = json.loads(text)
        except Exception:
            continue
        for cf in (ak.get("cast") or {}).values():
            if not isinstance(cf, dict):
                continue
            for w in cf.get("wear") or []:
                if isinstance(w, dict) and w.get("item"):
                    names.add(_clean_item_name(w["item"]))
        for sp in (ak.get("shots") or {}).values():
            if not isinstance(sp, dict):
                continue
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            for seq in (raw.get("held") or {}).values():
                if not isinstance(seq, list):
                    continue
                for e in seq:
                    if isinstance(e, dict) and e.get("item"):
                        names.add(_clean_item_name(e["item"]))
            for it in raw.get("items") or []:
                if isinstance(it, dict) and it.get("item"):
                    names.add(_clean_item_name(it["item"]))
            for pr in sp.get("props") or []:
                if isinstance(pr, dict) and pr.get("item"):
                    names.add(_clean_item_name(pr["item"]))
            for bp in raw.get("blockProps") or []:
                if not isinstance(bp, dict):
                    continue
                for bx in bp.get("boxes") or []:
                    if not isinstance(bx, dict) or not bx.get("tex"):
                        continue
                    tx_raw = str(bx["tex"]).strip().removesuffix(".png").lstrip("/")
                    if tx_raw.startswith("item/") or "/" not in tx_raw:
                        names.add(_clean_item_name(tx_raw))
    out: dict[str, str] = {}

    def add_item_png(key: str, path: Path) -> None:
        if key in out or not path.is_file():
            return
        out[key] = "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

    for nm in sorted(names):
        if not nm or not re.fullmatch(r"[a-z0-9_]+", nm):
            continue
        resolved = ITEM_TEX_ALIASES.get(nm, nm)
        if (item_dir / f"{nm}.png").is_file():
            add_item_png(nm, item_dir / f"{nm}.png")
        elif resolved != nm and (item_dir / f"{resolved}.png").is_file():
            add_item_png(nm, item_dir / f"{resolved}.png")
            add_item_png(resolved, item_dir / f"{resolved}.png")
        elif (block_dir / f"{nm}.png").is_file():
            add_item_png(nm, block_dir / f"{nm}.png")
        if nm in ("potion", "splash_potion", "lingering_potion"):
            add_item_png("potion_overlay", item_dir / "potion_overlay.png")
    return out


_AUDIO_MIME = {
    ".mp3": "audio/mpeg",
    ".m4a": "audio/mp4",
    ".aac": "audio/aac",
    ".wav": "audio/wav",
    ".ogg": "audio/ogg",
}


def collect_embed_audio(raw_rel: str | None, files: list[list[str]]) -> dict[str, object]:
    """Embed sound.json music track + referenced assets/sfx/*.mp3 files in standalone --copy HTML only."""
    sound_obj: dict | None = None
    for fk, ftxt in files:
        if fk == "sound.json":
            try:
                sound_obj = json.loads(ftxt)
            except Exception:
                sound_obj = None
            break
    if not isinstance(sound_obj, dict):
        return {}
    out: dict[str, object] = {"sound": sound_obj}
    music = sound_obj.get("music")
    if isinstance(music, dict) and music.get("track"):
        rel = str(music["track"]).strip().lstrip("/")
        cand = ROOT / rel
        if not cand.is_file() and raw_rel:
            cand = ROOT / raw_rel / rel
        if cand.is_file() and cand.stat().st_size <= 6_800_000:
            mime = _AUDIO_MIME.get(cand.suffix.lower(), "audio/mpeg")
            out["music"] = {
                "track": rel,
                "dataUrl": f"data:{mime};base64," + base64.b64encode(cand.read_bytes()).decode("ascii"),
                "gain": float(music.get("gain", -12)),
                "loop": bool(music.get("loop", True)),
                "sections": music.get("sections") if isinstance(music.get("sections"), list) else [],
            }
    sfx_dir = ROOT / "assets" / "sfx"
    sfx_map: dict[str, str] = {}
    for item in (sound_obj.get("sfx") or []):
        if not isinstance(item, dict):
            continue
        nm = str(item.get("sfx") or "").strip()
        if not nm or nm in sfx_map:
            continue
        stem = Path(nm).stem
        cand = ROOT / nm.lstrip("/") if ("/" in nm or nm.endswith((".mp3", ".wav", ".ogg", ".m4a"))) else (sfx_dir / f"{stem}.mp3")
        if not cand.is_file() and raw_rel:
            alt = ROOT / raw_rel / "audio" / f"{stem}.mp3"
            if alt.is_file():
                cand = alt
        if cand.is_file() and cand.stat().st_size <= 800_000:
            mime = _AUDIO_MIME.get(cand.suffix.lower(), "audio/mpeg")
            sfx_map[nm] = f"data:{mime};base64," + base64.b64encode(cand.read_bytes()).decode("ascii")
            sfx_map[stem] = sfx_map[nm]
    if sfx_map:
        out["sfx"] = sfx_map
    return out


def write_duplicated_copy(
    base_html: Path,
    out_html: Path,
    slug: str,
    files: list[list[str]],
    textures: dict[str, str] | None = None,
    tex_meta: dict[str, dict[str, int]] | None = None,
    entity_textures: dict[str, str] | None = None,
    item_textures: dict[str, str] | None = None,
    audio: dict[str, object] | None = None,
) -> int:
    html = base_html.read_text(encoding="utf-8")
    obj: dict[str, object] = {"slug": slug, "files": files}
    if textures:
        obj["textures"] = textures
    if tex_meta:
        obj["texMeta"] = tex_meta
    if entity_textures:
        obj["entityTextures"] = entity_textures
    if item_textures:
        obj["itemTextures"] = item_textures
    if audio:
        obj["audio"] = audio
    payload = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
    # Prevent closing </script> tags inside embedded text from breaking HTML parsing
    payload = payload.replace("</script", "<\\/script").replace("</SCRIPT", "<\\/SCRIPT")
    inject = f'    <script>window.__PRELOADED_PROJECT__={payload};</script>\n    <script type="module">'
    marker = '    <script type="module">'
    if marker not in html:
        raise SystemExit(f"Could not find module script marker in {base_html}")
    updated = html.replace(marker, inject, 1)
    # Give each duplicate a clear browser tab title
    updated = re.sub(r"<title>.*?</title>", f"<title>Voxel Tester — {slug}</title>", updated, count=1)
    out_html.write_text(updated, encoding="utf-8")
    return len(updated.encode("utf-8"))


def bind_free_server(start_port: int, handler) -> tuple[ReuseTCPServer, int]:
    for port in range(start_port, start_port + 50):
        try:
            return ReuseTCPServer(("127.0.0.1", port), handler), port
        except OSError:
            continue
    raise SystemExit(f"No free port found between {start_port} and {start_port + 49}.")


def main() -> int:
    ap = argparse.ArgumentParser(description="Serve or duplicate tools/tester/tester.html for instant 3D pre-flight preview.")
    ap.add_argument("slug", nargs="?", default=None, help="Project slug (or repo-relative folder path)")
    ap.add_argument("--raw", action="store_true", help="Open/embed projects/<slug>/ even if public/mc-preview/<slug>/ exists")
    ap.add_argument("--copy", action="store_true", help="Duplicate master tester.html -> tools/tester/tester-<slug>.html (gitignored) with project embedded")
    ap.add_argument("--build-only", action="store_true", help="With --copy: write the standalone HTML copy and exit (do not start a server)")
    ap.add_argument("--out", default=None, help="Optional custom output filename inside tools/tester/ when using --copy")
    ap.add_argument("--session", default=None, help="Custom localStorage session name (default: slug)")
    ap.add_argument("--watch", action="store_true", help="Enable 5s live-reload polling in tester.html over HTTP")
    ap.add_argument("--port", type=int, default=8765, help="Starting local port on 127.0.0.1 (auto-increments if busy)")
    ap.add_argument("--no-open", action="store_true", help="Print URL without opening a browser tab")
    ap.add_argument("--force-unsafe", action="store_true", help="Bypass preflight/reference_gate block when exporting debug HTML (NEVER ship!)")
    args = ap.parse_args()

    base_html = ROOT / "tools" / "tester" / "tester.html"
    if not base_html.is_file():
        print(f"Missing {base_html}", file=sys.stderr)
        return 1

    http_rel, raw_rel = resolve_project_path(args.slug, args.raw)
    slug_name = Path(raw_rel or http_rel).name if (raw_rel or http_rel) else "default"
    session = safe_session_name(args.session or slug_name)

    served_html = base_html
    if args.copy:
        # HARD GATEKEEPER: Refuse to export a standalone HTML for raw projects with preflight/reference_gate FAILs!
        if raw_rel and not args.force_unsafe:
            _proj_dir = ROOT / raw_rel
            sys.path.insert(0, str(ROOT / "scripts"))
            import preflight as _pf
            import reference_gate as _rg
            _pf_fails, _ = _pf.check_project(_proj_dir, strict_flag=True)
            _rg_fails, _ = _rg.check_reference_compliance(_proj_dir, strict_flag=True)
            _all_gate_fails: list[str] = list(dict.fromkeys(list(_pf_fails) + list(_rg_fails)))
            if _all_gate_fails:
                print(f"BLOCKED HTML EXPORT — {len(_all_gate_fails)} gate FAIL(s) on {slug_name}:", file=sys.stderr)
                for _gf in _all_gate_fails[:20]:
                    print(f"  {_gf}", file=sys.stderr)
                print("Fix every FAIL above (or pass --force-unsafe strictly for local debugging).", file=sys.stderr)
                return 1
        dup_name = args.out or f"tester-{session}.html"
        if not dup_name.startswith("tester-"):
            dup_name = f"tester-{dup_name}"
        if not dup_name.endswith(".html"):
            dup_name += ".html"
        served_html = ROOT / "tools" / "tester" / dup_name
        embed_files = collect_embed_files(slug_name, raw_rel, http_rel)
        embed_tex, embed_meta = collect_embed_textures(embed_files)
        embed_ent = collect_embed_entity_textures(embed_files)
        embed_items = collect_embed_item_textures(embed_files)
        embed_audio = collect_embed_audio(raw_rel, embed_files)
        size_bytes = write_duplicated_copy(
            base_html, served_html, session, embed_files, embed_tex, embed_meta, embed_ent, embed_items, embed_audio
        )
        n_sfx = len(embed_audio.get("sfx") or {}) if isinstance(embed_audio, dict) else 0
        has_bgm = "yes" if (isinstance(embed_audio, dict) and embed_audio.get("music")) else "no"
        print(
            f"Created standalone copy: tools/tester/{dup_name} "
            f"({len(embed_files)} embedded files, {len(embed_tex)} block tex, {len(embed_ent)} entity/skin tex, "
            f"{len(embed_items)} item tex, bgm={has_bgm}, sfx={n_sfx}, {size_bytes/1024:.1f} KB)",
            flush=True,
        )
        try:
            sys.path.insert(0, str(ROOT / "scripts"))
            import reference_gate as _rg
            for fk, ftxt in embed_files:
                if fk == "anim/shots.json":
                    is_ph, ph_desc = _rg._shot_is_uniform_placeholder(json.loads(ftxt))
                    has_w = any(k.endswith("words.json") for k, _ in embed_files)
                    if is_ph and not has_w:
                        print(f"  WARNING: STUB shots.json ({ph_desc}) — preview timings & framing are approximate until CI TTS runs!", file=sys.stderr)
        except Exception:
            pass
        print(f"  Direct file URL: file://{served_html}", flush=True)
        try:
            sys.path.insert(0, str(ROOT / "scripts"))
            from verify_tester import verify_html as _verify_html
            _v_errs, _v_warns = _verify_html(served_html, expected_slug=session)
            for _vw in _v_warns[:8]:
                print(f"  [verify WARN] {_vw}", file=sys.stderr)
            for _ve in _v_errs[:12]:
                print(f"  [verify FAIL] {_ve}", file=sys.stderr)
            if _v_errs:
                try:
                    served_html.unlink(missing_ok=True)
                except Exception:
                    pass
                print(f"  ERROR: verify_tester failed ({len(_v_errs)} FAIL) — removed broken export; fix JSON before opening!", file=sys.stderr)
                return 1
            print(f"  [verify OK] {dup_name}: 0 FAIL, {len(_v_warns)} WARN (slug, shots, pairs, held items, acts)", flush=True)
        except Exception as _exc:
            print(f"  [verify SKIP] {_exc}", file=sys.stderr)
        if args.build_only:
            return 0
    elif args.build_only:
        raise SystemExit("--build-only requires --copy.")

    params: dict[str, str] = {"session": session}
    if http_rel and (not args.copy or not args.raw):
        params["project"] = f"/{http_rel}"
    if args.watch:
        params["watch"] = "1"
    qs = f"?{urllib.parse.urlencode(params)}"

    handler = functools.partial(NoCacheHandler, directory=str(ROOT))
    httpd, port = bind_free_server(args.port, handler)
    url = f"http://127.0.0.1:{port}/tools/tester/{served_html.name}{qs}"

    print(f"Voxel Animation Pre-flight Tester ready (session={session}):\n  {url}", flush=True)
    if port != args.port:
        print(f"  Note: port {args.port} was busy (another session running), using {port}.", flush=True)
    if http_rel:
        print(f"  Project: {http_rel}", flush=True)
        if http_rel.startswith("projects/") and not (ROOT / http_rel / "audio" / "words.json").is_file():
            print("  Note: raw mode uses narration.md / narrationText captions until words.json exists.", flush=True)
    print("Press Ctrl+C to stop.", flush=True)

    try:
        with httpd:
            if not args.no_open:
                try:
                    webbrowser.open(url)
                except Exception:
                    pass
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
