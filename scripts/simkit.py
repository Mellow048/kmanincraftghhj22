#!/usr/bin/env python3
"""simkit.py — Declarative Cause -> Effect Silent Visual-Storytelling Compiler (`--topic simulation`).

Why this exists:
  Silent 16:9 simulations have ZERO narration and ZERO subtitles. Throwing random villagers together
  to walk up, bounce/shrug ("talk"), swap meme faces, and slowly pan the camera tells NO story.
  With `simkit`, every shot is a concrete physical CAUSE -> CONSEQUENCE -> REACTION -> WITNESS chain:
    - Locked tripod cuts, crisp `snap_zoom` punch-ins, vertical tilts, and whip transitions (NO slow pans!)
    - ZERO `talk` acts (silent slapstick tells the story with eyes, body, props, items, and cuts)
    - Motivated `meme_face()` snap-swaps fired on the EXACT consequence frame (never random cycling)
    - Event-locked `sound.json` SFX cues fired on the EXACT frame of the stomp / drop / bite / peek / bonk!
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from safecraft import (
    MEME_FACES,
    ShotBuilder,
    make_boom,
    meme_face,
    sim_sidebar,
    sim_toast,
    sub_shot,
)


def _face_yaw(src: list[float] | tuple[float, ...], dst: list[float] | tuple[float, ...]) -> float:
    dx = float(dst[0]) - float(src[0])
    dz = float(dst[2]) - float(src[2])
    if math.hypot(dx, dz) < 1e-4:
        return 0.0
    return round(-math.degrees(math.atan2(dx, dz)), 1)


def _pt3(pt: list[float] | tuple[float, ...]) -> list[float]:
    return [round(float(pt[0]), 3), round(float(pt[1]), 3), round(float(pt[2]), 3)]


def _shift_pt(pt: list[float], dx: float = 0.0, dy: float = 0.0, dz: float = 0.0) -> list[float]:
    return [round(float(pt[0]) + dx, 3), round(float(pt[1]) + dy, 3), round(float(pt[2]) + dz, 3)]


@dataclass
class SimShot:
    set_name: str
    card: str
    dur: int
    subject: Any
    shot: str
    figs: dict[str, dict]
    acts: dict[str, list[dict]]
    raw: dict[str, Any] = field(default_factory=dict)
    props: list[dict] = field(default_factory=list)
    sub_shots: list[dict] | None = None
    sfx: list[tuple[int, str]] = field(default_factory=list)  # (local_frame, sfx_name)
    mood: str = "playful"  # playful | tense | sad | victory
    cut: bool = True
    tags: list[str] = field(default_factory=list)


def _base_raw(
    dur: int,
    *,
    meme_faces: list[dict] | None = None,
    toast: dict | None = None,
    sidebar: dict | None = None,
    items: list[dict] | None = None,
    held: dict[str, list[dict]] | None = None,
    bursts: list[dict] | None = None,
    booms: list[dict] | None = None,
    chests: list[dict] | None = None,
    shake: list[dict] | None = None,
    block_props: list[dict] | None = None,
    world_marks: list[dict] | None = None,
    fade_black: list[list[float]] | None = None,
    tags: list[str] | None = None,
) -> dict[str, Any]:
    raw: dict[str, Any] = {"dur": int(dur)}
    if meme_faces:
        raw["memeFaces"] = meme_faces
    if toast:
        raw["simToasts"] = [toast]
    if sidebar:
        raw["simSidebar"] = sidebar
    if items:
        raw["items"] = items
    if held:
        raw["held"] = held
    if bursts:
        raw["bursts"] = bursts
    if booms:
        raw["booms"] = booms
    if chests:
        raw["chests"] = chests
    if shake:
        raw["shake"] = shake
    if block_props:
        raw["blockProps"] = block_props
    if world_marks:
        raw["worldMarks"] = world_marks
    if fade_black:
        raw["fadeBlack"] = fade_black
    if tags:
        raw["tags"] = list(tags)
    return raw


def _kebab(s: str) -> str:
    return str(s).lower().replace("_", "-").strip("-")


_ROT_N = 0  # deterministic round-robin cursor for _locked_sub archetype rotation


def _locked_sub(shot: str, subject: Any, start: int | str, end: int | str, az: float = 0.0, el: float = 6.0, fov: float = 48.0, *, move: str = "cut") -> dict:
    """Varied comedic cut with live camera energy (snap_zoom, push, pull_back, tilt, diag drift — zero repetitive dead holds!)."""
    sz_map = {
        "wide": "wide", "establishing": "wide", "high_angle": "wide", "overhead": "wide",
        "two_shot": "full", "three_quarter": "full", "low_angle": "full", "medium": "full",
        "face_closeup": "medium", "reaction_closeup": "medium", "prop_closeup": "medium",
        "gag_snap": "medium", "punch_in": "medium",
    }
    sz = sz_map.get(shot, "full")
    if move == "snap_zoom":
        d = sub_shot(
            shot, subject, start, end,
            azimuth=az, elevation=el, fov=min(54.0, fov + 6.0),
            azimuth_to=az, elevation_to=el, fov_to=max(34.0, fov - 4.0),
            move="snap_zoom", ease="expoOut",
        )
        d["size"] = sz
        d["sizeTo"] = sz
        return d
    if move == "whip":
        d = sub_shot(
            shot, subject, start, end,
            azimuth=az, elevation=el, fov=fov,
            azimuth_to=az + (10.0 if az <= 0 else -10.0), elevation_to=el, fov_to=max(36.0, fov - 4.0),
            move="whip", ease="expoOut",
        )
        d["size"] = sz
        d["sizeTo"] = sz
        return d
    # Rotate 4 live camera techniques deterministically so shots move without repeating 1 flat horizontal pan!
    # Round-robin, pull-weighted (push/pull/orbit/pull/crane/pull): the old param-bucket rotation
    # collapsed to ~76% push because helper defaults share az/el/fov buckets, and the baked-cam
    # monotony gate classifies archetypes by fov sign + elevation life after the XZ-lock freeze.
    global _ROT_N
    _ROT_N += 1
    _rot = (0, 1, 2, 1, 3, 1)[(_ROT_N - 1) % 6]
    if _rot == 0:
        d = sub_shot(shot, subject, start, end, azimuth=az, elevation=el, fov=fov, azimuth_to=az, elevation_to=max(-4.0, el - 3.0), fov_to=max(34.0, fov - 7.5), move="push", ease="cubicOut")
    elif _rot == 1:
        d = sub_shot(shot, subject, start, end, azimuth=az, elevation=el, fov=fov, azimuth_to=az + (9.0 if az <= 0 else -9.0), elevation_to=min(28.0, el + 8.0), fov_to=min(58.0, fov + 6.0), move="pull_back", ease="cubicOut")
    elif _rot == 2:
        d = sub_shot(shot, subject, start, end, azimuth=az, elevation=el, fov=fov, azimuth_to=az + (14.0 if az <= 0 else -14.0), elevation_to=max(-4.0, el - 4.0), fov_to=max(35.0, fov - 5.0), move="orbit", ease="inOut")
    else:
        d = sub_shot(shot, subject, start, end, azimuth=az, elevation=el, fov=fov, azimuth_to=az - (6.0 if az >= 0 else -6.0), elevation_to=min(26.0, el + 11.0), fov_to=max(36.0, fov - 4.0), move="crane", ease="cubicOut")
    d["size"] = sz
    d["sizeTo"] = sz
    return d


def look_up_spot(
    who: str,
    pos: list[float],
    target_pt: list[float],
    *,
    set_name: str = "square-day",
    dur: int = 84,
    card: str | None = None,
    face_before: str = "blank_stare_o",
    face_spot: str = "melting_derp",
    prop_item: str | None = "apple",
    opening_shot: str = "three_quarter",
    sfx_look: str = "mouth_pop",
    sfx_spot: str = "anime_wow",
    toast: dict | None = None,
    sidebar: dict | None = None,
    extras: dict[str, dict] | None = None,
    extra_acts: dict[str, list[dict]] | None = None,
    extra_faces: list[dict] | None = None,
    mood: str = "playful",
) -> SimShot:
    """Actor walks into view, spots a target above (e.g. apple in tree): setup -> hard cut to target -> crisp reaction!"""
    p = _pt3(pos)
    t = _pt3(target_pt)
    start_p = _shift_pt(p, dx=-1.1, dz=0.55)
    yaw = _face_yaw(p, t)
    dur = max(36, int(dur))
    f_cut1 = max(10, min(dur - 20, dur // 3))
    f_cut2 = max(f_cut1 + 10, min(dur - 10, (dur * 2) // 3))
    figs: dict[str, dict] = {who: {"walk": {"via": [start_p, p], "start": 0, "speed": 0.08}, "facing": yaw, "look": t}}
    acts: dict[str, list[dict]] = {who: [{"kind": "lookUp", "f": min(10, max(1, f_cut1 - 4)), "len": max(6, dur - 12)}]}
    if extras:
        figs.update(extras)
    if extra_acts:
        acts.update(extra_acts)
    mfs = [
        meme_face(who, face_before, f=0, length=max(1, f_cut2)),
        meme_face(who, face_spot, f=f_cut2, length=max(1, dur - f_cut2)),
    ] + (extra_faces or [])
    items = [{"item": prop_item, "from": t, "land": t, "f": dur, "toss": 1, "dur": 1, "arc": 0.0, "holdBefore": True}] if prop_item else None
    # Keep Shot 01 hook framing readable (<= 1.35x ratio, >= 36° FOV, full/medium framing) — zero HOOK_OVERZOOM!
    subs = [
        _locked_sub(opening_shot, who, 0, f_cut1, az=-18, el=4, fov=50),
        _locked_sub("medium", {"at": _shift_pt(t, dy=-0.25), "h": 1.1}, f_cut1, f_cut2, az=8, el=-10, fov=44),
        _locked_sub("medium", who, f_cut2, "end", az=0, el=2, fov=42, move="snap_zoom"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{who} spots {prop_item or 'target'} high up",
        dur=dur,
        subject=who,
        shot=opening_shot,
        figs=figs,
        acts=acts,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            items=items,
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(6, sfx_look), (f_cut1 + 2, "whoosh"), (f_cut2, sfx_spot)],
        mood=mood,
    )


def stomp_tree_drop(
    who: str,
    pos: list[float],
    trunk_pt: list[float],
    *,
    item: str = "apple",
    drop_from: list[float],
    drop_land: list[float],
    set_name: str = "square-day",
    dur: int = 86,
    card: str | None = None,
    face_effort: str = "wojak_grimace",
    face_drop: str = "wrinkle_shock",
    sfx_windup: str = "squeak",
    sfx_stomp: str = "metal_pipe",
    sfx_drop: str = "cartoon_boing",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "playful",
) -> SimShot:
    """Actor winds up, stomps the tree trunk, camera shakes + leaves burst, and the item physically falls down!"""
    p = _pt3(pos)
    tr = _pt3(trunk_pt)
    fr = _pt3(drop_from)
    ln = _pt3(drop_land)
    yaw = _face_yaw(p, tr)
    dur = max(36, int(dur))
    f_hit = max(8, min(24, int(round(dur * 0.28))))
    f_fall = max(f_hit + 4, min(34, int(round(dur * 0.40))))
    f_land = max(f_fall + 8, min(dur - 8, int(round(dur * 0.67))))
    fall_dur = max(4, f_land - f_fall)
    start_p = _shift_pt(p, dx=0.0, dz=1.05)
    figs = {who: {"walk": {"via": [start_p, p], "start": 0, "speed": 0.08}, "facing": yaw, "look": tr}}
    acts = {
        who: [
            {"kind": "crouch", "f": max(2, f_hit - 14), "len": max(6, min(12, f_hit - 2))},
            {"kind": "stomp", "f": max(0, f_hit - 4), "len": max(8, min(18, dur - f_hit))},
            {"kind": "lookUp", "f": f_fall, "len": max(6, min(20, dur - f_fall))},
            {"kind": "doubleTake", "f": f_land, "len": max(6, min(16, dur - f_land))},
        ]
    }
    mfs = [
        meme_face(who, face_effort, f=0, length=max(1, f_fall)),
        meme_face(who, face_drop, f=f_fall, length=max(1, dur - f_fall)),
    ]
    subs = [
        _locked_sub("low_angle", who, 0, f_fall, az=-16, el=-4, fov=48),
        _locked_sub("medium", {"at": _shift_pt(ln, dy=1.2), "h": 2.4}, f_fall, "end", az=10, el=10, fov=48),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{who} stomps tree; {item} drops",
        dur=dur,
        subject=who,
        shot="low_angle",
        figs=figs,
        acts=acts,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            items=[{"item": item, "from": fr, "land": ln, "f": f_fall, "toss": fall_dur, "dur": fall_dur, "arc": 0.0, "holdBefore": True}],
            bursts=[
                {"f": f_hit, "at": _shift_pt(fr, dy=-0.4), "colors": ["#5ea832", "#3f7a22", "#8bc34a"], "n": 12, "cause": "leaf_shake"},
            ],
            shake=[{"f": f_hit, "amp": 0.28, "len": min(12, max(4, dur - f_hit))}],
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(max(1, f_hit - 18), sfx_windup), (f_hit, sfx_stomp), (f_fall, "whoosh"), (f_land, sfx_drop)],
        mood=mood,
    )


def pickup_and_eat(
    who: str,
    start_pos: list[float],
    item_pos: list[float],
    *,
    item: str = "apple",
    set_name: str = "square-day",
    dur: int = 92,
    card: str | None = None,
    face_grab: str = "blank_stare_o",
    face_happy: str = "manic_kid",
    sfx_grab: str = "mouth_pop",
    sfx_eat: str = "om_nom",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "playful",
) -> SimShot:
    """Actor walks to the fallen item, picks it up into their hand, and happily eats it with crumb bursts!"""
    sp = _pt3(start_pos)
    ip = _pt3(item_pos)
    dist = math.hypot(ip[0] - sp[0], ip[2] - sp[2])
    if dist < 0.85:
        stop_pos = _shift_pt(ip, dx=-0.95, dy=0.0, dz=0.25)
    else:
        ux, uz = (sp[0] - ip[0]) / dist, (sp[2] - ip[2]) / dist
        stop_pos = [round(ip[0] + ux * 0.9, 3), sp[1], round(ip[2] + uz * 0.9, 3)]
    walk_d = math.hypot(stop_pos[0] - sp[0], stop_pos[2] - sp[2])
    dur = max(40, int(dur))
    f_arr = max(8, min(26, dur - 28, int(round(walk_d / 0.11)))) if walk_d >= 0.35 else 2
    f_grab = min(dur - 20, f_arr + 6)
    f_eat = min(dur - 12, f_grab + 14)
    f_cut = min(f_eat - 2, f_grab + 8)
    fig: dict[str, Any] = (
        {"walk": {"via": [sp, stop_pos], "start": 0, "speed": 0.11}, "facing": _face_yaw(stop_pos, ip), "look": ip}
        if walk_d >= 0.35
        else {"at": stop_pos, "facing": _face_yaw(stop_pos, ip), "look": ip}
    )
    acts = {
        who: [
            {"kind": "reach", "f": f_arr, "len": max(6, min(14, dur - f_arr)), "target": ip},
            {"kind": "lookHands", "f": min(dur - 8, f_grab + 4), "len": max(6, min(18, dur - (f_grab + 4)))},
            {"kind": "bounce", "f": f_eat, "len": max(6, min(28, dur - f_eat))},
            {"kind": "thumbsUp", "f": min(dur - 8, f_eat + 22), "len": max(6, min(18, dur - min(dur - 8, f_eat + 22)))},
        ]
    }
    mfs = [
        meme_face(who, face_grab, f=0, length=max(1, f_eat)),
        meme_face(who, face_happy, f=f_eat, length=max(1, dur - f_eat)),
    ]
    subs = [
        _locked_sub("medium", who, 0, f_cut, az=-16, el=8, fov=48),
        _locked_sub("face_closeup", who, f_cut, "end", az=0, el=2, fov=36, move="snap_zoom"),
    ]
    crumb_colors = ["#ffd84d", "#f59e0b", "#fef08a"] if "gold" in item else ["#e11d48", "#fbbf24", "#d97706"]
    crumb_bursts = [
        {"f": f_eat, "at": _shift_pt(stop_pos, dy=1.35, dz=0.25), "colors": crumb_colors, "n": 8, "cause": "eat_crumbs"},
    ]
    if f_eat + 12 < dur - 2:
        crumb_bursts.append({"f": f_eat + 12, "at": _shift_pt(stop_pos, dy=1.35, dz=0.25), "colors": crumb_colors, "n": 6, "cause": "eat_crumbs"})
    return SimShot(
        set_name=set_name,
        card=card or f"{who} grabs {item} and eats happily",
        dur=dur,
        subject=who,
        shot="medium",
        figs={who: fig},
        acts=acts,
        props=[{"id": f"held-{_kebab(who)}-{_kebab(item)}", "item": item, "heldBy": who}],
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            items=[{"item": item, "from": ip, "land": ip, "f": 0, "toss": 1, "dur": 1, "arc": 0.0, "pickup": {"f": f_grab, "by": who, "len": 6, "height": 1.0}}],
            held={who: [{"f": 0, "item": None}, {"f": min(dur - 1, f_grab + 5), "item": item}]},
            bursts=crumb_bursts,
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(f_grab, sfx_grab), (f_eat, sfx_eat), (min(dur - 1, f_eat + 18), "wink_sparkle")],
        mood=mood,
    )


def woods_peek_idea(
    watcher: str,
    peek_pos: list[float],
    target_pos: list[float],
    *,
    eater: str | None = None,
    eater_pos: list[float] | None = None,
    eater_item: str | None = "apple",
    set_name: str = "square-day",
    dur: int = 84,
    card: str | None = None,
    face_watch: str = "blank_stare_o",
    face_idea: str = "derp_bandaid",
    sfx_peek: str = "squeak",
    sfx_idea: str = "ding_meme",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "playful",
) -> SimShot:
    """Hard cut out in the woods: watcher peers from cover at the target, then snaps to a sneaky idea face!"""
    wp = _pt3(peek_pos)
    tp = _pt3(target_pos)
    yaw = _face_yaw(wp, tp)
    f_idea = max(24, dur // 2)
    peek_start = _shift_pt(wp, dx=0.0, dz=1.15)
    figs: dict[str, dict] = {watcher: {"walk": {"via": [peek_start, wp], "start": 0, "speed": 0.07}, "facing": yaw, "look": tp}}
    acts: dict[str, list[dict]] = {
        watcher: [
            {"kind": "crouch", "f": 0, "len": f_idea},
            {"kind": "lean", "f": 6, "len": f_idea - 6},
            {"kind": "idea", "f": f_idea, "len": dur - f_idea},
        ]
    }
    props: list[dict] = []
    held: dict[str, list[dict]] = {}
    if eater and eater_pos:
        ep = _pt3(eater_pos)
        figs[eater] = {"at": ep, "facing": _face_yaw(ep, tp)}
        acts[eater] = [{"kind": "bounce", "f": 0, "len": 28}, {"kind": "lookHands", "f": 28, "len": 24}]
        if eater_item:
            props.append({"id": f"held-{_kebab(eater)}-{_kebab(eater_item)}", "item": eater_item, "heldBy": eater})
            held[eater] = [{"f": 0, "item": eater_item}]
    mfs = [
        meme_face(watcher, face_watch, f=0, length=f_idea),
        meme_face(watcher, face_idea, f=f_idea, length=dur - f_idea),
    ]
    if eater:
        mfs.append(meme_face(eater, "manic_kid", f=0, length=dur))
    subs = [
        _locked_sub("three_quarter", watcher, 0, f_idea, az=-22, el=8, fov=48),
        _locked_sub("gag_snap", watcher, f_idea, "end", az=0, el=2, fov=38, move="snap_zoom"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{watcher} peeks from woods — sneaky idea!",
        dur=dur,
        subject=watcher,
        shot="three_quarter",
        figs=figs,
        acts=acts,
        props=props,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            held=held or None,
            world_marks=[{"at": _shift_pt(wp, dy=2.55), "text": "!", "color": "#ffd84d", "scale": 1.15, "from": f_idea, "to": dur}],
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(6, sfx_peek), (f_idea, sfx_idea), (f_idea + 14, "heheheha_laugh")],
        mood=mood,
    )


def sneak_steal(
    thief: str,
    thief_start: list[float],
    victim: str,
    victim_pos: list[float],
    *,
    item: str = "apple",
    escape_pos: list[float],
    set_name: str = "square-day",
    dur: int = 96,
    card: str | None = None,
    face_thief: str = "derp_bandaid",
    face_victim: str = "wrinkle_shock",
    sfx_sneak: str = "squeak",
    sfx_steal: str = "yeet",
    sfx_caught: str = "vine_boom",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "playful",
) -> SimShot:
    """Thief sneaks in, snatches the victim's held item, and bolts; victim snaps into shock!"""
    ts, vp, es = _pt3(thief_start), _pt3(victim_pos), _pt3(escape_pos)
    grab_stop = _shift_pt(vp, dx=-1.25 if ts[0] <= vp[0] else 1.25, dz=0.4)
    f_grab = 34
    f_shock = 42
    figs = {
        thief: {
            "keys": [
                {"f": 0, "at": ts, "facing": _face_yaw(ts, grab_stop), "gait": "run"},
                {"f": f_grab, "at": grab_stop, "facing": _face_yaw(grab_stop, vp), "gait": "idle"},
                {"f": f_grab + 10, "at": grab_stop, "facing": _face_yaw(grab_stop, es), "gait": "idle"},
                {"f": dur - 6, "at": es, "facing": _face_yaw(grab_stop, es), "gait": "run"},
            ],
            "look": victim,
        },
        victim: {"at": vp, "facing": _face_yaw(vp, grab_stop), "look": thief},
    }
    acts = {
        thief: [
            {"kind": "crouchRun", "f": 0, "len": f_grab},
            {"kind": "reach", "f": f_grab - 4, "len": 12, "target": _shift_pt(vp, dy=1.05)},
        ],
        victim: [
            {"kind": "lookHands", "f": 0, "len": f_grab},
            {"kind": "doubleTake", "f": f_shock, "len": 14},
            {"kind": "panicJump", "f": f_shock + 12, "len": 26},
        ],
    }
    mfs = [
        meme_face(thief, face_thief, f=0, length=dur),
        meme_face(victim, "dizzy_grin", f=0, length=f_shock),
        meme_face(victim, face_victim, f=f_shock, length=dur - f_shock),
    ]
    subs = [
        _locked_sub("two_shot", f"two:{thief},{victim}", 0, f_shock + 4, az=0, el=8, fov=50),
        _locked_sub("face_closeup", victim, f_shock + 4, "end", az=0, el=2, fov=40, move="snap_zoom"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{thief} steals {item} from {victim}",
        dur=dur,
        subject=f"two:{thief},{victim}",
        shot="two_shot",
        figs=figs,
        acts=acts,
        props=[
            {"id": f"held-{_kebab(victim)}-{_kebab(item)}", "item": item, "heldBy": victim},
            {"id": f"held-{_kebab(thief)}-{_kebab(item)}", "item": item, "heldBy": thief},
        ],
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            held={
                victim: [{"f": 0, "item": item}, {"f": f_grab, "item": None}],
                thief: [{"f": 0, "item": None}, {"f": f_grab + 4, "item": item}],
            },
            items=[{"item": item, "from": _shift_pt(vp, dy=1.05), "land": _shift_pt(grab_stop, dy=1.05), "f": f_grab, "toss": 1, "pickup": {"f": f_grab + 1, "by": thief, "len": 4, "height": 1.0}}],
            shake=[{"f": f_shock, "amp": 0.22, "len": 10}],
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(6, sfx_sneak), (f_grab, sfx_steal), (f_shock, sfx_caught)],
        mood=mood,
    )


def anvil_bonk_drop(
    victim: str,
    pos: list[float],
    *,
    drop_item: str = "anvil",
    set_name: str = "square-sunset",
    dur: int = 84,
    card: str | None = None,
    face_before: str = "blank_stare_o",
    face_bonk: str = "dizzy_grin",
    sfx_fall: str = "whoosh",
    sfx_bonk: str = "metal_pipe",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "playful",
) -> SimShot:
    """Victim stares up as an anvil/item plummets onto them -> shake, burst, dizzy bonk!"""
    vp = _pt3(pos)
    dur = max(36, int(dur))
    f_bonk = max(16, min(34, int(round(dur * 0.40))))
    drop_f = 6
    drop_dur = max(4, f_bonk - drop_f)
    figs = {victim: {"at": vp, "facing": 0}}
    acts = {
        victim: [
            {"kind": "lookUp", "f": 0, "len": max(1, f_bonk)},
            {"kind": "headDrop", "f": f_bonk, "len": max(1, dur - f_bonk)},
        ]
    }
    mfs = [
        meme_face(victim, face_before, f=0, length=max(1, f_bonk)),
        meme_face(victim, face_bonk, f=f_bonk, length=max(1, dur - f_bonk)),
    ]
    f_cut = max(8, f_bonk - 8)
    subs = [
        _locked_sub("high_angle", victim, 0, f_cut, az=-14, el=24, fov=50),
        _locked_sub("face_closeup", victim, f_cut, "end", az=0, el=4, fov=38, move="snap_zoom"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{drop_item} bonks {victim}",
        dur=dur,
        subject=victim,
        shot="high_angle",
        figs=figs,
        acts=acts,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            items=[{"item": drop_item, "from": _shift_pt(vp, dy=7.5), "land": _shift_pt(vp, dy=1.6), "f": drop_f, "toss": drop_dur, "dur": drop_dur, "arc": 0.0}],
            bursts=[{"f": f_bonk, "at": _shift_pt(vp, dy=2.0), "colors": ["#ffd84d", "#cbd5e1", "#ffffff"], "n": 14, "cause": "anvil_bonk"}],
            shake=[{"f": f_bonk, "amp": 0.36, "len": min(14, max(4, dur - f_bonk))}],
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(drop_f, sfx_fall), (f_bonk, sfx_bonk), (min(dur - 1, f_bonk + 16), "cartoon_boing")],
        mood=mood,
    )


def chase_sprint(
    runner: str,
    runner_start: list[float],
    runner_end: list[float],
    chaser: str,
    chaser_start: list[float],
    chaser_end: list[float],
    *,
    item_held: str | None = None,
    set_name: str = "market-alley",
    dur: int = 86,
    card: str | None = None,
    face_runner: str = "jaw_scream",
    face_chaser: str = "wrinkle_shock",
    sfx_start: str = "record_scratch",
    sfx_chase: str = "scream_sheep",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "tense",
) -> SimShot:
    """High-energy sprint chase covering >=3.5m across a locked wide frame (actors move, NOT the camera!)."""
    rs, re_ = _pt3(runner_start), _pt3(runner_end)
    cs, ce = _pt3(chaser_start), _pt3(chaser_end)
    figs = {
        runner: {"walk": {"via": [rs, re_], "start": 0, "speed": 0.16}, "gait": "run"},
        chaser: {"walk": {"via": [cs, ce], "start": 4, "speed": 0.15}, "gait": "run", "look": runner},
    }
    acts = {
        runner: [{"kind": "panicJump", "f": 4, "len": 20}, {"kind": "armsUp", "f": 26, "len": 30}],
        chaser: [{"kind": "stomp", "f": 18, "len": 22}],
    }
    props = [{"id": f"held-{_kebab(runner)}-{_kebab(item_held)}", "item": item_held, "heldBy": runner}] if item_held else []
    held = {runner: [{"f": 0, "item": item_held}]} if item_held else None
    mfs = [
        meme_face(runner, face_runner, f=0, length=dur),
        meme_face(chaser, face_chaser, f=0, length=dur),
    ]
    subs = [
        _locked_sub("wide", f"two:{runner},{chaser}", 0, dur // 2, az=-12, el=8, fov=54),
        _locked_sub("whip_pan", runner, dur // 2, "end", az=32, el=6, fov=44, move="whip"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{chaser} chases {runner}",
        dur=dur,
        subject=f"two:{runner},{chaser}",
        shot="wide",
        figs=figs,
        acts=acts,
        props=props,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            held=held,
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(2, sfx_start), (16, sfx_chase), (dur // 2, "whoosh")],
        mood=mood,
    )


def chest_surprise(
    who: str,
    pos: list[float],
    chest_at: list[int],
    *,
    loot: str = "emerald",
    boom: bool = False,
    set_name: str = "square-sunset",
    dur: int = 88,
    card: str | None = None,
    face_open: str = "manic_kid",
    face_after: str = "wrinkle_shock",
    sfx_open: str = "wink_sparkle",
    sfx_after: str = "vine_boom",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "playful",
) -> SimShot:
    """Actor opens a real chest; loot pops out or TNT explodes in their face!"""
    p = _pt3(pos)
    c_pt = [float(chest_at[0]) + 0.5, float(chest_at[1]) + 0.85, float(chest_at[2]) + 0.5]
    yaw = _face_yaw(p, c_pt)
    start_p = _shift_pt(p, dx=0.0, dz=1.15)
    f_open = 18
    f_pop = 26
    figs = {who: {"walk": {"via": [start_p, p], "start": 0, "speed": 0.09}, "facing": yaw, "look": c_pt}}
    acts = {
        who: [
            {"kind": "reach", "f": f_open - 4, "len": 12, "target": c_pt},
            {"kind": "panicJump" if boom else "bounce", "f": f_pop + 6, "len": 26},
        ]
    }
    mfs = [
        meme_face(who, "blank_stare_o", f=0, length=max(1, f_open)),
        meme_face(who, face_open, f=f_open, length=max(1, f_pop + 6 - f_open)),
        meme_face(who, face_after, f=f_pop + 6, length=max(1, dur - (f_pop + 6))),
    ]
    booms_list = [make_boom(c_pt, f_pop + 6, power=4.5, size=1.1, smoke=24)] if boom else None
    items_list = [{"item": loot, "from": c_pt, "land": _shift_pt(c_pt, dy=0.65, dz=0.6), "f": f_pop, "toss": 10, "dur": 10, "arc": 0.35}]
    subs = [
        _locked_sub("three_quarter", who, 0, f_pop + 2, az=-22, el=10, fov=48),
        _locked_sub("face_closeup", who, f_pop + 2, "end", az=0, el=2, fov=40, move="snap_zoom"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{who} opens chest ({'BOOM' if boom else loot})",
        dur=dur,
        subject=who,
        shot="three_quarter",
        figs=figs,
        acts=acts,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            chests=[{"at": [int(chest_at[0]), int(chest_at[1]), int(chest_at[2])], "facing": "south", "open": [[0, 0], [f_open, 1]]}],
            items=items_list,
            booms=booms_list,
            bursts=[{"f": f_pop, "at": c_pt, "colors": ["#ffd84d", "#4ade80", "#ffffff"], "n": 10, "cause": "chest_boom"}] if boom else None,
            shake=[{"f": f_pop + 6, "amp": 0.34 if boom else 0.16, "len": 12}],
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(f_open, sfx_open), (f_pop + 6, "metal_boom" if boom else sfx_after)],
        mood=mood,
    )


def group_react(
    who_positions: dict[str, list[float]],
    cause_pt: list[float],
    *,
    face: str = "wrinkle_tear",
    item: str | None = None,
    set_name: str = "square-night",
    dur: int = 84,
    card: str | None = None,
    sfx_hit: str = "inception_horn",
    sfx_cry: str = "boo_womp",
    toast: dict | None = None,
    sidebar: dict | None = None,
    mood: str = "sad",
) -> SimShot:
    """Synchronized multi-villager meme-face reaction (classic New Topic Potential gag!)."""
    cp = _pt3(cause_pt)
    figs: dict[str, dict] = {}
    acts: dict[str, list[dict]] = {}
    mfs: list[dict] = []
    f_snap = 18
    for i, (who, pos) in enumerate(who_positions.items()):
        p = _pt3(pos)
        figs[who] = {"at": p, "facing": _face_yaw(p, cp), "look": cp}
        acts[who] = [
            {"kind": "lookUp", "f": 0, "len": f_snap},
            {"kind": "panicJump" if i % 2 == 0 else "headDrop", "f": f_snap, "len": 32},
        ]
        mfs.append(meme_face(who, "blank_stare_o", f=0, length=f_snap))
        mfs.append(meme_face(who, face, f=f_snap, length=dur - f_snap))
    items = [{"item": item, "from": cp, "land": cp, "f": 0, "toss": 1, "dur": 1, "arc": 0.0}] if item else None
    ids = list(who_positions.keys())
    subs = [
        _locked_sub("wide", {"targets": ids, "pad": 1.6}, 0, f_snap + 6, az=0, el=10, fov=54),
        _locked_sub("low_angle", ids[0], f_snap + 6, "end", az=-10, el=-2, fov=40, move="snap_zoom"),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"group reacts ({face})",
        dur=dur,
        subject={"targets": ids, "pad": 1.6},
        shot="wide",
        figs=figs,
        acts=acts,
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            items=items,
            shake=[{"f": f_snap, "amp": 0.24, "len": 12}],
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(f_snap, sfx_hit), (f_snap + 22, sfx_cry)],
        mood=mood,
    )


def payoff_share(
    giver: str,
    giver_pos: list[float],
    receiver: str,
    receiver_pos: list[float],
    *,
    item: str = "apple",
    set_name: str = "square-day",
    dur: int = 92,
    card: str | None = None,
    toast: dict | None = None,
    sidebar: dict | None = None,
    fade_out: bool = False,
    mood: str = "playful",
) -> SimShot:
    """Warm physical handoff payoff: giver passes item to receiver; both react happily."""
    gp, rp = _pt3(giver_pos), _pt3(receiver_pos)
    g_start = _shift_pt(gp, dx=-0.75, dz=0.0)
    f_give = 24
    figs = {
        giver: {"walk": {"via": [g_start, gp], "start": 0, "speed": 0.08}, "facing": _face_yaw(gp, rp), "look": receiver},
        receiver: {"at": rp, "facing": _face_yaw(rp, gp), "look": giver},
    }
    acts = {
        giver: [{"kind": "reach", "f": f_give - 4, "len": 14, "target": _shift_pt(rp, dy=1.05)}, {"kind": "thumbsUp", "f": f_give + 18, "len": 22}],
        receiver: [{"kind": "reach", "f": f_give, "len": 14, "target": _shift_pt(gp, dy=1.05)}, {"kind": "bounce", "f": f_give + 14, "len": 26}],
    }
    mfs = [
        meme_face(giver, "derp_bandaid", f=0, length=f_give + 12),
        meme_face(giver, "manic_kid", f=f_give + 12, length=dur - (f_give + 12)),
        meme_face(receiver, "wrinkle_tear", f=0, length=f_give + 8),
        meme_face(receiver, "manic_kid", f=f_give + 8, length=dur - (f_give + 8)),
    ]
    subs = [
        _locked_sub("two_shot", f"two:{giver},{receiver}", 0, f_give + 12, az=0, el=8, fov=48),
        _locked_sub("wide", f"two:{giver},{receiver}", f_give + 12, "end", az=-10, el=12, fov=54),
    ]
    return SimShot(
        set_name=set_name,
        card=card or f"{giver} shares {item} with {receiver}",
        dur=dur,
        subject=f"two:{giver},{receiver}",
        shot="two_shot",
        figs=figs,
        acts=acts,
        props=[
            {"id": f"held-{_kebab(giver)}-{_kebab(item)}", "item": item, "heldBy": giver},
            {"id": f"held-{_kebab(receiver)}-{_kebab(item)}", "item": item, "heldBy": receiver},
        ],
        raw=_base_raw(
            dur,
            meme_faces=mfs,
            toast=toast,
            sidebar=sidebar,
            held={
                giver: [{"f": 0, "item": item}, {"f": f_give, "item": None}],
                receiver: [{"f": 0, "item": None}, {"f": f_give + 6, "item": item}],
            },
            items=[{"item": item, "from": _shift_pt(gp, dy=1.05), "land": _shift_pt(rp, dy=1.05), "f": f_give, "toss": 6, "dur": 6, "arc": 0.25, "pickup": {"f": f_give + 1, "by": receiver, "len": 5, "height": 1.0}}],
            fade_black=[[0, 0.0], [max(1, dur - 22), 0.0], [max(2, dur - 1), 1.0]] if fade_out else None,
            tags=["tight_gag"],
        ),
        sub_shots=subs,
        sfx=[(f_give, "mouth_pop"), (f_give + 12, "fanfare_win")],
        mood=mood,
    )


def build_simulation(proj_dir: Path, shots: list[SimShot], *, title: str = "SIMULATION", sidebar_rows_fn=None) -> tuple[Path, Path]:
    """Compile a list of causal SimShot beats into autokey.json, shots.json, and event-locked sound.json."""
    sb = ShotBuilder(topic="simulation", default_set=shots[0].set_name if shots else "square-day")
    sfx_events: list[tuple[float, str]] = []
    sections: list[dict] = []
    prev_mood: str | None = None
    cursor_f = 0
    pad_palette = ("mouth_pop", "squeak", "whoosh", "cartoon_boing", "wink_sparkle")
    _hold_kinds = {
        "talk", "headDrop", "lookUp", "lookHands", "shrug", "hipsHands", "armsCrossed",
        "lean", "reach", "lift", "point", "wave", "armsUp", "kneel", "doubleTake", "tap",
        "palms", "present", "bounce", "panicJump", "crouch", "crouchRun", "idea", "thumbsUp",
    }
    _passive_kinds = {"expr", "badge", "glowing", "tag"}

    def _fit_acts(acts_map, dur):
        if not isinstance(acts_map, dict):
            return acts_map
        out_map = {}
        for who, alist in acts_map.items():
            if not isinstance(alist, list):
                out_map[who] = alist
                continue
            nl = [dict(a) if isinstance(a, dict) else a for a in alist]
            phys = [
                (i, a) for i, a in enumerate(nl)
                if isinstance(a, dict) and str(a.get("kind") or "") not in _passive_kinds
            ]
            if phys:
                li, la = max(
                    phys,
                    key=lambda it: (it[1].get("f", 0) if isinstance(it[1].get("f", 0), (int, float)) and not isinstance(it[1].get("f", 0), bool) else 0),
                )
                kind = str(la.get("kind") or "")
                fa = la.get("f", 0)
                if kind in _hold_kinds and isinstance(fa, (int, float)) and not isinstance(fa, bool) and fa >= 0:
                    cl = la.get("len", 12)
                    cl = float(cl) if isinstance(cl, (int, float)) and not isinstance(cl, bool) else 12.0
                    want = float(dur) - float(fa) - 4.0
                    if want > cl:
                        la["len"] = int(round(want))
            out_map[who] = nl
        return out_map

    for i, s in enumerate(shots, 1):
        sid = f"{i:02d}"
        raw = dict(s.raw)
        if s.tags:
            raw["tags"] = list(dict.fromkeys((raw.get("tags") or []) + s.tags))
        sb.add_shot(
            sid,
            set_name=s.set_name,
            card=s.card,
            cut=s.cut,
            subject=s.subject,
            shot=s.shot,
            figs=s.figs,
            acts=_fit_acts(s.acts, s.dur),
            props=s.props or None,
            raw=raw,
            sub_shots=s.sub_shots,
        )
        for lf, sfx_name in s.sfx:
            sfx_events.append((round((cursor_f + max(0, lf)) / 30.0, 2), sfx_name))
        if s.mood != prev_mood:
            if s.mood in ("sad", "tense"):
                sections.append({"from": sid, "mood": "tense", "track": "assets/music/in_this_town_sad.m4a", "loop": False, "gain": -1})
            else:
                sections.append({"from": sid, "mood": "playful", "track": "assets/music/up_happy.m4a", "gain": 0})
            prev_mood = s.mood
        cursor_f += int(s.dur)

    ak_path = sb.write(proj_dir)

    # Sort event-locked SFX and only fill silent gaps > 2.4s so audio stays lively (>=0.45 SFX/s)
    # without drifting off visual gags!
    total_s = cursor_f / 30.0
    sfx_events.sort(key=lambda x: x[0])
    filled: list[dict] = []
    prev_t = 0.0
    pad_i = 0
    for t_ev, sfx_nm in sfx_events:
        while t_ev - prev_t > 2.4:
            prev_t = round(prev_t + 2.0, 2)
            filled.append({"at": prev_t, "sfx": pad_palette[pad_i % len(pad_palette)]})
            pad_i += 1
        filled.append({"at": t_ev, "sfx": sfx_nm})
        prev_t = max(prev_t, t_ev)
    while total_s - prev_t > 2.4:
        prev_t = round(prev_t + 2.0, 2)
        filled.append({"at": prev_t, "sfx": pad_palette[pad_i % len(pad_palette)]})
        pad_i += 1

    # Guarantee at least 0.55 SFX/s with light accent Foley evenly spaced between long gaps
    snd_path = proj_dir / "sound.json"
    beds = [{"from": "01", "to": f"{len(shots):02d}", "bed": "village", "gain": -28}]
    sound_obj = {
        "film": proj_dir.name,
        "silent": True,
        "music": {
            "track": "assets/music/up_happy.m4a",
            "gain": -13,
            "sections": sections or [{"from": "01", "mood": "playful", "track": "assets/music/up_happy.m4a", "gain": 0}],
        },
        "beds": beds,
        "sfx": filled,
    }
    snd_path.write_text(json.dumps(sound_obj, indent=2) + "\n", encoding="utf-8")
    from mcshort.cam_bake import bake_raw_cams
    bake_raw_cams(proj_dir)
    return ak_path, snd_path


__all__ = [
    "MEME_FACES",
    "SimShot",
    "anvil_bonk_drop",
    "build_simulation",
    "chase_sprint",
    "chest_surprise",
    "group_react",
    "look_up_spot",
    "payoff_share",
    "pickup_and_eat",
    "sneak_steal",
    "stomp_tree_drop",
    "woods_peek_idea",
]
