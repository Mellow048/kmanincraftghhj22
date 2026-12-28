#!/usr/bin/env python3
"""
Reusable Minecraft Cast & Skin Presets (`templates/reusable/cast_skins.py`).

Weak-model and strong-model safe: every `mob`, `variant`, `overlays`, `skin`,
`vampire`, and `beard` key matches `src/minecraft/mobs/models.ts` and `assets/skins/wide/`.

Usage:
    from prefabs import CAST_PRESETS, cast_preset, build_cast, TOPIC_CAST_STARTERS
    cast = build_cast({
        "kid": "vampire_kid",
        "mum": "vampire_mom",
        "golem": "iron_golem",
        "elder": "elder_hiss",
    })
"""
from __future__ import annotations

import copy
import re

CAST_PRESETS: dict[str, dict] = {
    # ---------------- Fantasy / Monster Villagers & Mobs (in-this-town) ----------------
    "vampire_kid": {
        "mob": "villager",
        "baby": True,
        "vampire": True,
        "overlays": ["type/taiga"],
        "h": 0.95,
    },
    "vampire_mom": {
        "mob": "villager",
        "vampire": True,
        "overlays": ["type/plains", "profession/cleric"],
        "h": 1.95,
    },
    "bat": {"mob": "bat", "h": 0.9},
    "elder_hiss": {
        "mob": "creeper",
        "h": 2.2,
        "scale": 1.18,
        "beard": True,
    },
    "creeper_kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "creeper": {"mob": "creeper", "h": 1.9},
    "cat_red": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
    "cat_tabby": {"mob": "cat", "variant": "entity/cat/tabby", "h": 0.62},
    "cat_black": {"mob": "cat", "variant": "entity/cat/all_black", "h": 0.62},
    "cat_calico": {"mob": "cat", "variant": "entity/cat/calico", "h": 0.62},
    "cat_siamese": {"mob": "cat", "variant": "entity/cat/siamese", "h": 0.62},
    "cat_white": {"mob": "cat", "variant": "entity/cat/white", "h": 0.62},
    "zombie_kid": {"mob": "zombie", "baby": True, "h": 0.95},
    "zombie": {"mob": "zombie", "h": 1.85},
    "zombie_villager": {
        "mob": "zombie_villager",
        "overlays": ["type/plains"],
        "h": 1.95,
    },
    "zombie_villager_kid": {
        "mob": "zombie_villager",
        "baby": True,
        "overlays": ["type/plains"],
        "h": 0.95,
    },
    "iron_golem": {"mob": "iron_golem", "h": 2.7},
    "golem_crack_low": {
        "mob": "iron_golem",
        "variant": "entity/iron_golem/iron_golem_crackiness_low",
        "h": 2.7,
    },
    "golem_crack_med": {
        "mob": "iron_golem",
        "variant": "entity/iron_golem/iron_golem_crackiness_medium",
        "h": 2.7,
    },
    "golem_crack_high": {
        "mob": "iron_golem",
        "variant": "entity/iron_golem/iron_golem_crackiness_high",
        "h": 2.7,
    },
    "pillager": {"mob": "pillager", "h": 1.95},
    "vindicator": {"mob": "vindicator", "h": 1.95},
    "wandering_trader": {"mob": "wandering_trader", "h": 1.95},
    "trader_llama": {
        "mob": "trader_llama",
        "variant": "entity/llama/creamy",
        "h": 1.87,
    },
    "enderman": {"mob": "enderman", "h": 2.9},
    "skeleton": {"mob": "skeleton", "h": 1.95},
    "wolf": {"mob": "wolf", "h": 0.85},
    "stray_dog": {"mob": "wolf", "h": 0.85},
    "stray_cat": {"mob": "cat", "variant": "entity/cat/tabby", "h": 0.62},
    "pig": {"mob": "pig", "h": 0.9},

    # ---------------- Ordinary Villagers (Distinct Biome & Profession Townsfolk) ----------------
    "villager_kid": {"mob": "villager", "baby": True, "overlays": ["type/plains"], "h": 0.95},
    "villager_farmer": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "villager_librarian": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "villager_cleric": {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "villager_butcher": {"mob": "villager", "overlays": ["type/savanna", "profession/butcher"], "h": 1.95},
    "villager_desert": {"mob": "villager", "overlays": ["type/desert", "profession/mason"], "h": 1.95},
    "villager_taiga": {"mob": "villager", "overlays": ["type/taiga", "profession/fletcher"], "h": 1.95},
    "villager_savanna": {"mob": "villager", "overlays": ["type/savanna", "profession/shepherd"], "h": 1.95},
    "villager_snow": {"mob": "villager", "overlays": ["type/snow", "profession/armorer"], "h": 1.95},
    "villager_swamp": {"mob": "villager", "overlays": ["type/swamp", "profession/fisherman"], "h": 1.95},
    "villager_nitwit": {"mob": "villager", "overlays": ["type/plains", "profession/nitwit"], "h": 1.95},
    "villager_blacksmith": {"mob": "villager", "overlays": ["type/plains", "profession/weaponsmith"], "h": 1.95},

    # ---------------- Player Skins (`assets/skins/wide/*.png` — Always Visually Distinct) ----------------
    "itt_hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
    "itt_girl": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
    "itt_kid": {"mob": "player", "skin": "wide/itt_kid", "h": 1.35, "scale": 0.75},
    "kid_blue": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.35, "scale": 0.75},
    "kid_friend": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.35, "scale": 0.75},
    "kid_stranger": {"mob": "player", "skin": "wide/explainer_sam", "h": 1.35, "scale": 0.75},
    "kid_bully": {"mob": "player", "skin": "wide/server_bully", "h": 1.35, "scale": 0.75},
    "itt_mom": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    "itt_dad": {"mob": "player", "skin": "wide/itt_dad", "h": 1.8},
    "itt_rival": {"mob": "player", "skin": "wide/server_bully", "h": 1.8},

    "explainer_paul": {"mob": "player", "skin": "wide/felint", "h": 1.8},
    "explainer_mod": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    "explainer_builder": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "explainer_sam": {"mob": "player", "skin": "wide/explainer_sam", "h": 1.8},
    "explainer_maya": {"mob": "player", "skin": "wide/explainer_maya", "h": 1.8},

    "server_hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "server_owner": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "server_friend_a": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "server_friend_b": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "server_friend_c": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
    "server_griefer": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},

    "story_creator": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "story_kid": {"mob": "player", "skin": "wide/server_hero", "h": 1.35, "scale": 0.75},
    "story_colead": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "story_rival": {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
}


def cast_preset(name: str, **overrides) -> dict:
    """Return a clean deep copy of a verified CAST_PRESETS entry with optional field overrides.

    Also accepts character-builder specs so weak models create NEW characters instead of reusing:
        cast_preset("new:Mayor Ash:hero")
        cast_preset("character:Leo:kid")
        cast_preset("character:Mara")           # role defaults to hero
    """
    from .character_builder import character, parse_character_spec
    parsed = parse_character_spec(name) if isinstance(name, str) else None
    if parsed is not None:
        return character(parsed[0], parsed[1], **overrides)
    if name not in CAST_PRESETS:
        raise KeyError(
            f"Unknown cast preset '{name}'. Available presets: {sorted(CAST_PRESETS)}. "
            "To create a NEW character use 'new:<Name>:<role>' (e.g. 'new:Mayor Ash:hero') or character(name, role)."
        )
    out = copy.deepcopy(CAST_PRESETS[name])
    for k, v in overrides.items():
        if v is not None:
            out[k] = v
    return out


def build_cast(spec: dict[str, str | tuple[str, dict]], extra: dict[str, dict] | None = None) -> dict[str, dict]:
    """Build a preflight-safe kebab-case cast dictionary from preset names.

    Example:
        build_cast({
            "kid": "vampire_kid",
            "mum": "vampire_mom",
            "cat": ("cat_red", {"variant": "entity/cat/tabby"}),
        })
    """
    cast: dict[str, dict] = {}
    for cid, target in spec.items():
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(cid)):
            raise ValueError(f"Cast id '{cid}' must be kebab-case (lowercase letters, digits, hyphens — no underscores).")
        if isinstance(target, tuple):
            pname, ov = target
            cast[cid] = cast_preset(pname, **(ov or {}))
        elif isinstance(target, dict):
            cast[cid] = copy.deepcopy(target)
        else:
            cast[cid] = cast_preset(target)
    if extra:
        for cid, cfg in extra.items():
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(cid)):
                raise ValueError(f"Cast id '{cid}' must be kebab-case.")
            cast[cid] = copy.deepcopy(cfg)
    return cast


TOPIC_CAST_STARTERS: dict[str, dict[str, str]] = {
    "in-this-town": {
        "hero": "itt_hero",
        "girl": "itt_girl",
        "rival": "itt_rival",
        "friend": "server_friend_c",
        "other-kid": "kid_stranger",
        "stray-dog": "stray_dog",
        "mom": "itt_mom",
        "dad": "itt_dad",
        "eld1": "villager_librarian",
        "eld2": "villager_farmer",
        "npc1": "villager_butcher",
        "npc2": "villager_cleric",
        "golem": "iron_golem",
    },
    "explainer": {
        "hero": "explainer_paul",
        "colead": "explainer_mod",
        "builder": "explainer_builder",
        "sam": "explainer_sam",
        "maya": "explainer_maya",
        "vil": "villager_librarian",
    },
    "server-lore": {
        "hero": "server_hero",
        "owner": "server_owner",
        "friend": "server_friend_a",
        "griefer": "server_griefer",
        "mom": "itt_mom",
    },
    "story-time": {
        "hero": "story_creator",
        "kid": "story_kid",
        "colead": "story_colead",
        "rival": "story_rival",
        "fan1": "server_friend_b",
        "fan2": "itt_girl",
    },
}
