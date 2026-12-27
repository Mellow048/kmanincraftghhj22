#!/usr/bin/env python3
"""
prefabs.py — Single clean import facade for `templates/reusable/`.

Both weak (30-40 AA) and strong models can import everything with one line:
    from prefabs import (
        build_cast, cast_preset, CAST_PRESETS,
        walk_path, run_path, jump_arc, chest_open_jump, door_open_peek,
        villagers_dance_joy, crowd_gasp_and_scatter, golem_defend_and_heal,
        bat_fly_sweep, slide_item_across, desk_computer_play, storytime_media_overlay,
        build_organic_village, build_house_interior, build_cavern_village,
        build_storytime_bedroom, build_smp_spawn_plaza,
    )
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL_DIR = ROOT / "templates"
if str(TPL_DIR) not in sys.path:
    sys.path.insert(0, str(TPL_DIR))

from reusable import (  # noqa: E402, F401
    CAST_PRESETS,
    TOPIC_CAST_STARTERS,
    bat_fly_sweep,
    build_cast,
    build_cavern_village,
    build_house_interior,
    build_organic_village,
    build_smp_spawn_plaza,
    build_storytime_bedroom,
    build_town_porch_and_doors,
    cast_preset,
    chest_open_jump,
    creeper_flee_cat,
    crowd_gasp_and_scatter,
    desk_computer_play,
    door_kick_open,
    door_open_peek,
    face_yaw,
    flashback_distinct_kid,
    front_dialogue_pair,
    golem_defend_and_heal,
    jump_arc,
    open_chest_prop,
    prop_on_table,
    run_path,
    slide_item_across,
    storytime_media_overlay,
    town_torch_rescue,
    villagers_dance_joy,
    walk_path,
    chest_carry_slide,
    visible_bed,
    visible_chest,
    visible_vase,
    visible_letter,
    visible_basket,
    visible_key,
    visible_ring,
    visible_rope,
    visible_ladder,
    visible_mirror,
    visible_paper_bird,
    visible_rose_bush,
    visible_alarm_clock,
    visible_bucket,
    visible_cake,
    visible_clock,
    visible_frame,
    visible_lamp,
    visible_map,
    visible_paintbrush,
    visible_plate,
    visible_swing,
)
from reusable import __all__ as _reusable_all  # noqa: E402, F401
from safecraft import (  # noqa: E402, F401
    ACT_ALIASES,
    NON_DRAWABLE_ITEMS,
    WEAR_DEFAULT_SLOTS,
    blink_squint,
    chat_bubble,
    creeper_wade,
    crowd_pack,
    dig_action,
    flashback_grade,
    glyph_line,
    hold_item,
    hook_punch_cut,
    item_rain_burst,
    make_block_prop,
    make_boom,
    make_box,
    make_crown_prop,
    make_giant_billboard,
    make_sign_board,
    pour_water_action,
    shield_equip,
    sleep_zzz,
    sub_shot,
    wear_accessory,
)
from safecraft import MEME_FACES, meme_face, sim_sidebar, sim_toast

__all__ = [
    *_reusable_all,
    "ACT_ALIASES",
    "MEME_FACES",
    "NON_DRAWABLE_ITEMS",
    "WEAR_DEFAULT_SLOTS",
    "blink_squint",
    "chat_bubble",
    "creeper_wade",
    "crowd_pack",
    "dig_action",
    "flashback_grade",
    "glyph_line",
    "hold_item",
    "hook_punch_cut",
    "item_rain_burst",
    "make_block_prop",
    "make_boom",
    "make_box",
    "make_crown_prop",
    "make_giant_billboard",
    "make_sign_board",
    "meme_face",
    "pour_water_action",
    "shield_equip",
    "sim_sidebar",
    "sim_toast",
    "sleep_zzz",
    "sub_shot",
    "wear_accessory",
]
