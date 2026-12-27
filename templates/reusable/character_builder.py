#!/usr/bin/env python3
"""character_builder.py — one-call unique character factory (skins + cast configs).

Weak-model friendly:
    from prefabs import character, build_cast
    cast = build_cast({
        "hero": "new:Leo:kid",
        "mom": "new:Mara:hero",
        "dad": "new:Rowan:hero",
    })
    # or direct:
    cfg = character("Mayor Ash", role="hero")

What it does:
  * Deterministically generates a UNIQUE 64x64 player skin PNG per character name/seed by
    transforming an existing channel skin (hue/palette/pattern) and proving pixel distance
    against every other existing/generated skin in assets/skins/wide/.
  * Writes the PNG to assets/skins/wide/char-<slug>.png AND mc-assets/custom/skins/wide/char-<slug>.png
    so the Tester embed + Remotion both find it.
  * Returns a preflight-safe cast config dict (player skin or villager/mob appearance).
  * Non-player roles map to distinct villager/mob configs (still unique where possible).
"""
from __future__ import annotations

import colorsys
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIN_DIR = ROOT / "assets" / "skins" / "wide"
CUSTOM_SKIN_DIR = ROOT / "mc-assets" / "custom" / "skins" / "wide"

_BASE_SKINS: tuple[str, ...] = (
    "itt_red", "itt_girl", "itt_kid", "mv_hero", "server_hero", "server_owner",
    "server_friend_a", "server_friend_b", "server_friend_c", "server_mom",
    "server_bully", "server_griefer", "explainer_builder", "explainer_maya",
    "explainer_sam", "felint", "sterling",
)

_ROLE_SIZES: dict[str, tuple[float, float | None]] = {
    "hero": (1.8, None),
    "lead": (1.8, None),
    "adult": (1.8, None),
    "mom": (1.8, None),
    "mum": (1.8, None),
    "mother": (1.8, None),
    "dad": (1.8, None),
    "father": (1.8, None),
    "villain": (1.85, None),
    "rival": (1.8, None),
    "friend": (1.75, None),
    "elder": (1.85, None),
    "old": (1.72, None),
    "kid": (1.35, 0.75),
    "child": (1.35, 0.75),
    "boy": (1.35, 0.75),
    "girl": (1.35, 0.75),
    "baby": (1.0, 0.55),
    "toddler": (1.1, 0.62),
    "teen": (1.62, 0.9),
}

_VILLAGER_TYPES = ("plains", "taiga", "savanna", "desert", "snow", "swamp", "jungle")
_VILLAGER_PROFS = ("farmer", "librarian", "cleric", "butcher", "mason", "fletcher", "shepherd", "armorer", "fisherman", "weaponsmith", "toolsmith", "cartographer", "nitwit")


def _slugify(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", str(name or "").strip().lower()).strip("-")
    return s or "character"


def _seed_int(name: str, seed) -> int:
    raw = f"{name}|{seed}" if seed is not None else str(name)
    return int(hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12], 16)


def _recolor_png(base_path: Path, out_path: Path, key: int) -> None:
    """Deterministic palette/pattern transform that keeps the skin human-readable but unique."""
    from PIL import Image

    img = Image.open(base_path).convert("RGBA")
    src = img.load()
    w, h = img.size
    hue_shift = (key % 360) / 360.0
    sat_mul = 0.72 + ((key >> 9) % 60) / 100.0
    val_mul = 0.82 + ((key >> 15) % 34) / 100.0
    accent_hue = (((key >> 21) % 360) / 360.0)
    pattern = (key >> 5) % 4
    seed_a = (key >> 11) & 0xFFFF
    seed_b = (key >> 23) & 0xFFFF
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dst = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = src[x, y]
            if a == 0:
                continue
            hh, ss, vv = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            nh = (hh + hue_shift) % 1.0
            ns = min(1.0, ss * sat_mul + 0.04)
            nv = min(1.0, max(0.0, vv * val_mul + 0.02))
            # pattern accents on the main body/head rows keep characters distinct at a glance
            accent = False
            if pattern == 0:
                accent = (y % 8 in (2, 3)) and (x + y) % 5 == 0
            elif pattern == 1:
                accent = ((x // 4 + y // 4) % 2 == 0) and y < 32
            elif pattern == 2:
                accent = (x % 8 in (1, 2)) and (y + seed_a) % 7 < 3
            else:
                accent = (y > 38) and ((x + y + seed_b) % 9 < 2)
            if accent:
                nh = (accent_hue + (0.08 if seed_b % 2 else -0.08)) % 1.0
                ns = min(1.0, 0.55 + 0.3 * (ss > 0.25))
                nv = min(1.0, max(0.12, nv * 0.95))
            rr, gg, bb = colorsys.hsv_to_rgb(nh, ns, nv)
            dst[x, y] = (int(rr * 255), int(gg * 255), int(bb * 255), a)
    out.save(out_path)


def _mean_diff(path_a: Path, path_b: Path) -> float:
    from PIL import Image, ImageChops, ImageStat

    a = Image.open(path_a).convert("RGBA")
    b = Image.open(path_b).convert("RGBA")
    if a.size != b.size:
        b = b.resize(a.size)
    diff = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
    st = ImageStat.Stat(diff)
    return sum(st.mean) / 3.0


def _skin_sources() -> list[Path]:
    srcs = [SKIN_DIR / f"{n}.png" for n in _BASE_SKINS if (SKIN_DIR / f"{n}.png").is_file()]
    if not srcs and SKIN_DIR.is_dir():
        srcs = sorted(SKIN_DIR.glob("*.png"))
    return srcs


def _min_distance_to_others(out_path: Path, ignore: set[Path]) -> float:
    best = 999.0
    for p in sorted(SKIN_DIR.glob("*.png")):
        if p.resolve() in ignore or p.resolve() == out_path.resolve():
            continue
        try:
            best = min(best, _mean_diff(out_path, p))
        except Exception:
            continue
    return best


def character(name: str, role: str = "hero", seed=None, **overrides) -> dict:
    """Create (or reuse deterministically) a unique character config.

    name: human display name ("Mayor Ash", "Leo") — also drives the unique skin slug.
    role: hero/adult/kid/child/baby/teen OR villager:<profession> OR a CAST_PRESETS mob preset name.
    seed: optional int/str to reroll the look deterministically.
    overrides: any cast-config field (facing, scale, h, upsideDown, baby, allowClone, ...).
    """
    nm = str(name or "Character").strip() or "Character"
    rl = str(role or "hero").strip().lower()
    key = _seed_int(f"{nm}|{rl}", seed)
    slug = _slugify(nm)

    # Non-player roles: villager / mob presets (still distinct per name via deterministic pick).
    if rl.startswith("villager") or rl in ("baker", "farmer", "librarian", "blacksmith", "priest", "elder-villager"):
        prof_req = rl.split(":", 1)[1] if ":" in rl else (rl if rl in _VILLAGER_PROFS else None)
        vtype = _VILLAGER_TYPES[(key >> 4) % len(_VILLAGER_TYPES)]
        prof = prof_req if prof_req in _VILLAGER_PROFS else _VILLAGER_PROFS[(key >> 9) % len(_VILLAGER_PROFS)]
        cfg: dict = {"mob": "villager", "overlays": [f"type/{vtype}", f"profession/{prof}"], "h": 1.95}
        if rl.endswith("kid") or "baby" in rl:
            cfg.update({"baby": True, "h": 0.95})
        cfg.update({k: v for k, v in overrides.items() if v is not None})
        return cfg

    from .cast_skins import CAST_PRESETS

    if rl in CAST_PRESETS:
        import copy
        cfg = copy.deepcopy(CAST_PRESETS[rl])
        cfg.update({k: v for k, v in overrides.items() if v is not None})
        return cfg

    # Player character with generated unique skin.
    srcs = _skin_sources()
    if not srcs:
        raise FileNotFoundError(f"No base skins found in {SKIN_DIR}")
    SKIN_DIR.mkdir(parents=True, exist_ok=True)
    CUSTOM_SKIN_DIR.mkdir(parents=True, exist_ok=True)
    skin_key = f"char-{slug}"
    out_path = SKIN_DIR / f"{skin_key}.png"
    custom_path = CUSTOM_SKIN_DIR / f"{skin_key}.png"
    base = srcs[(key >> 3) % len(srcs)]
    # Deterministic retry with salted seeds until pixel distance vs all other skins is healthy.
    attempt_key = key
    for attempt in range(12):
        _recolor_png(base, out_path, attempt_key)
        dist = _min_distance_to_others(out_path, ignore={base.resolve()})
        if dist >= 7.5:
            break
        attempt_key = _seed_int(f"{nm}|{rl}|{attempt + 1}", seed)
    custom_path.write_bytes(out_path.read_bytes())

    h_val, scale_val = _ROLE_SIZES.get(rl, _ROLE_SIZES["hero"])
    cfg = {"mob": "player", "skin": f"wide/{skin_key}", "h": h_val}
    if scale_val is not None:
        cfg["scale"] = scale_val
    if rl in ("kid", "child", "boy", "girl", "baby", "toddler"):
        cfg["baby"] = True
    cfg.update({k: v for k, v in overrides.items() if v is not None})
    return cfg


def parse_character_spec(spec: str) -> tuple[str, str] | None:
    """Parse 'new:Name:role' / 'character:Name:role' / 'character:Name' -> (name, role)."""
    if not isinstance(spec, str):
        return None
    s = spec.strip()
    for pref in ("new:", "character:", "char:"):
        if s.lower().startswith(pref):
            rest = s[len(pref):].strip()
            if not rest:
                return None
            parts = rest.split(":", 1)
            name = parts[0].strip() or "Character"
            role = parts[1].strip() if len(parts) > 1 and parts[1].strip() else "hero"
            return name, role
    return None
