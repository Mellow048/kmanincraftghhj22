#!/usr/bin/env python3
"""Write projects/<slug>/sound.json for The Mine: the hand-written sheet, plus footsteps, ladder rungs, knocks and
digs read from the choreography (the dry build's direction.json), so feet and fists follow the animation.

  nice -n 19 python3 -I tools/mk_sound.py        (after localgate.py: it reads that dry build)
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

ROOT = Path("/home/mellbot/.zcode/workspace/9e1259a9-fd85-4ec2-baf8-f9dc45f7d300/repo")
SLUG = "in-this-town-the-mine-takes-people"
P = ROOT / "projects" / SLUG
T = json.loads((P / "audio" / "timing.json").read_text())
CUES = {c["id"]: c for c in T["cues"]}
D = json.loads((ROOT / "public" / "mc-preview" / SLUG / "dry" / "direction.json").read_text())["shots"]
H = {"kid": 1.35, "bro": 1.7, "mom": 1.8, "baker": 1.95, "eld1": 1.95, "eld2": 1.95, "npc1": 1.95, "npc2": 1.95, "z1": 1.95, "z2": 1.95}
bare = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())  # noqa: E731
s30 = lambda f: round(f / 30.0, 4)  # noqa: E731


def at(sid: str, f: float, sfx: str, **kw):
    """a sound at a shot frame (from the animation)"""
    return {"cue": sid, "at": s30(f), "sfx": sfx, **kw}


def word(sid: str, w: str, sfx: str, nth: int = 0, at_s: float = 0.0, **kw):
    """a sound on a spoken word (the sheet names the word, so it moves with the voice)"""
    e = {"cue": sid, "word": w, "sfx": sfx}
    if nth:
        e["nth"] = nth
    if at_s:
        e["at"] = at_s
    e.update(kw)
    return e


def ground(x: float, z: float, sid: str) -> str:
    if "34" <= sid <= "47" or (x >= 15.5 and z <= 3.2 and x <= 21):
        return "step_stone"
    if z < 3.5 and x < 6.5:
        return "step_stone" if -12.5 < x < -6.5 else "step_wood"
    if 3.5 <= z <= 7.5 and -24 <= x <= 24:
        return "step_stone"
    return "step_grass"


def frames_of(keys: list, f: int):
    """position and hidden state of a figure's keys at a frame"""
    prev = keys[0]
    for k in keys:
        if k["f"] > f:
            break
        prev = k
    return prev


def footsteps(sid: str) -> list:
    out = []
    n = round(CUES[sid]["end"] * 30) - round(CUES[sid]["start"] * 30)
    for fid, keys in (D[sid].get("mobs") or {}).items():
        if fid not in H:
            continue
        for i, k in enumerate(keys[:-1]):
            if k.get("gait") not in ("walk", "run", "sneak") or k.get("hidden"):
                continue
            k1 = keys[i + 1]
            dur = k1["f"] - k["f"]
            if dur <= 0 or k1["f"] <= 3 and k["f"] == 0 and k1.get("hidden"):
                continue
            dist = math.hypot(k1["at"][0] - k["at"][0], k1["at"][2] - k["at"][2])
            if dist < 0.3:
                continue
            stride = H[fid] * (0.66 if k["gait"] == "run" else 0.4)
            every = stride / (dist / (dur / 30.0))
            t = k["f"] + 0.5 * every * 30
            hits = 0
            while t <= min(k1["f"], n - 1) and hits < 8:
                u = (t - k["f"]) / dur
                x, z = k["at"][0] + (k1["at"][0] - k["at"][0]) * u, k["at"][2] + (k1["at"][2] - k["at"][2]) * u
                out.append(at(sid, t, ground(x, z, sid), trim=-2 if k["gait"] == "walk" else 0, why=f"{fid}'s feet"))
                hits += 1
                t += every * 30
    return out


def fist_effects(sid: str) -> list:
    out = []
    rock = "34" <= sid <= "47"
    for fid, acts in (D[sid].get("acts") or {}).items():
        keys = (D[sid].get("mobs") or {}).get(fid) or []
        for a in acts:
            if a.get("hidden"):
                continue
            st = frames_of(keys, a["f"]) if keys else {}
            if st.get("hidden"):
                continue
            kind = a["kind"]
            if kind == "knock":
                n, ev = int(a.get("n", 1)), int(a.get("every", 8))
                if n > 1:
                    out.append(at(sid, a["f"], "clank" if rock else "hit", repeat=n, every=s30(ev), trim=-4 if rock else -5, why=f"{fid} knocks on the {'rock' if rock else 'door'}"))
                else:
                    out.append(at(sid, a["f"], "clank" if rock else "hit", trim=-4, why=f"{fid} knocks"))
            elif kind == "punch":
                out.append(at(sid, a["f"] + 0.6 * int(a.get("len", 10)), "hit", trim=-4, why=f"{fid} hammers a board in"))
            elif kind == "place":
                out.append(at(sid, a["f"] + 0.5 * int(a.get("len", 10)), "place", why=f"{fid} sets it down"))
            elif kind == "climb":
                end = min(a["f"] + int(a.get("len", 20)), round(CUES[sid]["end"] * 30) - round(CUES[sid]["start"] * 30) - 1)
                n = max(0, int((end - a["f"] - 4) / 8) + 1)
                if n:
                    out.append(at(sid, a["f"] + 4, "step_stick", repeat=min(n, 6), every=s30(8), trim=-2, why=f"{fid} on the ladder"))
    for m in D[sid].get("mines") or []:
        for f in m.get("hits") or []:
            out.append(at(sid, f, "dig", why="the pickaxe bites the rock"))
    return out


def main() -> int:
    sfx: list = []
    add = sfx.append

    # ---- the hook: two plates (01-04)
    add(word("01", "town", "rustle", at_s=0.45, trim=-2, why="the kid sighs at us"))
    add(word("01", "mine", "whoosh", at_s=-0.1, why="cut to the mine on its name"))
    add(word("01", "takes", "whoosh_low", trim=-3, why="the nailed mouth of the mine"))
    add(word("01", "everyone", "swish", at_s=-0.07, why="back to the kid"))
    add(word("01", "forgets", "tick", trim=-2, why="Mom's head goes down: she has forgotten"))
    add(word("02", "morning", "blip", trim=-4, why="a morning like any other"))
    add(word("03", "stared", "heartbeat", trim=3, why="the long stare at the extra plate"))
    add(word("03", "extra", "swish", why="cut up to Mom's blank face"))
    add(word("04", "put", "rustle", at_s=-0.2, why="she reaches for the plate"))
    add(word("04", "away", "whoosh_low", trim=-4, why="the plate goes up, against her"))

    # ---- the mine took him (05-07)
    add(word("05", "mine", "sting", trim=-1, why="twelve days ago: the bad news, and it comes back on every mine shot after"))
    add(word("05", "ago", "whoosh", at_s=-0.1, why="cut to the mine: his brother on the ladder"))
    add(at("05", 14, "step_stick", repeat=3, every=0.3, trim=-2, why="the brother going down the ladder"))
    add(word("05", "brother", "drop", trim=-3, why="the mine took him"))
    add(word("06", "remember", "sting", trim=-3, why="Mom does not remember"))
    add(word("06", "Nobody", "whoosh", at_s=-0.07, why="cut to the street"))
    add(word("07", "said", "rustle", why="a grown-up talking"))
    add(word("07", "sad", "slide_down", trim=-3, why="'kept us from being sad'"))

    # ---- the sun, the cellar (08-10)
    add(word("08", "sun", "chime", trim=-2, why="the sun comes in over the lane"))
    add(word("08", "sun", "gust", at_s=0.1, trim=-2, why="and the wind of it"))
    add(at("09", 0, "whoosh_low", trim=-2, why="cut: night, the cellar"))
    add(at("09", 18, "rustle", trim=-5, why="a sleeping breath"))
    add(at("09", 50, "rustle", trim=-5, why="a sleeping breath"))
    add(word("10", "only", "blip", why="his head comes up"))

    # ---- the knock, the cake (11-15)
    add(word("11", "door", "creak", trim=-4, why="the old door under three knocks"))
    add(at("12", 3, "hit", trim=-3, why="the door flies open"))
    add(at("12", 4, "creak", why="the door on its hinge"))
    add(word("12", "yelled", "rustle", why="the kid yells"))
    add(word("13", "cake", "place", at_s=-0.33, why="the cake lands on the counter"))
    add(word("13", "who", "slide_down", trim=-3, why="the baker cannot say who it is for"))
    add(word("14", "gave", "chime", trim=-2, why="she gives it to the kid"))
    add(word("14", "gave", "pop", at_s=0.13, trim=-3, why="it lands in his hands"))
    add(word("15", "birthday", "sparkle", trim=-2, why="his brother's birthday"))

    # ---- the gate (16-17)
    add(at("16", 0, "whoosh", why="cut: that same night"))
    add(at("16", 14, "place", why="a board goes on"))
    add(at("16", 24, "place", why="the last board"))
    add(at("17", 0, "whoosh", why="cut: morning"))
    add(word("17", "who", "blip", why="who has done it?"))
    add(word("17", "done", "tick", trim=-2, why="nobody remembers"))

    # ---- twelve days (18-24)
    add(word("18", "tried", "rustle", why="he tries to tell her"))
    add(word("18", "Mom", "swish", trim=-3, why="cut to her"))
    add(word("19", "felt", "blip", trim=-2, why="a hand on his forehead"))
    add(word("19", "bed", "whoosh_low", trim=-3, why="back to bed"))
    add(word("20", "lights", "whoosh", at_s=-0.2, why="cut: through the boards"))
    add(word("21", "twelve", "count", trim=-4, why="twelve lanterns"))
    add(at("21", 20, "plink", trim=-3, why="a drip in the shaft"))
    add(word("22", "seven", "tick", why="seven"))
    add(word("23", "three", "tick", why="three"))
    add(word("24", "last", "power_down", at_s=0.33, why="the last lamp goes out"))
    add(word("24", "monsters", "sting", why="the monsters"))
    add(word("24", "come", "drop", at_s=0.2, trim=-2, why="something moves down there"))

    # ---- packing, prying, climbing (25-33)
    add(at("25", 3, "whoosh", trim=-2, why="cut: his room"))
    add(word("25", "packed", "rustle", at_s=-0.2, why="he reaches for the pickaxe"))
    add(word("26", "pickaxe", "clank", at_s=0.33, trim=-3, why="the pickaxe flies to his hand"))
    add(word("26", "Three", "pop", at_s=0.33, why="a lantern"))
    add(word("26", "lanterns", "pop", at_s=0.47, trim=-2, why="another"))
    add(at("27", 0, "sparkle", trim=-2, why="the cake, last"))
    add(word("28", "heavier", "thud", trim=-2, why="down on one knee"))
    add(word("29", "stuck", "scrape", why="the pickaxe under the board"))
    add(word("29", "hung", "creak", why="he hangs on it"))
    add(word("29", "hung", "crack", at_s=0.67, why="the board tears loose"))
    add(word("30", "one", "crack", at_s=0.07, repeat=3, every=0.33, why="the boards pop off, one by one"))
    add(word("30", "off", "debris", trim=-3, why="and land"))
    add(word("31", "ladder", "step_stick", trim=-2, why="the ladder down the wall"))
    add(word("31", "dark", "plink", why="the dark"))
    add(word("32", "scared", "heartbeat", trim=3, why="scared"))
    add(word("32", "ladders", "heartbeat", trim=2, why="of ladders"))
    add(word("33", "breath", "rustle", why="he takes a breath"))

    # ---- down there (34-47)
    add(at("34", 0, "whoosh_low", why="CUT: down there"))
    add(word("34", "lanterns", "plink", trim=-2, why="a drip"))
    add(word("34", "walls", "swish", why="cut: his lamps on the wall"))
    add(word("34", "out", "tick", trim=-2, why="every single one out"))
    add(word("35", "roof", "swish", at_s=-0.27, why="cut: from behind him, the rock"))
    add(word("35", "down", "debris", trim=-3, why="the roof that came down"))
    add(word("36", "called", "plink", trim=-1, why="his own voice coming back off the rock"))
    add(word("37", "Nothing", "heartbeat", at_s=0.3, trim=-2, why="nothing came back"))
    add(at("38", 62, "heartbeat", repeat=2, every=0.8, trim=-2, why="the wait"))
    add(word("39", "knocks", "clank", at_s=0.0, repeat=3, every=0.233, trim=-2, pan=0.3, why="three knocks answer from the other side of the rock"))
    add(word("39", "back", "blip", why="his eyes go wide"))
    add(word("40", "Best", "slide_up", at_s=0.07, trim=-2, why="the laugh gets out before he can stop it"))
    add(word("41", "other", "dig", at_s=0.13, pan=0.4, why="someone on the other side is digging too"))
    add(word("42", "broke", "break", why="the wall breaks"))
    add(word("42", "broke", "debris", at_s=0.1, why="and comes down"))
    add(word("42", "there", "boom", why="the reveal: his brother, alive"))
    add(word("43", "pickaxe", "clank", at_s=-0.07, trim=-3, why="held up"))
    add(word("43", "lanterns", "sparkle", at_s=-0.07, trim=-5, why="held up"))
    add(word("43", "cake", "chime", at_s=-0.07, trim=-2, why="the cake, last"))
    add(word("44", "cried", "heartbeat", trim=-3, why="his brother cries"))
    add(word("44", "mostly", "crackle", trim=-6, why="lantern smoke"))
    add(word("44", "too", "rustle", at_s=0.9, trim=-2, why="he wipes his eyes"))
    add(word("45", "something", "sting", at_s=0.2, trim=-3, why="eyes open in the dark"))
    add(word("45", "growled", "drop", trim=-1, why="something growls behind him"))
    add(word("46", "out", "power_down", why="his last lamp goes out"))
    add(word("47", "grabbed", "hit", trim=-4, why="hand grabs hand through the hole"))

    # ---- sunrise (48-54)
    add(at("48", 0, "whoosh", why="CUT: sunrise"))
    add(word("49", "know", "blip", why="nobody knows"))
    add(word("49", "get", "rustle", trim=-2, why="a shrug"))
    add(word("50", "came", "heartbeat", trim=2, why="they came anyway"))
    add(word("51", "out", "whoosh", why="up out of the hole"))
    add(word("51", "sun", "chime", why="into the sun"))
    add(word("51", "sun", "gust", at_s=0.1, trim=-2, why="the morning air"))
    add(word("52", "said", "blip", trim=-2, why="Mom says his name"))
    add(word("53", "remembered", "sparkle", why="a star over every head"))
    add(word("53", "once", "cheer", trim=-2, why="everyone remembers him at once"))
    add(word("54", "held", "whoosh_low", trim=-2, why="the hug"))
    add(word("54", "held", "rustle", at_s=0.05, why="arms round both of them"))

    # ---- the button (55-57)
    add(at("55", 0, "whoosh", why="CUT: the next morning"))
    add(word("56", "twelve", "tick", trim=-2, why="twelve days"))
    add(at("57", 0, "splash", trim=-9, why="he eats"))
    add(word("57", "breakfast", "ding", at_s=0.27, trim=-3, why="thumbs up"))

    # ---- feet and fists, from the animation
    for sid in CUES:
        if "05" <= sid <= "54" or sid in ("02", "04"):
            sfx += footsteps(sid)
        sfx += fist_effects(sid)

    order = {sid: i for i, sid in enumerate(CUES)}
    sfx.sort(key=lambda e: (order[e["cue"]], 0))

    sheet = {
        "film": SLUG,
        "music": {
            "track": "assets/music/InThisTownMusic.aac",
            "gain": -16,
            "sections": [
                {"from": "01", "mood": "town", "gain": 0, "why": "The topic's track, from the first frame."},
                {"from": "05", "mood": "sad", "gain": -1.5, "why": "The mine took his brother, and nobody remembers."},
                {"from": "08", "mood": "curious", "gain": -1, "why": "How the forgetting works."},
                {"from": "11", "mood": "playful", "gain": 0, "why": "The memory of the knocking: warm, for two shots."},
                {"from": "13", "mood": "sad", "gain": -1, "why": "A cake for a birthday nobody remembers."},
                {"from": "16", "mood": "tense", "gain": 0.5, "why": "The grown-ups nail the gate."},
                {"from": "18", "mood": "sneak", "gain": -2.5, "why": "Twelve days of trying."},
                {"from": "21", "mood": "tense", "gain": 0.5, "why": "The lamps are going out."},
                {"from": "25", "mood": "sneak", "gain": -2, "why": "Packing, at night."},
                {"from": "30", "mood": "tense", "gain": 0.5, "why": "The lid comes off."},
                {"from": "33", "mood": "none", "why": "One breath at the top of the ladder."},
                {"from": "34", "mood": "drone", "gain": -2.5, "why": "Down there."},
                {"from": "38", "mood": "none", "why": "He knocks, and waits. Nothing."},
                {"from": "39", "mood": "hope", "gain": 0.5, "why": "Three knocks come back."},
                {"from": "42", "mood": "sad", "track": "assets/music/in_this_town_sad.m4a", "loop": False, "gain": 0,
                 "why": "The sad track, once, never looped: it starts on the reveal, is at its quietest where the dark "
                        "closes in (45-47), and plays under the sunrise and the hug to the end."},
                {"from": "45", "mood": "dark", "gain": -2, "why": "The growl, and the last lamp."},
                {"from": "48", "mood": "hope", "gain": 1, "why": "Sunrise, and the whole town."},
                {"from": "55", "mood": "sad", "gain": -1, "why": "The button: warm, never cheerful."},
            ],
        },
        "beds": [
            {"from": "01", "to": "08", "bed": "village"},
            {"from": "09", "to": "10", "bed": "cave", "trim": -4},
            {"from": "11", "to": "15", "bed": "village"},
            {"from": "16", "to": "16", "bed": "night"},
            {"from": "17", "to": "17", "bed": "village"},
            {"from": "18", "to": "33", "bed": "night"},
            {"from": "34", "to": "47", "bed": "cave"},
            {"from": "48", "to": "54", "bed": "village"},
            {"from": "48", "to": "54", "bed": "crowd", "trim": -3},
            {"from": "55", "to": "57", "bed": "room"},
        ],
        "sfx": sfx,
    }
    (P / "sound.json").write_text(json.dumps(sheet, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {P / 'sound.json'}: {len(sheet['music']['sections'])} music sections, {len(sheet['beds'])} beds, {len(sfx)} effects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
