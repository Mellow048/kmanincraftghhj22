#!/usr/bin/env python3
"""
Reusable Motion, Acting, Prop & StoryTime Overlays (`templates/reusable/motion_acts.py`).

Built for 30-60 AA models so common 3D choreography works on Shot 1 with zero
chest-phasing, zero frozen statues, zero missing mouths, and clean facing angles:
  - `face_yaw(frm, to)` -> engine yaw (+Z=0, +X=-90, -X=+90)
  - `walk_path(...)` / `run_path(...)` / `jump_arc(...)`
  - `chest_open_jump(...)` -> opens lid & vaults cleanly UP/OVER solid chest rim
  - `door_open_peek(...)` -> animated doorway knock/reach + swinging door + peek
  - `villagers_dance_joy(...)` -> staggered celebratory crowd dancing/clapping
  - `crowd_gasp_and_scatter(...)` -> threat shock + synchronized retreat
  - `golem_defend_and_heal(...)` -> golem smash + crack beat + bat ingot heal
  - `bat_fly_sweep(...)` -> winged aerial curve across rooftops/nights
  - `slide_item_across(...)` -> non-static sliding/tossed `raw["items"]` trajectory
  - `desk_computer_play(...)` -> animated gamer desk beat (`DeskComputer` + `tap`)
  - `storytime_media_overlay(...)` -> verified `StoryMedia` card/fullscreen/split spec
"""
from __future__ import annotations

import math


def _pt3(p: list[float] | tuple[float, ...]) -> list[float]:
    return [round(float(p[0]), 3), round(float(p[1]), 3), round(float(p[2]), 3)]


def face_yaw(frm: list[float], to: list[float]) -> float:
    """Engine yaw facing from `frm` toward `to` (+Z=0, +X=-90, -X=+90)."""
    dx, dz = float(to[0]) - float(frm[0]), float(to[2]) - float(frm[2])
    if abs(dx) < 1e-4 and abs(dz) < 1e-4:
        return 0.0
    return round(-math.degrees(math.atan2(dx, dz)), 1)


def walk_path(
    points: list[list[float] | str],
    *,
    start: int | str = 0,
    speed: float = 0.075,
    facing: float | None = None,
    look=None,
    gait: str | None = None,
    allow_treadmill: bool = False,
    **extra,
) -> dict:
    """Build a valid continuous `figs[id]` walking spec with automatic heading yaw & arrival idle (`stopF`).

    Delegates to the same safety rails as `safecraft.walk_path`: blocks snail speeds (`<0.025`),
    auto-settles tiny `<0.25m` walks to stationary idle, and writes `autoIdle=True` + `stopF`.
    """
    via = [p if isinstance(p, str) else _pt3(p) for p in points]
    num_pts = [p for p in via if isinstance(p, list) and len(p) >= 3]
    total_dist = (
        sum(math.hypot(b[0] - a[0], b[2] - a[2]) for a, b in zip(num_pts, num_pts[1:]))
        if len(num_pts) >= 2
        else 0.0
    )
    spd = float(speed)
    if not allow_treadmill:
        if spd < 0.025:
            raise ValueError(
                f"walk_path: speed={spd} is below 0.025 (causes slow walk-in-place treadmill). "
                "Use speed >= 0.045 (typical walk: 0.075, run: 0.135) or pass allow_treadmill=True."
            )
        if len(num_pts) >= 2 and total_dist < 0.25:
            idle_out: dict = {"at": num_pts[-1]}
            if facing is not None:
                idle_out["facing"] = float(facing)
            elif len(num_pts) >= 2:
                idle_out["facing"] = face_yaw(num_pts[0], num_pts[-1])
            if look is not None:
                idle_out["look"] = look
            idle_out.update(extra)
            return idle_out
    if facing is None and len(via) >= 2 and isinstance(via[-1], list) and isinstance(via[-2], list):
        facing = face_yaw(via[-2], via[-1])
    if look is not None and facing is not None and isinstance(look, (list, tuple)) and len(look) >= 3 and via and isinstance(via[0], list):
        if math.hypot(float(look[0]) - float(via[0][0]), float(look[2]) - float(via[0][2])) >= 0.8:
            want_yaw = face_yaw(via[0], list(look))
            if abs(((want_yaw - float(facing) + 180.0) % 360.0) - 180.0) > 125.0:
                look = None
    walk_obj: dict = {"via": via, "start": start, "speed": round(spd, 4), "autoIdle": True}
    if isinstance(start, (int, float)) and not isinstance(start, bool) and total_dist > 0 and spd > 0:
        walk_obj["stopF"] = int(start) + max(1, math.ceil(total_dist / spd))
    out: dict = {"walk": walk_obj}
    if facing is not None:
        out["facing"] = float(facing)
    if look is not None:
        out["look"] = look
    if gait:
        out["gait"] = gait
    if allow_treadmill:
        out["allow_treadmill"] = True
    out.update(extra)
    return out


def run_path(
    points: list[list[float] | str],
    *,
    start: int | str = 0,
    speed: float = 0.135,
    facing: float | None = None,
    look=None,
    allow_treadmill: bool = False,
    **extra,
) -> dict:
    """Build a sprinting (`gait='run'`) `figs[id]` path with automatic heading yaw & arrival idle (`stopF`)."""
    return walk_path(points, start=start, speed=speed, facing=facing, look=look, gait="run", allow_treadmill=allow_treadmill, **extra)


def jump_arc(
    frm: list[float],
    to: list[float],
    *,
    peak_h: float = 1.25,
    f0: int = 0,
    f1: int = 22,
    facing: float | None = None,
    look=None,
    steps: int = 5,
    **extra,
) -> dict:
    """Smooth parabolic 3D arc `keys` list from `frm` -> `to` (never linear ground slide)."""
    a = _pt3(frm)
    b = _pt3(to)
    f0_i = int(f0)
    f1_i = max(f0_i + 4, int(f1))
    n = max(3, int(steps))
    fc = face_yaw(a, b) if facing is None else float(facing)
    top_y = max(a[1], b[1]) + float(peak_h)
    keys = []
    for i in range(n + 1):
        u = i / float(n)
        f = f0_i if i == 0 else (f1_i if i == n else round(f0_i + (f1_i - f0_i) * u))
        x = a[0] + (b[0] - a[0]) * u
        z = a[2] + (b[2] - a[2]) * u
        base_y = a[1] + (b[1] - a[1]) * u
        lift = 4.0 * u * (1.0 - u) * (top_y - max(a[1], b[1]))
        keys.append({"f": int(f), "at": [round(x, 3), round(base_y + lift, 3), round(z, 3)], "facing": fc})
    out: dict = {"keys": keys, "facing": fc}
    if look is not None:
        out["look"] = look
    out.update(extra)
    return out


def chest_open_jump(
    chest_at: list[float],
    start_pos: list[float],
    land_pos: list[float],
    *,
    open_at: int = 0,
    jump_at: int = 8,
    land_at: int = 24,
    f_end: int = 38,
    lid_open_val: float = 0.85,
    facing: float | None = None,
    look=None,
) -> dict:
    """Choreograph an actor/cat jumping UP & IN/OVER an open chest without phasing through wood.

    Returns dict with keys:
      - `fig`: complete `figs[id]` entry (`keys` + safe `>= chest_y + 1.05` crest)
      - `chest`: complete `raw['chests']` dict (`open` keyframes synced to `open_at`)
      - `acts`: recommended act list (`bounce` / `reach` + `expr="excited"`)
      - `tags`: `["airborne:<actor>@jump_at-land_at"]` helper note
    """
    cx, cy, cz = float(chest_at[0]) + 0.5, float(chest_at[1]), float(chest_at[2]) + 0.5
    s0 = _pt3(start_pos)
    p1 = _pt3(land_pos)
    fc = face_yaw(s0, [cx, cy, cz]) if facing is None else float(facing)
    dx, dz = cx - s0[0], cz - s0[2]
    d = math.hypot(dx, dz) or 1.0
    # Wait outside the +-0.58m wooden collision rim before launching vertically above lid
    if max(abs(dx), abs(dz)) <= 0.62:
        approach = [round(cx - (dx / d) * 0.72, 3), s0[1], round(cz - (dz / d) * 0.72, 3)]
    else:
        approach = [round(cx - (dx / d) * 0.65, 3), s0[1], round(cz - (dz / d) * 0.65, 3)]
    rim_y = round(max(cy + 1.15, p1[1] + 0.55), 3)
    ap_f = max(int(jump_at) + 3, round(int(jump_at) + (int(land_at) - int(jump_at)) * 0.25))
    mid_f = max(ap_f + 2, round((int(jump_at) + int(land_at)) * 0.58))
    keys = [
        {"f": 0, "at": s0, "facing": fc},
        {"f": int(jump_at), "at": approach, "facing": fc},
        {"f": ap_f, "at": [approach[0], rim_y, approach[2]], "facing": fc},
        {"f": mid_f, "at": [round((approach[0] + p1[0]) * 0.5, 3), round(rim_y + 0.15, 3), round((approach[2] + p1[2]) * 0.5, 3)], "facing": fc},
        {"f": int(land_at), "at": p1, "facing": fc},
    ]
    if int(f_end) > int(land_at):
        keys.append({"f": int(f_end), "at": p1, "facing": fc})
    fig: dict = {"keys": keys, "facing": fc}
    if look is not None:
        fig["look"] = look
    chest_raw = {
        "at": [int(math.floor(chest_at[0])), int(math.floor(chest_at[1])), int(math.floor(chest_at[2]))],
        "facing": "south",
        "open": [[max(0, int(open_at)), 0], [max(1, int(open_at) + 6), float(lid_open_val)], [max(int(land_at) + 6, int(f_end)), float(lid_open_val)]],
    }
    acts = [
        {"kind": "reach", "f": max(0, int(open_at)), "len": 10, "target": [cx, cy + 0.5, cz]},
        {"kind": "bounce", "f": max(1, int(jump_at)), "len": max(12, int(land_at) - int(jump_at))},
        {"kind": "expr", "f": int(open_at) + 4, "expr": "excited"},
    ]
    return {"fig": fig, "chest": chest_raw, "acts": acts}


def door_open_peek(
    door_at: list[float],
    actor_pos: list[float],
    *,
    open_at: int = 5,
    close_at: int | None = None,
    knock_at: int = 0,
    look_to: list[float] | None = None,
) -> dict:
    """Synchronized doorway interaction: actor knocks/reaches + door swings open + actor double-takes.

    Uses `doubleTake` instead of `peek` (which renders a neon-yellow `#ffd35a` glow proxy in `itw2.ts`).
    """
    dx, dy, dz = int(math.floor(door_at[0])), int(math.floor(door_at[1])), int(math.floor(door_at[2]))
    target = [dx + 0.5, dy + 1.0, dz + 0.5]
    door_keys = [[0, 0], [max(1, int(open_at)), 1]]
    if close_at is not None and int(close_at) > int(open_at):
        door_keys.append([int(close_at), 0])
    acts = [
        {"kind": "knock", "f": int(knock_at), "len": 8, "target": target},
        {"kind": "reach", "f": max(0, int(open_at) - 2), "len": 10, "target": target},
        {"kind": "doubleTake", "f": int(open_at) + 4, "len": 16},
    ]
    return {
        "door": {"at": [dx, dy, dz], "open": door_keys},
        "acts": acts,
        "facing": face_yaw(actor_pos, look_to or target),
    }


def villagers_dance_joy(
    actors: dict[str, list[float]],
    *,
    f0: int = 0,
    total_f: int = 56,
    look_target=None,
    golem_ids: set[str] | tuple[str, ...] = ("golem", "iron-golem", "protector"),
) -> tuple[dict[str, dict], dict[str, list[dict]]]:
    """Produce lively multi-actor joy choreography (jumping, arm waves, nods, happy faces).

    Respects `MINECRAFT-LORE-TRUTHS.md` by never assigning `crouch` to Iron Golem rigs.
    Returns `(figs_dict, acts_dict)` ready to pass into `sb.add_shot(...)`.
    """
    figs: dict[str, dict] = {}
    acts: dict[str, list[dict]] = {}
    golem_set = set(golem_ids)
    items = list(actors.items())
    for idx, (aid, pos) in enumerate(items):
        p = _pt3(pos)
        stagger = (idx * 3) % 9
        f_a = int(f0) + stagger
        span = max(20, int(total_f) - stagger)
        is_golem = aid in golem_set or "golem" in aid.lower()
        # Turn naturally toward target or slight lively 3/4 toward group center (+Z front)
        if isinstance(look_target, list):
            fc = face_yaw(p, look_target)
            lk = look_target
        elif isinstance(look_target, str) and look_target != aid and look_target in actors:
            fc = face_yaw(p, actors[look_target])
            lk = look_target
        else:
            fc = -16.0 if p[0] > 0 else (16.0 if p[0] < 0 else 0.0)
            lk = items[1][0] if (idx == 0 and len(items) > 1) else (items[0][0] if idx != 0 else None)
        figs[aid] = {"at": p, "facing": fc, **({"look": lk} if lk is not None else {})}
        if is_golem:
            acts[aid] = [
                {"kind": "wave", "f": f_a, "len": min(28, span)},
                {"kind": "nod", "f": f_a + 10, "n": 2},
                {"kind": "armsUp", "f": f_a + 18, "len": max(16, span - 18)},
            ]
        else:
            acts[aid] = [
                {"kind": "bounce", "f": f_a, "len": span},
                {"kind": "armsUp" if idx % 2 == 0 else "wave", "f": f_a + 4, "len": max(16, span - 6)},
                {"kind": "expr", "f": f_a, "expr": "happy"},
            ]
    return figs, acts


def crowd_gasp_and_scatter(
    actors: dict[str, list[float]],
    threat_pos: list[float],
    *,
    f_react: int = 6,
    scatter_dist: float = 2.6,
    speed: float = 0.12,
) -> tuple[dict[str, dict], dict[str, list[dict]]]:
    """Turn crowd toward threat, trigger synchronized panicJump + shock, then scatter outward."""
    figs: dict[str, dict] = {}
    acts: dict[str, list[dict]] = {}
    tx, tz = float(threat_pos[0]), float(threat_pos[2])
    for idx, (aid, start) in enumerate(actors.items()):
        s = _pt3(start)
        dx, dz = s[0] - tx, s[2] - tz
        dist = math.hypot(dx, dz) or 1.0
        # Bias scatter left/right along path (+-X) and modestly +Z (never backward into north walls!)
        nx = dx / dist if abs(dx) > 0.25 else (1.0 if idx % 2 == 0 else -1.0)
        nz = max(0.0, min(0.45, dz / dist))
        step_norm = math.hypot(nx, nz) or 1.0
        dest = [
            round(s[0] + (nx / step_norm) * scatter_dist, 3),
            s[1],
            round(s[2] + (nz / step_norm) * scatter_dist, 3),
        ]
        f_move = int(f_react) + 6 + (idx % 3) * 2
        figs[aid] = run_path([s, dest], start=f_move, speed=speed)
        acts[aid] = [
            {"kind": "panicJump", "f": int(f_react) + (idx % 2) * 2, "len": 12},
            {"kind": "expr", "f": max(0, int(f_react) - 2), "expr": "shock"},
        ]
    return figs, acts


def golem_defend_and_heal(
    golem_pos: list[float],
    enemy_pos: list[float],
    *,
    golem_id: str = "golem",
    f_smash: int = 8,
    f_hit: int = 16,
    helper_id: str | None = None,
    helper_from: list[float] | None = None,
    f_heal: int = 26,
) -> dict:
    """Build active golem fight & optional flying bat iron-ingot heal beat.

    Returns dict with keys `figs`, `acts`, `items`, `bursts`, `hurtFlash`.
    """
    gp = _pt3(golem_pos)
    ep = _pt3(enemy_pos)
    g_fc = face_yaw(gp, ep)
    figs: dict[str, dict] = {
        golem_id: {"at": gp, "facing": g_fc, "look": ep},
    }
    acts: dict[str, list[dict]] = {
        golem_id: [
            {"kind": "golemSmash", "f": int(f_smash), "len": 16, "target": ep},
            {"kind": "hurt", "f": int(f_hit), "len": 10},
        ],
    }
    hurt_flash = [{"actor": golem_id, "f": int(f_hit)}]
    items: list[dict] = []
    bursts: list[dict] = []
    if helper_id and helper_from:
        hp0 = _pt3(helper_from)
        drop_from = [round(gp[0], 3), round(gp[1] + 2.8, 3), round(gp[2] + 0.5, 3)]
        fly = bat_fly_sweep(hp0, drop_from, hover_y=max(hp0[1], gp[1] + 2.8), f0=0, f1=max(10, int(f_heal) - 2))
        figs[helper_id] = fly["fig"]
        acts[helper_id] = fly["acts"]
        items.append({
            "item": "iron_ingot",
            "from": drop_from,
            "land": [gp[0], round(gp[1] + 1.4, 3), gp[2]],
            "f": max(4, int(f_heal) - 4),
            "toss": 6,
        })
        bursts.append({"at": [gp[0], round(gp[1] + 1.5, 3), gp[2]], "f": int(f_heal) + 2, "color": "#fff8d6"})
    return {
        "figs": figs,
        "acts": acts,
        "items": items,
        "bursts": bursts,
        "hurtFlash": hurt_flash,
    }


def bat_fly_sweep(
    frm: list[float],
    to: list[float],
    *,
    hover_y: float = 3.0,
    f0: int = 0,
    f1: int = 28,
    look=None,
) -> dict:
    """Wing-flapping 3D bat flight curve with `flap` acts cleanly populated."""
    fig = jump_arc(frm, to, peak_h=max(0.8, float(hover_y) - max(frm[1], to[1])), f0=f0, f1=f1, look=look, steps=4)
    return {
        "fig": fig,
        "acts": [{"kind": "flap", "f": int(f0), "len": max(18, int(f1) - int(f0) + 12)}],
    }


def slide_item_across(
    item: str,
    frm: list[float],
    to: list[float],
    *,
    f: int = 10,
    toss: int = 0,
    spin: float = 0.0,
) -> dict:
    """Create a traveling `raw['items']` item (slides a plate/fish/ingot or tosses it across surfaces)."""
    out: dict = {
        "item": str(item),
        "from": _pt3(frm),
        "land": _pt3(to),
        "f": int(f),
    }
    if int(toss) > 0:
        out["toss"] = int(toss)
    if float(spin) != 0.0:
        out["spin"] = float(spin)
    return out


def desk_computer_play(
    desk_at: list[float],
    actor_at: list[float],
    *,
    f_tap: int = 0,
    tap_len: int = 44,
    click_at: tuple[int, ...] = (6, 16, 26, 36),
    screen: str = "mc",
    chat_user: str | None = None,
    chat_text: str | None = None,
    prompt_text: str | None = None,
    expr: str = "excited",
    broken_keys: bool = False,
) -> dict:
    """Assemble a complete bedroom gaming beat (`fig`, `acts`, `computer`) without Kai-trolling leaks."""
    da = _pt3(desk_at)
    aa = _pt3(actor_at)
    fc = face_yaw(aa, da)
    fig = {"at": aa, "facing": fc, "look": [da[0], round(da[1] + 0.42, 3), da[2]]}
    acts = [
        {"kind": "tap", "f": int(f_tap), "len": int(tap_len), "target": da},
        {"kind": "expr", "f": int(f_tap) + 6, "expr": str(expr)},
    ]
    clicks = []
    for cf in click_at:
        clicks.extend([[int(cf), 0], [int(cf) + 2, 1], [int(cf) + 5, 0]])
    # Face computer monitor cleanly toward actor (while staying readable to +Z cameras)
    comp_fc = face_yaw(da, [aa[0], da[1], max(aa[2], da[2] + 0.3)])
    comp: dict = {
        "at": da,
        "facing": comp_fc,
        "screen": screen,
        "click": clicks,
        "brokenKeys": bool(broken_keys),
    }
    if chat_user is not None:
        comp["chatUser"] = chat_user
    if chat_text is not None:
        comp["chatText"] = chat_text
    if prompt_text is not None:
        comp["promptText"] = prompt_text
    return {"fig": fig, "acts": acts, "computer": comp}


def open_chest_prop(
    prop_id: str,
    at: list[float],
    *,
    open_at: int = 4,
    hold_until: int = 40,
    scale: float = 1.0,
) -> dict:
    """Create a schema-valid interactive 3D Minecraft chest prop (NEVER swap a chest for 'barrel'!)."""
    return {
        "id": str(prop_id),
        "chest": True,
        "at": _pt3(at),
        "scale": float(scale),
        "open": [[max(0, int(open_at) - 1), 0], [max(1, int(open_at) + 5), 0.85], [max(int(open_at) + 8, int(hold_until)), 0.85]],
    }


def creeper_flee_cat(
    creeper_pos: list[float],
    cat_pos: list[float],
    *,
    f_react: int = 4,
    flee_dist: float = 3.2,
    speed: float = 0.135,
) -> tuple[dict, list[dict]]:
    """Authentic vanilla Minecraft reaction: creeper panics and sprints/recoils away from a cat."""
    cp = _pt3(creeper_pos)
    kp = _pt3(cat_pos)
    dx, dz = cp[0] - kp[0], cp[2] - kp[2]
    d = math.hypot(dx, dz) or 1.0
    dest = [
        round(cp[0] + (dx / d) * flee_dist, 3),
        cp[1],
        round(cp[2] + (dz / d) * flee_dist, 3),
    ]
    fig = run_path([cp, dest], start=int(f_react) + 6, speed=speed, facing=face_yaw(cp, kp))
    acts = [
        {"kind": "panicJump", "f": int(f_react), "len": 12},
        {"kind": "expr", "f": max(0, int(f_react) - 1), "expr": "shock"},
    ]
    return fig, acts


def storytime_media_overlay(
    src: str,
    *,
    kind: str = "image",
    layout: str = "card",
    pos: str = "top-right",
    caption: str = "",
    label: str = "",
    from_f: int | str = 6,
    to_f: int | str = "end",
    duration_sec: float | None = None,
    zoom_from: float | None = None,
    zoom_to: float | None = None,
    volume: float = 0.0,
) -> dict:
    """Create a schema-clean `StoryMedia` overlay entry for `ShotBuilder('story-time', media=[...])`."""
    item: dict = {
        "kind": str(kind),
        "src": str(src),
        "layout": str(layout),
        "from": from_f,
        "to": to_f,
    }
    if layout == "card":
        item["pos"] = str(pos)
    if caption:
        item["caption"] = str(caption)
    if label:
        item["label"] = str(label)
    if kind == "video":
        item["volume"] = float(volume)
    if duration_sec is not None:
        item["durationSec"] = float(duration_sec)
    if zoom_from is not None:
        item["zoomFrom"] = float(zoom_from)
    if zoom_to is not None:
        item["zoomTo"] = float(zoom_to)
    return item


def front_dialogue_pair(
    id_a: str,
    pos_a: list[float],
    id_b: str,
    pos_b: list[float],
    *,
    speaker: str | None = None,
    f_talk: int = 2,
    talk_len: int = 36,
    expr_a: str | None = "worried",
    expr_b: str | None = None,
) -> dict:
    """Frame two talking actors in a guaranteed camera-friendly 3/4 two-shot (NEVER back of head!).

    Returns dict with keys `figs`, `acts`, `subject`, `shot`.
    """
    pa = _pt3(pos_a)
    pb = _pt3(pos_b)
    # Bias body yaw toward +Z camera front while keeping natural left/right conversation eye contact
    mid_z = max(pa[2], pb[2]) + 1.8
    fc_a = face_yaw(pa, [pb[0], pa[1], mid_z])
    fc_b = face_yaw(pb, [pa[0], pb[1], mid_z])
    figs = {
        id_a: {"at": pa, "facing": fc_a, "look": id_b},
        id_b: {"at": pb, "facing": fc_b, "look": id_a},
    }
    spk = speaker or id_a
    acts: dict[str, list[dict]] = {
        id_a: [{"kind": "talk" if spk == id_a else "nod", "f": int(f_talk), "len": int(talk_len) if spk == id_a else None, **({"n": 2} if spk != id_a else {})}],
        id_b: [{"kind": "talk" if spk == id_b else "nod", "f": int(f_talk), "len": int(talk_len) if spk == id_b else None, **({"n": 2} if spk != id_b else {})}],
    }
    for lst in acts.values():
        if lst[0].get("len") is None:
            lst[0].pop("len", None)
    if expr_a:
        acts[id_a].append({"kind": "expr", "f": max(0, int(f_talk)), "expr": expr_a})
    if expr_b:
        acts[id_b].append({"kind": "expr", "f": max(0, int(f_talk) + 4), "expr": expr_b})
    return {"figs": figs, "acts": acts, "subject": f"two:{id_a},{id_b}", "shot": "two_shot"}


def door_kick_open(
    door_at: list[float],
    actor_pos: list[float],
    *,
    kick_at: int = 6,
    open_at: int = 8,
    close_at: int | None = None,
    hinge: str = "-x",
    opens: str = "+z",
    look_to: list[float] | None = None,
) -> dict:
    """Animated doorway kick + swing (`raw['doors']` + `kick` + `reach`), banning empty-grass door kicks."""
    dx, dy, dz = int(math.floor(door_at[0])), int(math.floor(door_at[1])), int(math.floor(door_at[2]))
    target = [dx + 0.5, dy + 1.0, dz + 0.5]
    door_keys = [[0, 0], [max(1, int(open_at)), 1]]
    if close_at is not None and int(close_at) > int(open_at):
        door_keys.append([int(close_at), 0])
    acts = [
        {"kind": "kick", "f": max(0, int(kick_at)), "len": 8, "target": target},
        {"kind": "reach", "f": max(0, int(open_at) - 2), "len": 12, "target": target},
    ]
    return {
        "door": {"at": [dx, dy, dz], "hinge": hinge, "opens": opens, "open": door_keys},
        "acts": acts,
        "facing": face_yaw(actor_pos, look_to or target),
    }


def prop_on_table(
    prop_id: str,
    item: str,
    table_top: list[float],
    *,
    actor_id: str | None = None,
    actor_pos: list[float] | None = None,
    f: int = 8,
    scale: float = 0.85,
) -> dict:
    """Place a visible concrete prop (bread/bundle/book/poppy/cod/lantern) onto a table/porch with animated reach."""
    tp = _pt3(table_top)
    props = [{"id": str(prop_id), "item": str(item), "at": tp, "scale": float(scale)}]
    items = [{"item": str(item), "from": [tp[0], round(tp[1] + 0.35, 3), tp[2]], "land": tp, "f": int(f), "toss": 3}]
    acts: dict[str, list[dict]] = {}
    if actor_id:
        ap = _pt3(actor_pos or [tp[0] - 0.8, 0.0, tp[2] + 0.6])
        acts[str(actor_id)] = [
            {"kind": "reach", "f": max(0, int(f) - 4), "len": 12, "target": tp},
            {"kind": "point", "f": int(f) + 8, "len": 14, "target": tp},
        ]
    return {"props": props, "items": items, "acts": acts}


def flashback_distinct_kid(
    kid_id: str,
    walk_points: list[list[float]],
    *,
    speed: float = 0.075,
    look_at=None,
    act_kind: str = "lookHands",
) -> dict:
    """Stage a visually distinct kid character for 'the last kid / another kid' flashbacks (never reuse hero!)."""
    pts = [_pt3(p) for p in walk_points]
    fig = walk_path(pts, start=0, speed=speed, look=look_at)
    acts = {
        str(kid_id): [
            {"kind": str(act_kind), "f": 6, "len": 22},
            {"kind": "expr", "f": 10, "expr": "worried"},
        ]
    }
    return {"figs": {str(kid_id): fig}, "acts": acts}


def town_torch_rescue(
    savior_id: str,
    savior_walk: list[list[float]],
    *,
    item: str = "redstone_torch",
    target_pos: list[float] | None = None,
    f_reach: int = 10,
) -> dict:
    """Stage a glowing torch/lantern handheld rescue beat (`heldBy` + `reach` + visible prop)."""
    pts = [_pt3(p) for p in savior_walk]
    tgt = _pt3(target_pos or pts[-1])
    prop_id = f"{item.replace('_', '-')}-{savior_id}"
    fig = run_path(pts, start=0, speed=0.115, look=tgt)
    acts = {
        str(savior_id): [
            {"kind": "reach", "f": int(f_reach), "len": 22, "target": tgt},
            {"kind": "expr", "f": max(0, int(f_reach) - 2), "expr": "determined"},
        ]
    }
    props = [{"id": prop_id, "item": str(item), "heldBy": str(savior_id)}]
    return {"figs": {str(savior_id): fig}, "acts": acts, "props": props}
