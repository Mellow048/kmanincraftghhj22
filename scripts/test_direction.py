#!/usr/bin/env python3
"""test_direction.py — the DIRECTOR-CONTRACT's own regression suite.  Run: `npm run test:direction`

Each fixture is a film that agents genuinely shipped and the owner rejected, reduced to the
smallest project that reproduces the failure. The test asserts that the CURRENT framework now
catches it. If a check is weakened or deleted, this suite goes red and the PR cannot ship.

Fixtures are built in a temp dir, never in projects/, so `preflight.py` (which scans projects/)
does not pick them up.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import textwrap
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import director_contract as dc  # noqa: E402
from safecraft import ShotBuilder  # noqa: E402

import preflight  # noqa: E402
import nim_critic as nc  # noqa: E402

PASS, FAIL = 0, 0
GREEN, RED, DIM, END = "\033[32m", "\033[31m", "\033[2m", "\033[0m"


def _report(name: str, ok: bool, detail: str = "") -> None:
    global PASS, FAIL
    if ok:
        PASS += 1
        print(f"  {GREEN}ok{END}   {name}")
    else:
        FAIL += 1
        print(f"  {RED}FAIL{END} {name}")
        if detail:
            print(textwrap.indent(detail.strip(), DIM + "       " + END))


def _project(tmp: Path, slug: str, narration: list[str], autokey: dict, *,
             words: bool = True, duration: float = 2.0) -> Path:
    """Write a minimal but schema-valid project the checker can read."""
    proj = tmp / "projects" / slug
    (proj / "anim").mkdir(parents=True)
    (proj / "audio").mkdir(parents=True)
    (proj / "sets").mkdir(parents=True)

    lines = ["# fixture", "", "```narration", "# clip 01-test"]
    for i, txt in enumerate(narration, 1):
        lines.append(f"[{i:02d}] {txt}")
    lines.append("```")
    (proj / "narration.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    cues = []
    t = 0.0
    for i in range(len(narration)):
        cues.append({"id": f"{i + 1:02d}", "start": round(t, 3), "end": round(t + duration, 3)})
        t += duration
    (proj / "audio" / "timing.json").write_text(
        json.dumps({"duration": round(t, 3), "cues": cues}), encoding="utf-8")
    if words:
        ws, i, t = [], 1, 0.0
        for txt in narration:
            for w in txt.split():
                ws.append({"w": w.strip(".,!?\"'"), "s": round(t, 3), "e": round(t + 0.3, 3)})
                t += 0.35
            i += 1
        (proj / "audio" / "words.json").write_text(json.dumps(ws), encoding="utf-8")

    (proj / "sets" / "town-day.voxel.json").write_text(
        json.dumps({"palette": {"a": "stone"}, "sky": {"preset": "day"}}), encoding="utf-8")
    (proj / "sound.json").write_text(json.dumps({"music": {}}), encoding="utf-8")
    (proj / "anim" / "project.json").write_text(json.dumps({
        "slug": slug, "topic": "in-this-town", "stage": f"public/mc-preview/{slug}",
        "comp": "FixtureComp", "motion": "vanilla", "frameworkVersion": 2,
        "sections": {"1": ["01", f"{len(narration):02d}"]},
        "direction": {"continuous": True, "maxCuts": 3},
    }), encoding="utf-8")
    (proj / "anim" / "autokey.json").write_text(json.dumps(autokey), encoding="utf-8")
    return proj


BASE_CAST = {"hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8}}


def _shot(**over) -> dict:
    s = {
        "set": "town-day",
        "cam": {"shot": "medium", "subject": "hero"},
        "figs": {"hero": {"at": [0, 0, 0], "facing": 0, "look": "cam"}},
        "acts": {"hero": [{"kind": "talk", "f": 0, "len": 60}]},
    }
    s.update(over)
    return s


def check(proj: Path) -> tuple[list[str], list[str]]:
    return preflight.check_project(proj)


# --------------------------------------------------------------------------------- fixtures

def fixture_good_film(tmp: Path) -> None:
    """Control: a film that satisfies the contract must produce 0 FAIL."""
    autokey = {
        "cast": BASE_CAST, "continuous": True, "maxCuts": 3, "shader": "default",
        "cameraStyle": "in-this-town",
        "captions": {"style": "mc-pixel", "y": 0.715, "size": 1.05, "letterCase": "upper", "motion": "on-beat"},
        "shots": {
            "01": _shot(
                acts={"hero": [{"kind": "talk", "f": 0, "len": 60}]},
                props=[{"id": "fish-1", "item": "fish", "heldBy": "hero"}],
                raw={"held": {"hero": [{"f": 0, "item": "fish-1"}]}},
            ),
        },
    }
    proj = _project(tmp, "fixture-good", ["I carried the fish all the way home."], autokey)
    fails, warns = check(proj)
    _report("control: a complete film has 0 FAIL", not fails, "\n".join(fails))


def fixture_ventriloquist(tmp: Path) -> None:
    """The owner's 'voice from a statue' bug: a spoken line with no mouth moving."""
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot(acts={"hero": [{"kind": "nod", "f": 0}]})}}
    proj = _project(tmp, "fixture-ventriloquist", ['"Gunpowder!" I said. "Lots of gunpowder!"'], autokey)
    fails, _ = check(proj)
    hit = any("speaking actor" in f or "talk" in f for f in fails)
    _report("law 5: dialogue with no 'talk' act is a FAIL", hit, "\n".join(fails))


def fixture_believe_me_bro(tmp: Path) -> None:
    """'He stole the lantern' with nothing on screen performing the theft."""
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot()}}
    proj = _project(tmp, "fixture-believe-me", ["He stole the lantern from the chest."], autokey)
    fails, _ = check(proj)
    hit = any("narration says" in f and "lantern" in f.lower() or "narration says 'stole" in f for f in fails)
    _report("law 1: a narrated theft with no animated interaction is a FAIL", hit, "\n".join(fails))


def fixture_wallpaper_beat(tmp: Path) -> None:
    """One visual setup held 8 s (the 'no cut for 3-4 s max' retention leak)."""
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot()}}
    proj = _project(tmp, "fixture-long-beat", ["I waited there for a very long time and nothing changed at all."],
                    autokey, duration=8.0)
    fails, _ = check(proj)
    hit = any("single visual setup" in f for f in fails)
    _report("law 4: an 8 s single setup is a FAIL", hit, "\n".join(fails))


def fixture_snap_motion(tmp: Path) -> None:
    """Two keys 4 cm apart = the owner's 'stiff, snaps from A to B' note."""
    figs = {"hero": {"at": [0, 0, 0], "facing": 0, "look": "cam",
                     "keys": [{"f": 0, "at": [0, 0, 0]}, {"f": 20, "at": [0, 0, 0.04]}]}}
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot(figs=figs)}}
    proj = _project(tmp, "fixture-snap", ["I stepped closer."], autokey)
    fails, _ = check(proj)
    hit = any("snap, not motion" in f for f in fails)
    _report("law 7: a 4 cm keyed move is a FAIL (snap)", hit, "\n".join(fails))


def fixture_missing_word(tmp: Path) -> None:
    """`@word` keyframes that do not exist in the line, including the plural/stem case."""
    figs = {"hero": {"at": [0, 0, 0], "facing": 0, "look": "cam"}}
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot(figs=figs, acts={"hero": [{"kind": "reach", "f": "@cat", "target": [0, 1, 1]}]})}}
    proj = _project(tmp, "fixture-word", ["Cats scare creepers in this town."], autokey)
    fails, _ = check(proj)
    # '@cat' must resolve on "Cats" (stem fallback) — so NO failure is the correct outcome here,
    # while '@lantern' (absent) must still fail.
    bad_spec = _shot(figs=figs, acts={"hero": [{"kind": "reach", "f": "@lantern", "target": [0, 1, 1]}]})
    autokey2 = dict(autokey, shots={"01": bad_spec})
    proj2 = _project(tmp, "fixture-word2", ["Cats scare creepers in this town."], autokey2)
    fails2, _ = check(proj2)
    ok = (not any("'@cat'" in f for f in fails)) and any("'@lantern'" in f for f in fails2)
    _report("word resolution: '@cat' resolves on \"Cats\", '@lantern' still fails", ok,
            "\n".join(fails + fails2))


def fixture_sidelook(tmp: Path) -> None:
    """Tight solo close-up with the head turned off-screen (side-look spam)."""
    figs = {"hero": {"at": [0, 0, 0], "facing": 0, "look": "cam"},
            "mom": {"at": [6, 0, 0], "facing": 0, "look": "cam"}}
    figs["hero"]["look"] = "mom"
    autokey = {"cast": dict(BASE_CAST, mom={"mob": "player", "h": 1.8}), "maxCuts": 3,
               "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot(cam={"shot": "face_closeup", "subject": "hero"}, figs=figs)}}
    proj = _project(tmp, "fixture-sidelook", ["I looked at her across the square."], autokey)
    fails, _ = check(proj)
    hit = any("looking away" in f for f in fails)
    _report("law 8: tight solo side-look is a FAIL", hit, "\n".join(fails))


def fixture_doc_hook(tmp: Path) -> None:
    """'In this video we will...' throat-clearing opener."""
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot()}}
    proj = _project(tmp, "fixture-hook", ["In this video we will explore the mine."], autokey)
    fails, _ = check(proj)
    hit = any("opening hook" in f for f in fails)
    _report("law 9: documentary opener is a FAIL", hit, "\n".join(fails))


def fixture_auto_talk() -> None:
    """The builder's safety net: dialogue gets a 'talk' act even if the author forgot."""
    sb = ShotBuilder("in-this-town", cast=BASE_CAST, default_set="town-day",
                     cues={"01": '"What is in the box?" he asked.'})
    sb.add_shot("01", shot="medium", subject="hero", card="box beat",
                figs={"hero": {"at": [0, 0, 0], "facing": 0, "look": "cam"}},
                acts={"hero": [{"kind": "headDrop", "f": 0}]})
    kinds = [a["kind"] for a in sb.shots["01"]["acts"]["hero"]]
    _report("builder: auto-adds 'talk' on a quoted line", "talk" in kinds, str(kinds))

    sb2 = ShotBuilder("in-this-town", cast=BASE_CAST, default_set="town-day",
                      cues={"01": "Meow. Meow. Meow."})
    sb2.add_shot("01", shot="medium", subject="hero", card="cat sound",
                 figs={"hero": {"at": [0, 0, 0], "facing": 0, "look": "cam"}},
                 acts={"hero": [{"kind": "nod", "f": 0}]})
    kinds2 = [a["kind"] for a in sb2.shots["01"]["acts"]["hero"]]
    _report("builder: does NOT auto-talk an animal sound", "talk" not in kinds2, str(kinds2))


def fixture_at_word_on_body() -> None:
    """contract helper: word_present handles inflection but not invention."""
    ok1 = dc.word_present("walk", "I walked home slowly.")
    ok2 = dc.word_present("cat", "Cats scare creepers.")
    ok3 = not dc.word_present("lantern", "Cats scare creepers.")
    _report("contract: word_present resolves stems, rejects absent words", ok1 and ok2 and ok3)


def fixture_human_speech() -> None:
    ok = (dc.quotes_are_spoken('"Gunpowder!" I said.') and
          not dc.quotes_are_spoken("Meow. Meow. Meow.") and
          not dc.quotes_are_spoken("The cat just sat there.") and
          not dc.quotes_are_spoken("Nobody answered. So he built all night, alone.") and
          dc.quotes_are_spoken('Then he said, "Keep it warm till I am back."'))
    _report("contract: dialogue detection separates speech from sounds", ok)


def fixture_lore_and_shots_gap(tmp: Path) -> None:
    """Sub-30 model rails: Piglins burning in sunlight is banned, and shots.json gaps fail."""
    autokey = {
        "cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
        "shots": {"01": _shot(), "02": _shot()},
    }
    proj = _project(
        tmp, "fixture-lore-gap",
        [
            "Every Piglin in town burned to ash the second morning sunlight hit them.",
            "We stayed in deep shade all afternoon.",
        ],
        autokey,
    )
    (proj / "anim" / "shots.json").write_text(json.dumps({"shots": [
        {"id": "01", "a": 0, "b": 49, "trans": "cut", "cam": "wide", "cues": []},
        {"id": "02", "a": 52, "b": 100, "trans": "cut", "cam": "wide", "cues": []},
    ]}), encoding="utf-8")
    fails, _ = check(proj)
    has_lore = any("Vanilla Minecraft lore" in f for f in fails)
    has_gap = any("expected 50" in f for f in fails)
    _report("preflight catches fake Piglin-sun lore AND shots.json frame gaps", has_lore and has_gap, f"{fails}")


def fixture_law2_and_possessive_mine(tmp: Path) -> None:
    """Law 2: naming an object/place while camera targets a bare person FAILS; 'is mine' is possessive."""
    autokey_bad = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
                   "shots": {"01": _shot(cam={"shot": "medium", "subject": "hero"})}}
    proj_bad = _project(tmp, "fixture-law2-bad", ["A wooden chest sat glowing in the corner."], autokey_bad)
    fails_bad, _ = check(proj_bad)

    autokey_mine = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
                    "shots": {"01": _shot(cam={"shot": "medium", "subject": "hero"})}}
    proj_mine = _project(tmp, "fixture-possessive-mine", ["Sunlight burns one family, and that family is mine."], autokey_mine)
    fails_mine, _ = check(proj_mine)
    ok = any("names ['chest']" in f for f in fails_bad) and not any("names ['mine']" in f for f in fails_mine)
    _report("law 2: named thing on bare hero is FAIL; possessive 'is mine' clean", ok, f"{fails_bad} | {fails_mine}")


def fixture_law12_deadpan_emotion(tmp: Path) -> None:
    """Law 12: narrating tears/fear without an expr/emotional body act FAILS."""
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot(acts={"hero": [{"kind": "nod", "f": 0}]})}}
    proj = _project(tmp, "fixture-law12", ["I felt so scared and cried softly all night."], autokey)
    fails, _ = check(proj)
    hit = any("names an emotion" in f for f in fails)
    _report("law 12: deadpan emotion without expr/act is a FAIL", hit, "\n".join(fails))


def fixture_zone_camping(tmp: Path) -> None:
    """Camping 12 shots inside one 10m corner FAILS against scene reuse."""
    shots = {f"{i:02d}": _shot() for i in range(1, 13)}
    cues = [f"Beat {i} at dawn." for i in range(1, 13)]
    autokey = {"cast": BASE_CAST, "maxCuts": 6, "shader": "default", "cameraStyle": "in-this-town", "shots": shots}
    proj = _project(tmp, "fixture-zone-camp", cues, autokey)
    fails, _ = check(proj)
    hit = any("camped in one 10m spot" in f or "location zone(s)" in f for f in fails)
    _report("scene reuse: 7+ streak / <=2 zones across 12 shots is a FAIL", hit, "\n".join(fails))


def fixture_ai_slop_and_vanished(tmp: Path) -> None:
    """AI cliché phrasing + 'vanished' with nothing animating on screen FAILS."""
    autokey = {"cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
               "shots": {"01": _shot()}}
    proj = _project(tmp, "fixture-slop-vanish", ["Little did he know the treasure vanished from sight."], autokey)
    fails, _ = check(proj)
    has_slop = any("AI/'wise-old-man'" in f for f in fails)
    has_vanish = any("narration says 'vanished'" in f for f in fails)
    _report("ban AI slop clichés AND un-animated 'vanished' promises", has_slop and has_vanish, "\n".join(fails))


def fixture_storytime_rules(tmp: Path) -> None:
    """StoryTime allows 10-min duration, enforces <=7.5s muted fair-use clips & mixed media."""
    st_shots = {}
    for i in range(1, 13):
        sid = f"{i:02d}"
        z = ["town-a", "town-b", "town-c"][(i - 1) // 4]
        st_shots[sid] = _shot(
            set=z,
            cam={"shot": ["wide", "three_quarter", "medium", "low_angle"][i % 4], "subject": "hero", "azimuth": (i * 25) % 90 - 45},
            acts={"hero": [{"kind": "talk", "f": 0, "len": 40}]},
            raw={"media": [{"kind": "image", "src": "pic.jpg", "layout": "card"}]} if i in (2, 7) else {},
        )
    st_cues = [f"Beat {i} at dawn." for i in range(1, 13)]
    for s in st_shots.values():
        s["figs"]["hero"] = {"at": [0, 0, 0], "facing": 0, "look": [2, 1, 2]}
        s["acts"] = {"hero": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "nod", "f": 4, "len": 20}]}
    autokey_ok = {"cast": BASE_CAST, "maxCuts": 12, "shader": "explainer-clean", "cameraStyle": "story-time", "shots": st_shots}
    proj = _project(tmp, "fixture-storytime-ok", st_cues, autokey_ok, duration=3.0)
    tjson = json.loads((proj / "audio" / "timing.json").read_text(encoding="utf-8"))
    tjson["duration"] = 620.0
    (proj / "audio" / "timing.json").write_text(json.dumps(tjson), encoding="utf-8")
    for z in ("town-a", "town-b", "town-c"):
        (proj / "sets" / f"{z}.voxel.json").write_text(json.dumps({"palette": {"a": "stone"}, "sky": {"preset": "day"}}), encoding="utf-8")
    pcfg = json.loads((proj / "anim" / "project.json").read_text(encoding="utf-8"))
    pcfg["topic"] = "story-time"
    pcfg["width"] = 1920
    pcfg["height"] = 1080
    (proj / "anim" / "project.json").write_text(json.dumps(pcfg), encoding="utf-8")
    (proj / "media").mkdir()
    (proj / "media" / "pic.jpg").write_bytes(b"stub")
    # 624s total duration (> 178s Short ceiling!) + 2 card media beats -> 0 FAIL
    fails_ok, _ = check(proj)

    # Now swap in an un-trimmed 22s video clip + unmuted volume=0.9 -> MUST FAIL for copyright safety!
    bad_shots = dict(st_shots)
    bad_shots["02"] = dict(st_shots["02"], raw={"media": [{"kind": "video", "src": "long.mp4", "durationSec": 22.0, "volume": 0.9}]})
    (proj / "media" / "long.mp4").write_bytes(b"stub")
    (proj / "anim" / "autokey.json").write_text(json.dumps(dict(autokey_ok, shots=bad_shots)), encoding="utf-8")
    fails_bad, _ = check(proj)

    # Now strip ALL media -> MUST FAIL hybrid check!
    nomedia_shots = {k: {kk: vv for kk, vv in v.items() if kk != "raw"} for k, v in st_shots.items()}
    (proj / "anim" / "autokey.json").write_text(json.dumps(dict(autokey_ok, shots=nomedia_shots)), encoding="utf-8")
    fails_nomedia, _ = check(proj)

    ok = (
        not fails_ok
        and any("copyright fair-use ceiling" in f for f in fails_bad)
        and any("without fairUseCommentary" in f for f in fails_bad)
        and any("sourced media" in f for f in fails_nomedia)
    )
    _report("story-time: allows 10m duration, blocks >7.5s/unmuted clips & 0-media", ok, f"ok={fails_ok} bad={fails_bad} nm={fails_nomedia}")


def fixture_statue_expr_and_anatomy(tmp: Path) -> None:
    """expr+sunDisc alone on a wide/medium shot MUST FAIL, and ear hallucinations on villagers MUST FAIL."""
    shot_statue = _shot(
        acts={"hero": [{"kind": "expr", "f": 0, "len": 40, "expr": "shock"}]},
        raw={"sunDisc": {"size": 1}},
    )
    shot_statue["cam"] = {"shot": "medium", "subject": "hero"}
    autokey = {"cast": BASE_CAST, "maxCuts": 6, "shader": "default", "cameraStyle": "in-this-town", "shots": {"01": shot_statue}}
    proj = _project(tmp, "fixture-statue-anat", ["My vampire ears burned under the blazing sun."], autokey)
    fails, _ = check(proj)
    has_statue = any("STATUE_EXPR_ONLY" in f for f in fails)
    has_anat = any("Anatomical hallucination" in f or "ears/earlobes" in f for f in fails)
    has_burn = any("burning/scorching" in f for f in fails)
    _report(
        "block STATUE_EXPR_ONLY + villager ear hallucination + un-animated burn",
        has_statue and has_anat and has_burn,
        "\n".join(fails),
    )


def fixture_weak_model_traps(tmp: Path) -> None:
    """Catch chest item crashes, chest-phasing, reflection/storm lies, camera reuse, fires.cells, and indoor hill leaks."""
    # 1) chest_phase horizontal walk + invalid fires + reflection/storm lies + camera reuse + chest item
    bad_shots = {}
    for sid, txt in (
        ("01", "I stared at my reflection in the pond while pouring rain hit the village."),
        ("02", "The fire blazed up as I carried the chest."),
        ("03", "I kept looking around nervously."),
    ):
        bad_shots[sid] = _shot(
            cam={"shot": "medium", "subject": "hero", "azimuth": 15},
            figs={"hero": {"at": [0, 0, 0], "facing": 0, "look": [2, 1, 2],
                           "keys": [{"f": 0, "at": [0, 0, 0]}, {"f": 10, "at": [2.0, 0, 2.0]}] if sid == "02" else []}},
            props=[{"id": "c1", "chest": True, "at": [2.0, 0.0, 2.0], "facing": 0}] + ([{"id": "b1", "item": "chest", "heldBy": "hero"}] if sid == "02" else []),
            raw={"fires": [{"at": [1, 0, 1]}]} if sid == "02" else {},
        )
    autokey = {"cast": BASE_CAST, "maxCuts": 6, "shader": "default", "cameraStyle": "in-this-town", "shots": bad_shots}
    proj = _project(tmp, "fixture-weak-traps", [
        "I stared at my reflection in the pond while pouring rain hit the village.",
        "The fire blazed up as I carried the chest.",
        "I kept looking around nervously.",
    ], autokey)
    # Write a roofed plank interior set WITHOUT y=-2 subfloor or outer collar -> INTERIOR_HILL_LEAK
    ops = [
        {"op": "fill", "from": [0, -1, 0], "to": [7, -1, 7], "block": "dark_oak_planks"},
        {"op": "fill", "from": [0, 4, 0], "to": [7, 4, 7], "block": "oak_planks"},
    ]
    (proj / "sets" / "town-day.voxel.json").write_text(json.dumps({"palette": {"a": "dark_oak_planks", "b": "oak_planks"}, "sky": {"preset": "day"}, "ops": ops}), encoding="utf-8")
    fails, _ = check(proj)
    sb_chest_ok = False
    try:
        sb_t = ShotBuilder("in-this-town")
        sb_t.add_shot("01", figs={"hero": {"at": [0, 0, 0], "facing": 0}}, props=[{"id": "x", "item": "chest", "heldBy": "hero"}], card="test")
    except ValueError:
        sb_chest_ok = True
    leap = ShotBuilder.chest_leap([-1.5, 0, 2.5], [-0.5, 0, 2.5], [-0.5, 0.62, 2.5])
    has_refl = any("WATER_REFLECTION_MISMATCH" in f for f in fails)
    has_storm = any("STORM_MISMATCH" in f for f in fails)
    has_phase = any("CHEST_PHASE" in f for f in fails)
    has_fire = any("fires[0] requires non-empty 'cells'" in f for f in fails)
    has_cam = any("CAMERA_REUSE" in f for f in fails)
    has_leak = any("INTERIOR_HILL_LEAK" in f for f in fails)
    ok = has_refl and has_storm and has_phase and has_fire and has_cam and has_leak and sb_chest_ok and len(leap["keys"]) == 5 and leap["keys"][1]["at"][0] == leap["keys"][2]["at"][0]
    _report(
        "block chest item, CHEST_PHASE, fires, CAMERA_REUSE, reflection/storm lies, & interior hill leak",
        ok,
        f"refl={has_refl} storm={has_storm} phase={has_phase} fire={has_fire} cam={has_cam} leak={has_leak} sb_chest={sb_chest_ok}\n" + "\n".join(fails),
    )


def fixture_prefabs_and_storytime_order(tmp: Path) -> None:
    from mcshort import core as mcore
    from prefabs import (
        bat_fly_sweep,
        build_cast,
        build_cavern_village,
        build_house_interior,
        build_organic_village,
        build_smp_spawn_plaza,
        build_storytime_bedroom,
        chest_open_jump,
        crowd_gasp_and_scatter,
        desk_computer_play,
        door_open_peek,
        golem_defend_and_heal,
        jump_arc,
        run_path,
        slide_item_across,
        storytime_media_overlay,
        villagers_dance_joy,
        walk_path,
    )

    # 1. Natural 3-digit shot ordering ("99" -> "100" -> "105")
    sample_ids = ["01", "10", "100", "11", "99", "105"]
    ordered = sorted(sample_ids, key=mcore.shot_sort_key)
    _report(
        "shot_sort_key_3digit",
        ordered == ["01", "10", "11", "99", "100", "105"]
        and mcore.shot_sort_key("01") <= mcore.shot_sort_key("20") <= mcore.shot_sort_key("120"),
        f"got={ordered}",
    )

    # 2. Prefabs cast + locomotion + chest + dance + StoryTime overlay correctness
    cast = build_cast({
        "kid": "vampire_kid",
        "mum": "vampire_mom",
        "elder": "elder_hiss",
        "cat": "cat_red",
        "golem": "iron_golem",
    })
    _report(
        "prefabs_cast_presets",
        cast["kid"].get("vampire") is True
        and cast["elder"].get("beard") is True
        and cast["cat"].get("variant") == "entity/cat/red",
        f"cast={cast}",
    )
    wp = walk_path([[0, 0, 0], [3, 0, 0]])
    rp = run_path([[0, 0, 0], [0, 0, -4]])
    ja = jump_arc([0, 0, 0], [2, 0, 0], peak_h=1.4)
    cj = chest_open_jump([2, 0, 2], [0.4, 0.0, 2.5], [2.5, 0.0, 0.4])
    dp = door_open_peek([1, 0, -3], [1.0, 0.0, -1.5])
    d_figs, d_acts = villagers_dance_joy({"golem": [0, 0, 4], "kid": [2, 0, 4]})
    s_figs, s_acts = crowd_gasp_and_scatter({"kid": [1, 0, 4]}, [4, 0, 4])
    gh = golem_defend_and_heal([0, 0, 4], [2, 0, 4], helper_id="bat", helper_from=[-3, 2, 4])
    bf = bat_fly_sweep([-3, 2, 4], [1, 3, 4])
    si = slide_item_across("cooked_cod", [1, 1, 1], [2, 1, 1])
    dc = desk_computer_play([0, 1, -2], [0, 0, -0.4])
    sm = storytime_media_overlay("clip.mp4", kind="video", duration_sec=4.0, from_f=10, to_f=90)
    _report(
        "prefabs_motion_helpers",
        wp["facing"] == -90.0
        and rp.get("gait") == "run"
        and max(k["at"][1] for k in ja["keys"]) >= 1.3
        and max(k["at"][1] for k in cj["fig"]["keys"]) >= 1.15
        and bool(dp["door"]["open"])
        and all(a["kind"] != "crouch" for a in d_acts["golem"])
        and any(a["kind"] == "bounce" for a in d_acts["kid"])
        and "run" == s_figs["kid"].get("gait")
        and any(a["kind"] == "golemSmash" for a in gh["acts"]["golem"])
        and any(a["kind"] == "flap" for a in bf["acts"])
        and si["land"] == [2.0, 1.0, 1.0]
        and "chatUser" not in dc["computer"]
        and sm["durationSec"] == 4.0,
    )

    # 3. Stage set kits generate clean voxels & anchor spots without errors
    st1, sp1 = build_organic_village(mud_pen=True)
    st2, sp2 = build_house_interior()
    st3, sp3 = build_cavern_village()
    st4, sp4 = build_storytime_bedroom()
    st5, sp5 = build_smp_spawn_plaza()
    _report(
        "prefabs_set_builders",
        bool(st1.build_voxel("v")["ops"])
        and "table" in sp2
        and "waterfall" in sp3
        and "desk_top" in sp4
        and "cabin_front" in sp5
        and "mud_pool" in sp1,
    )

    # 4. Preflight strict checks: chest_open_jump clean; HOOK_SLOW / PREMATURE_CTA / CAMERA_PRESET_STREAK caught
    p_cj = _project(
        tmp,
        "good-chest-prefab",
        ["[01] My red cat opened the chest and jumped right over it cleanly."],
        {
            "frameworkVersion": 2,
            "cast": {"cat": cast["cat"]},
            "shots": {
                "01": _shot(
                    figs={"cat": cj["fig"]},
                    acts={"cat": cj["acts"]},
                    raw={"chests": [cj["chest"]]},
                ),
            },
        },
        duration=2.8,
    )
    f_cj, _ = check(p_cj)
    _report("chest_open_jump_no_phase", len(f_cj) == 0, "\n  ".join(f_cj))

    p_ret = _project(
        tmp,
        "retention-leaks",
        [
            "[01] Look at how this village handles slow openings on the very first beat.",
            "[02] Meanwhile please hit subscribe right now before the story continues.",
            "[03] Everyone walked quickly past the dark gate together.",
            "[04] At sunrise they cheered happily together.",
        ],
        {
            "frameworkVersion": 2,
            "cast": {"hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8}},
            "shots": {
                "01": _shot(cam={"shot": "wide", "subject": "hero", "azimuth": 10}, figs={"hero": walk_path([[0, 0, 4], [1.5, 0, 4]])}, acts={"hero": [{"kind": "talk", "f": 4, "len": 20}]}),
                "02": _shot(cam={"shot": "wide", "subject": "hero", "azimuth": -30}, figs={"hero": walk_path([[1.5, 0, 4], [3.0, 0, 4]])}, acts={"hero": [{"kind": "wave", "f": 4, "len": 20}]}),
                "03": _shot(cam={"shot": "wide", "subject": "hero", "azimuth": 35}, figs={"hero": walk_path([[3.0, 0, 4], [4.5, 0, 4]])}, acts={"hero": [{"kind": "nod", "f": 4, "n": 2}]}),
                "04": _shot(cam={"shot": "two_shot", "subject": "hero"}, figs={"hero": walk_path([[4.5, 0, 4], [6.0, 0, 4]])}, acts={"hero": [{"kind": "wave", "f": 4, "len": 20}, {"kind": "expr", "f": 6, "expr": "happy"}]}),
            },
        },
        duration=4.6,
    )
    f_ret, _ = check(p_ret)
    joined_ret = "\n".join(f_ret)
    _report(
        "retention_guards_fire",
        "HOOK_SLOW" in joined_ret and "premature subscribe" in joined_ret and "CAMERA_PRESET_STREAK" in joined_ret,
        joined_ret,
    )


def fixture_v3_logic_motion_retention(tmp: Path) -> None:
    from prefabs import build_cast, creeper_flee_cat, open_chest_prop, slide_item_across

    # 1. Verify creeper_flee_cat & open_chest_prop helpers
    cr_fig, cr_acts = creeper_flee_cat([-1.0, 0, 4], [1.5, 0, 4], flee_dist=3.0)
    cc = open_chest_prop("box", [2.5, 0, 2.0])
    _report(
        "prefabs_v3_helpers",
        cr_fig.get("gait") == "run"
        and cr_fig["walk"]["via"][-1][0] < -1.0
        and any(a["kind"] == "panicJump" for a in cr_acts)
        and cc["chest"] is True
        and bool(cc["open"]),
    )

    # 2. v3 preflight must FAIL on: HOOK_NO_TWIST, EARLY_SOLUTION, >3.15s beat, STIFF_IDLE_SCENE,
    #    BARREL_FOR_CHEST, ARMLESS_HELD_MYSTERY, CREEPER_CAT_LOGIC
    cast = build_cast({"kid": "creeper_kid", "adult": "creeper", "cat": "cat_red"})
    p_bad = _project(
        tmp,
        "v3-all-traps",
        [
            "[01] Every single villager inside this village is a green creeper.",
            "[02] Immediately the problem solved right away and everyone cheered calmly.",
            "[03] My creeper friend stood calm with a chest while holding gunpowder.",
            "[04] Neighbors nodded quietly next to the cat without leaving home.",
        ],
        {
            "frameworkVersion": 3,
            "cast": cast,
            "shots": {
                "01": _shot(
                    cam={"shot": "wide", "subject": "kid"},
                    figs={"kid": {"at": [0, 0, 4], "facing": 0}},
                    acts={"kid": [{"kind": "nod", "f": 4, "n": 2}]},
                ),
                "02": _shot(
                    cam={"shot": "two_shot", "subject": "kid"},
                    figs={"kid": {"at": [0, 0, 4], "facing": 0}},
                    acts={"kid": [{"kind": "wave", "f": 4, "len": 24}]},
                ),
                "03": _shot(
                    cam={"shot": "three_quarter", "subject": "kid"},
                    figs={"kid": {"at": [0, 0, 4], "facing": -85}},
                    acts={"kid": [{"kind": "reach", "f": 4, "len": 24, "target": [1, 1, 4]}]},
                    props=[
                        {"id": "fake-chest", "item": "barrel", "at": [1, 0, 4]},
                        {"id": "dust", "item": "gunpowder", "heldBy": "kid"},
                    ],
                ),
                "04": _shot(
                    cam={"shot": "hero", "subject": "two:adult,cat"},
                    figs={"adult": {"at": [0, 0, 4], "facing": -85, "look": "cat"}, "cat": {"at": [1.8, 0, 4], "facing": 85}},
                    acts={"adult": [{"kind": "nod", "f": 4, "n": 2}], "cat": [{"kind": "sit", "f": 0, "len": 30}]},
                ),
            },
        },
        duration=3.45,
    )
    f_bad, _ = check(p_bad)
    j = "\n".join(f_bad)
    _report(
        "v3_hard_gates_fire",
        "HOOK_NO_TWIST" in j
        and "EARLY_SOLUTION" in j
        and "STIFF_IDLE_SCENE" in j
        and "BARREL_FOR_CHEST" in j
        and "ARMLESS_HELD_MYSTERY" in j
        and "CREEPER_CAT_LOGIC" in j
        and "> 3.0s target" in j,
        j,
    )

    # 3. Valid v3 creeper_flee_cat + open_chest_prop shot must pass 0 FAIL
    p_ok = _project(
        tmp,
        "v3-valid-creeper",
        [
            "[01] We creepers deliver crates in town until I heard a loud meow!",
            "[02] Our creeper panicked away while I opened the chest and slid fish out.",
        ],
        {
            "frameworkVersion": 3,
            "cast": cast,
            "shots": {
                "01": _shot(
                    cam={"shot": "three_quarter", "subject": "kid"},
                    figs={"kid": {"walk": {"via": [[-1, 0, 4], [0, 0, 4]], "start": 0, "speed": 0.08}, "facing": -85}},
                    acts={"kid": [{"kind": "panicJump", "f": 12, "len": 12}, {"kind": "expr", "f": 10, "expr": "shock"}]},
                ),
                "02": _shot(
                    cam={"shot": "two_shot", "subject": "two:adult,cat"},
                    figs={
                        "kid": {"at": "prev", "facing": -45},
                        "adult": cr_fig,
                        "cat": {"at": [1.5, 0, 4], "facing": 85},
                    },
                    acts={
                        "kid": [{"kind": "reach", "f": 4, "len": 20, "target": [2.5, 0.5, 2.0]}],
                        "adult": cr_acts,
                        "cat": [{"kind": "bounce", "f": 4, "len": 24}],
                    },
                    props=[cc],
                    raw={"items": [slide_item_across("cod", [2.5, 1.0, 2.0], [1.6, 0.3, 3.8], f=10)]},
                ),
            },
        },
        duration=2.8,
    )
    f_ok, _ = check(p_ok)
    _report("v3_valid_creeper_clean", len(f_ok) == 0, "\n  ".join(f_ok))


def fixture_v3_lantern_locks(tmp: Path) -> None:
    from prefabs import (
        build_cast,
        build_town_porch_and_doors,
        door_kick_open,
        flashback_distinct_kid,
        front_dialogue_pair,
        prop_on_table,
        town_torch_rescue,
    )
    from safecraft import Stage

    # 1. Catch all Lantern failure classes on autokey/narration:
    #    DUPLICATE_CAST_SKIN, HOOK_BACK_TO_CAMERA, BACK_SHOT_STREAK, BACK_SHOT_SPAM,
    #    DOOR_MISMATCH (even with aimless reach + 'front door'), MISSING_NARRATED_PROP, HERO_PLAYS_OTHER_KID
    bad_cast = build_cast({"hero": "itt_hero", "girl": "itt_girl", "clone": "itt_hero"})
    bad_shots = {}
    narr = [
        "[01] Everyone stayed inside before curfew until our lantern went dead.",
        "[02] We walked down the path looking for Nia.",
        "[03] I kept kicking my front door open in the dark!",
        "[04] Two loaves of bread sat in my school bag beside a stray dog.",
        "[05] One day a kid who broke that rule left town crying.",
        "[06] Nia pointed down the cold brick alley.",
        "[07] We searched every porch step together.",
        "[08] Finally a lantern glowed beside the gate.",
    ]
    for i in range(1, 9):
        sid = f"{i:02d}"
        preset = "over_shoulder" if i in (1, 2, 3) else "three_quarter"
        figs = {"hero": {"at": [float(i), 0, 4], "facing": 0, "look": "girl"}, "girl": {"at": [float(i) + 1.5, 0, 4], "facing": 60, "look": "hero"}}
        acts = {
            "hero": [{"kind": "reach" if i == 3 else "walk", "f": 4, "len": 22} if i != 5 else {"kind": "cry", "f": 4, "len": 24}],
            "girl": [{"kind": "point", "f": 6, "target": [float(i), 0, 2], "len": 22}],
        }
        if i == 2:
            acts["hero"] = [{"kind": "wave", "f": 4, "len": 24}]
        cam_d = (
            {"shots": [{"shot": "three_quarter", "end": 12}, {"shot": "over_shoulder"}], "subject": "two:hero,girl"}
            if i == 4 else {"shot": preset, "subject": "two:hero,girl"}
        )
        bad_shots[sid] = _shot(
            cam=cam_d,
            figs={"hero": {"walk": {"via": [[float(i), 0, 4], [float(i) + 1.0, 0, 4]], "start": 0, "speed": 0.06}}, "girl": figs["girl"]},
            acts=acts,
        )
    p_bad = _project(tmp, "v3-lantern-traps", narr, {"frameworkVersion": 3, "cast": bad_cast, "shots": bad_shots}, duration=2.6)
    f_bad, _ = preflight.check_project(p_bad, strict_flag=True, pre_stage=True)
    jb = "\n".join(f_bad)
    _report(
        "v3_lantern_traps_fire",
        "DUPLICATE_CAST_SKIN" in jb
        and "HOOK_BACK_TO_CAMERA" in jb
        and "BACK_SHOT_STREAK" in jb
        and "BACK_SHOT_SPAM" in jb
        and "DOOR_MISMATCH" in jb
        and "MISSING_NARRATED_PROP" in jb
        and "HERO_PLAYS_OTHER_KID" in jb,
        jb,
    )

    # 2. Verify staged geometric locks (BACK_TO_CAMERA with look=[x,y,z]+'left', EMPTY_FRAME, CAM_RAY_BLOCKED at 0.15)
    #    plus gate.py WALL (27/45) + EMPTY_FRAME in compose_eval
    st_dir = p_bad / "anim" / "cast"
    st_dir.mkdir(parents=True, exist_ok=True)
    (st_dir / "a06.voxel.json").write_text(json.dumps({
        "characters": [
            {"id": "hero", "at": [6.0, 0.0, 4.0], "facing": 180.0, "baby": False},
            {"id": "girl", "at": [7.5, 0.0, 4.0], "facing": 180.0, "baby": False},
        ],
    }), encoding="utf-8")
    (p_bad / "narration.md").write_text(
        "\n".join(["```narration"] + [
            "[06] He left his lantern at [0,1,2] and stood facing away in a hallway."
            if i == 6 else line for i, line in enumerate(narr, 1)
        ] + ["```"]),
        encoding="utf-8",
    )
    prev_dir = tmp / "public" / "mc-preview" / "v3-lantern-traps" / "short"
    prev_dir.mkdir(parents=True, exist_ok=True)
    # Brick wall right between camera (6,1.5,9) and hero (6,1,4) at z=8 (t=0.2 of max_t!) AND camera looking offscreen
    set_prev = tmp / "public" / "mc-preview" / "v3-lantern-traps" / "town-day"
    set_prev.mkdir(parents=True, exist_ok=True)
    (set_prev / "world.json").write_text(json.dumps({
        "blocks": [{"shape": "cube", "layer": "opaque", "positions": [6, 1, 8, 6, 2, 8]}],
    }), encoding="utf-8")
    # Also ensure public/mc-preview resolves relative to preflight.ROOT by monkeypatching ROOT temporarily
    orig_root = preflight.ROOT
    try:
        preflight.ROOT = tmp
        ak_p = p_bad / "anim" / "autokey.json"
        ak_d = json.loads(ak_p.read_text(encoding="utf-8"))
        ak_d["shots"]["06"]["cam"] = {"shot": "two_shot", "subject": "two:hero,girl"}
        ak_p.write_text(json.dumps(ak_d), encoding="utf-8")
        # Staged shot 06: hero+girl face away (180) with look=[6,1,0]; shot 06 looks offscreen (-18,1,4) -> EMPTY_FRAME;
        # Shot 07 looks straight through near-lens brick block (6,1,8) across 2/4 frames -> CAM_RAY_BLOCKED at 0.2 of max_t!
        (st_dir / "a07.voxel.json").write_text(json.dumps({
            "characters": [{"id": "hero", "at": [6.0, 0.0, 4.0], "facing": 0.0, "baby": False}],
        }), encoding="utf-8")
        (prev_dir / "direction.json").write_text(json.dumps({
            "shots": {
                "06": {
                    "cam": [
                        {"f": 0, "pos": [6.0, 1.5, 9.2], "look": [-18.0, 1.0, 4.0], "fov": 48},
                        {"f": 15, "pos": [6.0, 1.5, 9.2], "look": [-18.0, 1.0, 4.0], "fov": 48},
                        {"f": 30, "pos": [6.0, 1.5, 9.2], "look": [-18.0, 1.0, 4.0], "fov": 48},
                        {"f": 45, "pos": [6.0, 1.5, 9.2], "look": [6.0, 1.0, 4.0], "fov": 48},
                    ],
                    "actors": {
                        "hero": {"look": [6.0, 1.0, 0.0]},
                        "girl": {"look": [7.5, 1.0, 0.0]},
                    },
                },
                "07": {
                    "cam": [
                        {"f": 0, "pos": [6.0, 1.5, 9.2], "look": [6.0, 1.0, 4.0], "fov": 48},
                        {"f": 15, "pos": [6.0, 1.5, 9.2], "look": [6.0, 1.0, 4.0], "fov": 48},
                        {"f": 30, "pos": [6.0, 1.5, 9.2], "look": [6.0, 1.0, 4.0], "fov": 48},
                        {"f": 45, "pos": [6.0, 1.5, 9.2], "look": [6.0, 1.0, 4.0], "fov": 48},
                    ],
                },
            },
        }), encoding="utf-8")
        f_stg, _ = preflight.check_project(p_bad, strict_flag=True, pre_stage=False)
    finally:
        preflight.ROOT = orig_root
    js = "\n".join(f_stg)
    _report(
        "v3_staged_camera_guards_fire",
        "BACK_TO_CAMERA" in js and "EMPTY_FRAME" in js and "CAM_RAY_BLOCKED" in js,
        js,
    )

    # Check gate.compose_eval EMPTY_FRAME directly
    sys.path.insert(0, str(ROOT / "scripts" / "mccheck"))
    import gate  # noqa: E402
    g_iss = gate.Issues()
    gate.compose_eval(g_iss, {}, [], [(0, {}, set(), set()), (15, {}, set(), set()), (30, {}, set(), set())], (0.2, 0.7), has_keyed=True, allow_empty=False)
    _report("gate_empty_frame_fires", any(it[1] == "EMPTY_FRAME" and it[0] == "FAIL" for it in g_iss.rows), repr(g_iss.rows))

    # 3. Valid v3 build using all sub-30 AA prefabs must pass with 0 FAIL
    st, spots = build_town_porch_and_doors(sky="night")
    vox_data = st.build_voxel("town-porch")
    good_cast = build_cast({
        "hero": "itt_hero",
        "girl": "itt_girl",
        "other-kid": "kid_stranger",
        "stray-dog": "stray_dog",
    })
    d_pair = front_dialogue_pair("hero", spots["street_mid"], "girl", [4.2, 0.0, 4.8], speaker="hero")
    dk = door_kick_open(spots["door_at"], spots["door_front"])
    bag = prop_on_table("school-bag", "bundle", spots["porch_rail"], actor_id="hero")
    loaf = prop_on_table("stolen-bread", "bread", spots["table_top"])
    fb = flashback_distinct_kid("other-kid", [spots["post_front"], spots["street_east"]])
    tr = town_torch_rescue("girl", [spots["street_east"], spots["street_mid"]], item="redstone_torch", target_pos=spots["street_mid"])
    from prefabs import slide_item_across
    good_shots = {
        "01": {"set": "town-porch", **d_pair},
        "02": {
            "set": "town-porch",
            "cut": True,
            "cam": {"shot": "three_quarter", "subject": "hero"},
            "figs": {"hero": {"at": spots["door_front"], "facing": dk["facing"], "look": spots["door_at"]}},
            "acts": {"hero": dk["acts"]},
            "raw": {"doors": [dk["door"]]},
        },
        "03": {
            "set": "town-porch",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"targets": ["hero", "stray-dog"], "pad": 1.6}},
            "figs": {
                "hero": {"at": spots["table_front"], "facing": 20},
                "stray-dog": {"at": [13.5, 0.0, 2.2], "facing": -35},
            },
            "acts": bag["acts"],
            "props": bag["props"] + loaf["props"],
            "raw": {"items": bag["items"] + loaf["items"]},
        },
        "04": {
            "set": "town-porch",
            "cut": True,
            "cam": {"shot": "three_quarter", "subject": {"targets": ["other-kid"], "pad": 1.6}},
            "figs": fb["figs"],
            "acts": {
                "other-kid": fb["acts"]["other-kid"] + [{"kind": "reach", "f": 10, "len": 14, "target": spots["street_east"]}],
            },
            "raw": {"items": [slide_item_across("torch", spots["post_front"], spots["street_east"], f=10, toss=4)]},
        },
        "05": {
            "set": "town-porch",
            "cut": True,
            "cam": {"shot": "hero", "subject": "girl"},
            **tr,
        },
    }
    p_ok = _project(
        tmp,
        "v3-sub30-clean",
        [
            "[01] Everyone stayed inside before curfew until our lantern went dead!",
            "[02] I kicked my front door open into the cold fog!",
            "[03] Two loaves of bread sat beside my school bag and a stray dog.",
            "[04] The last kid who walked down this road dropped his torch.",
            "[05] Nia sprinted up holding a bright redstone torch for me.",
        ],
        {"frameworkVersion": 3, "cast": good_cast, "shots": good_shots},
        duration=2.6,
    )
    (p_ok / "sets" / "town-porch.voxel.json").write_text(json.dumps(vox_data), encoding="utf-8")
    f_ok, _ = check(p_ok)
    _report("v3_sub30_prefabs_pass", len(f_ok) == 0, "\n  ".join(f_ok))

    # 4. Verify SUBSHOT_FAKE_CUT and tool/helmet props (and 'forgot my helmet' skip)
    p_tools = _project(
        tmp,
        "v3-subshot-tools",
        [
            "[01] Everyone panicked until my iron pickaxe struck bedrock!",
            "[02] I forgot my helmet at home while carrying a water bucket.",
        ],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    cam={"shots": [{"shot": "three_quarter", "subject": "hero"}, {"shot": "three_quarter", "subject": "hero"}]},
                    figs={"hero": {"walk": {"via": [[0, 0, 4], [1.2, 0, 4]], "start": 0, "speed": 0.05}}},
                    acts={"hero": [{"kind": "mine", "f": 4, "len": 24, "target": [1, 0, 2]}]},
                ),
                "02": _shot(
                    cam={"shot": "hero", "subject": "hero"},
                    figs={"hero": {"walk": {"via": [[1.2, 0, 4], [2.4, 0, 4]], "start": 0, "speed": 0.05}}},
                    acts={"hero": [{"kind": "wave", "f": 4, "len": 24}]},
                ),
            },
        },
        duration=4.2,
    )
    f_tl, _ = preflight.check_project(p_tools, strict_flag=True, pre_stage=True)
    jt = "\n".join(f_tl)
    _report(
        "v3_subshot_fake_cut_and_tools",
        "SUBSHOT_FAKE_CUT" in jt
        and "(pickaxe)" in jt
        and "(bucket)" in jt
        and "(helmet)" not in jt,
        jt,
    )

    # 5. Verify INVALID_CAM_SUBJECT, INVALID_LOOK_TARGET, SET_SWITCH_NO_CUT
    p_refs = _project(
        tmp,
        "v3-bad-refs",
        [
            "[01] Everyone stayed quiet until a creeper shook our bridge.",
            "[02] We sprinted far across town without cutting the camera!",
        ],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    set="town-day",
                    cam={"shot": "three_quarter", "subject": "typo-girl"},
                    figs={"hero": {"walk": {"via": [[0, 0, 4], [1.2, 0, 4]], "start": 0, "speed": 0.05}, "look": "ghost-npc"}},
                    acts={"hero": [{"kind": "panicJump", "f": 4, "len": 12}]},
                ),
                "02": _shot(
                    set="town-night",
                    cam={"shot": "hero", "subject": "hero"},
                    figs={"hero": {"walk": {"via": [[50, 0, 4], [51.2, 0, 4]], "start": 0, "speed": 0.05}}},
                    acts={"hero": [{"kind": "wave", "f": 4, "len": 20}]},
                ),
            },
        },
        duration=2.6,
    )
    (p_refs / "sets" / "town-night.voxel.json").write_text(json.dumps({"palette": {"a": "stone"}, "sky": {"preset": "night"}}), encoding="utf-8")
    f_rf, _ = preflight.check_project(p_refs, strict_flag=True, pre_stage=True)
    jrf = "\n".join(f_rf)
    _report(
        "v3_invalid_refs_and_set_cut",
        "INVALID_CAM_SUBJECT" in jrf and "INVALID_LOOK_TARGET" in jrf and "SET_SWITCH_NO_CUT" in jrf,
        jrf,
    )



def fixture_custom_prop_contract(tmp: Path) -> None:
    """fw3: fxProps / blockProps shapes, unknown fx items, bad texture keys, named kitten/vase/cat,
    visible-bed rule, barrel-for-chest blockProps, and review.md gate must all fail mechanically."""
    from prefabs import chest_carry_slide, visible_bed, visible_vase

    # 1. Valid custom props pass validation and preflight
    good_bed = visible_bed([1.0, 0.0, 1.0], blanket="block/poppy")
    good_chest = chest_carry_slide("box", [0.0, 0.0, 1.0], [1.0, 0.0, 1.0], f=6, len=12)
    good_vase = visible_vase([2.0, 0.0, 1.0], flower=True)
    p_good = _project(
        tmp,
        "v3-custom-props-ok",
        ["[01] I slid the chest beside my bed and set the vase down."],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    cam={"shot": "three_quarter", "subject": {"at": [1.0, 0.5, 1.0], "h": 1.8}},
                    figs={"hero": {"walk": {"via": [[-1.0, 0, 4], [0.2, 0, 4]], "start": 0, "speed": 0.06}}},
                    acts={"hero": [{"kind": "reach", "f": 4, "len": 22, "target": [0.0, 0.5, 1.0]}]},
                    raw={
                        "held": {"hero": [{"f": 0, "item": "fx:pouch"}]},
                        "fxProps": {"carried-pouch": {"item": "pouch", "at": [0.4, 1.0, 4.0], "facing": 0, "scale": 1.0}},
                        "blockProps": [good_bed, good_chest, good_vase],
                    },
                ),
            },
        },
        duration=2.4,
    )
    f_good, _ = check(p_good)
    _report("fw3_custom_props_valid_clean", not any("fxProps" in x or "blockProps" in x for x in f_good), "\n".join(f_good))

    # 2. Bad fxProps item / key / blockProps texture / empty boxes must FAIL
    bad_block = {
        "path": [{"f": 0, "at": [1.0, 0.0, 1.0]}],
        "boxes": [{"size": [1, 1, 1], "tex": "block/not_a_real_texture"}],
    }
    p_bad = _project(
        tmp,
        "v3-custom-props-bad",
        ["[01] I held the magical pouch beside a strange block."],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    raw={
                        "held": {"hero": [{"f": 0, "item": "fx:not_a_real_fx"}]},
                        "fxProps": {"bad-fx": {"item": "totally_fake_item", "keys": [[0, 0]]}},
                        "blockProps": [bad_block, {"path": [{"f": 0, "at": [0, 0, 0], "bogus": 1}], "boxes": []}],
                    },
                ),
            },
        },
        duration=2.0,
    )
    f_bad, _ = check(p_bad)
    jb = "\n".join(f_bad)
    _report(
        "fw3_custom_props_bad_fail",
        "fx item 'fx:not_a_real_fx'" in jb
        and "not a renderer fx item" in jb
        and "unsupported keys" in jb
        and "is not a staged fx texture key" in jb
        and "boxes must be a non-empty list" in jb,
        jb,
    )

    # 3. Named things: kitten/vase/cat fail when camera is locked on hero with no prop; cat subject passes
    p_named = _project(
        tmp,
        "v3-named-kitten",
        ["[01] A soaking kitten shivered beside the broken vase."],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    cam={"shot": "medium", "subject": "hero"},
                    raw={},
                ),
            },
        },
        duration=2.0,
    )
    f_named, _ = check(p_named)
    jn = "\n".join(f_named)
    _report(
        "fw3_named_kitten_vase_cat_fail",
        "narration names" in jn and "'kitten'" in jn and "'vase'" in jn,
        jn,
    )

    # 4. Bed narration with only fake carpet tokens FAILS; visible wool/blockProps bed passes
    p_bed_bad = _project(
        tmp,
        "v3-fake-bed",
        ["[01] I rushed in and hid the box beside my bed."],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    raw={"blockProps": [{"path": [{"f": 0, "at": [1, 0, 1]}], "boxes": [{"size": [1, 0.1, 1], "tex": "block/oak_planks", "color": "#ffffff"}]}]},
                ),
            },
        },
        duration=2.0,
    )
    f_bed_bad, _ = check(p_bed_bad)
    _report("fw3_fake_carpet_bed_fails", any("MISSING_NARRATED_PROP" in x and "bed" in x for x in f_bed_bad), "\n".join(f_bed_bad))

    p_bed_ok = _project(
        tmp,
        "v3-visible-bed",
        ["[01] I rushed in and hid the box beside my bed."],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    raw={"blockProps": [visible_bed([1.0, 0.0, 1.0])]},
                ),
            },
        },
        duration=2.0,
    )
    f_bed_ok, _ = check(p_bed_ok)
    _report("fw3_visible_wool_bed_passes", not any("MISSING_NARRATED_PROP" in x and "bed" in x for x in f_bed_ok), "\n".join(f_bed_ok))

    # 5. Barrel substitute in fxProps when narration says chest triggers BARREL_FOR_CHEST too
    p_barrel = _project(
        tmp,
        "v3-barrel-fxprop",
        ["[01] I slid the chest open on the stone ledge."],
        {
            "frameworkVersion": 3,
            "cast": BASE_CAST,
            "shots": {
                "01": _shot(
                    cam={"shot": "three_quarter", "subject": {"at": [1.0, 0.5, 1.0], "h": 1.8}},
                    raw={
                        "chests": [{"at": [1, 0, 1], "facing": "north"}],
                        "fxProps": {"fake-chest": {"item": "barrel", "at": [1.0, 0.5, 1.0]}},
                    },
                ),
            },
        },
        duration=2.0,
    )
    f_barrel, _ = check(p_barrel)
    _report("fw3_barrel_scan_smoke", any("BARREL_FOR_CHEST" in x for x in f_barrel), "\n".join(f_barrel))

    # 6. review.md gate: helper rejects missing/incomplete and accepts complete review
    import ship_check
    p_rev = _project(tmp, "v3-review-gate", ["[01] A kitten meowed in the rain."], {"frameworkVersion": 3, "cast": BASE_CAST, "shots": {"01": _shot()}}, duration=2.0)
    errs_missing = ship_check.review_errors("v3-review-gate", p_rev)
    (p_rev / "review.md").write_text("card: kitten hook\npreflight: 0 fail\nframes inspected: sheet.png\nfix: reworked\nkept WARN: none\nmute: follow it; at its word; watched\n", encoding="utf-8")
    errs_ok = ship_check.review_errors("v3-review-gate", p_rev)
    _report("fw3_review_md_gate", bool(errs_missing) and not errs_ok, f"missing={errs_missing} ok={errs_ok}")

def fixture_hook_overzoom(tmp: Path) -> None:
    """Hook/first-3s over-zoom: tight closeups fail HOOK_OVERZOOM unless explicitly opted in; runtime clamps."""
    bad_autokey = {
        "cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
        "shots": {"01": _shot(cam={"shot": "closeup", "subject": "hero"})},
    }
    proj = _project(tmp, "fixture-hook-overzoom", ["I found a secret door under my house."], bad_autokey)
    fails, _ = check(proj)
    hit = any("HOOK_OVERZOOM" in f for f in fails)

    ok_autokey = {
        "cast": BASE_CAST, "maxCuts": 3, "shader": "default", "cameraStyle": "in-this-town",
        "shots": {"01": _shot(cam={"shot": "closeup", "subject": "hero", "allow_zoom": True})},
    }
    proj_ok = _project(tmp, "fixture-hook-overzoom-ok", ["I found a secret door under my house."], ok_autokey)
    fails_ok, _ = check(proj_ok)
    opt_out_ok = not any("HOOK_OVERZOOM" in f for f in fails_ok)

    from mcshort import cam_director
    hook_part = cam_director.clamp_part_zoom(cam_director._expand_spec({"shot": "closeup", "subject": "hero"}, "hero"), True)
    hq0 = cam_director._zoom_q(hook_part["size0"], hook_part["fov0"])
    hq1 = cam_director._zoom_q(hook_part["size1"], hook_part["fov1"])
    hook_clamped = cam_director._size_frac(hook_part["size1"]) <= cam_director.HOOK_MAX_SIZE_FRAC + 1e-6 and hq1 / hq0 <= cam_director.HOOK_MAX_ZOOM_IN_RATIO + 1e-6
    norm_part = cam_director.clamp_part_zoom(cam_director._expand_spec({"shot": "prop_closeup", "subject": "hero"}, "hero"), False)
    nq0 = cam_director._zoom_q(norm_part["size0"], norm_part["fov0"])
    nq1 = cam_director._zoom_q(norm_part["size1"], norm_part["fov1"])
    normal_clamped = nq1 / nq0 <= cam_director.MAX_ZOOM_IN_RATIO + 1e-6

    _report(
        "hook over-zoom gate + runtime clamp",
        hit and opt_out_ok and hook_clamped and normal_clamped,
        f"gate={hit} opt_out={opt_out_ok} hook_clamp={hook_clamped} ({hq1/hq0:.2f}x) normal_clamp={normal_clamped} ({nq1/nq0:.2f}x)\n" + "\n".join(fails),
    )


def fixture_v3_narration_event_locks(tmp: Path) -> None:
    """Regression fixtures for the apology failure modes: pickup/handoff/drop/promise/montage."""
    from prefabs import visible_paper_bird, visible_rose_bush

    # 1. Pickup on a prop already held from frame 0 is NOT a pickup.
    p_pick0 = _project(
        tmp, "v3-pickup-f0",
        ["She picked up the poppy and smiled."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0, "item": "poppy"}]}})},
        },
        duration=2.0,
    )
    f_pick0, _ = check(p_pick0)
    _report(
        "fw3_pickup_frame0_fails",
        any("PICKUP_UNANIMATED" in x for x in f_pick0) and not any("PICKUP_TIMING" in x for x in f_pick0),
        "\n".join(f_pick0),
    )

    # 2. Handoff idiom "gave a small wave" must be skipped; real handoff with no transfer must fail.
    p_wave = _project(
        tmp, "v3-handoff-wave",
        ["She gave a small wave and walked away."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot()},
        },
        duration=2.0,
    )
    f_wave, _ = check(p_wave)
    _report("fw3_handoff_wave_idiom_skipped", not any("HANDOFF_" in x for x in f_wave), "\n".join(f_wave))

    p_hand = _project(
        tmp, "v3-handoff-missing",
        ["She gave him the poppy."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0, "item": "poppy"}]}})},
        },
        duration=2.0,
    )
    f_hand, _ = check(p_hand)
    _report("fw3_handoff_unanimated_fails", any("HANDOFF_UNANIMATED" in x for x in f_hand), "\n".join(f_hand))

    # 3. "paper bird" rejects a generic paper sprite and accepts visible_paper_bird; rose likewise.
    p_paper_bad = _project(
        tmp, "v3-paper-bird-bad",
        ["A paper bird sat on the doorstep."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0, "item": "paper"}]}})},
        },
        duration=2.0,
    )
    f_paper_bad, _ = check(p_paper_bad)
    _report(
        "fw3_paper_bird_rejects_generic_paper",
        any("MISSING_NARRATED_PROP" in x and "paper_bird" in x for x in f_paper_bad),
        "\n".join(f_paper_bad),
    )

    p_paper_ok = _project(
        tmp, "v3-paper-bird-ok",
        ["A paper bird sat on the doorstep."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"blockProps": [visible_paper_bird([1.0, 0.0, 1.0])]})},
        },
        duration=2.0,
    )
    f_paper_ok, _ = check(p_paper_ok)
    _report(
        "fw3_visible_paper_bird_passes",
        not any("MISSING_NARRATED_PROP" in x and "paper_bird" in x for x in f_paper_ok),
        "\n".join(f_paper_ok),
    )

    p_rose_bad = _project(
        tmp, "v3-rose-bad",
        ["A rose grew beside the path."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0, "item": "poppy"}]}})},
        },
        duration=2.0,
    )
    f_rose_bad, _ = check(p_rose_bad)
    _report(
        "fw3_rose_rejects_generic_poppy",
        any("MISSING_NARRATED_PROP" in x and "rose" in x for x in f_rose_bad),
        "\n".join(f_rose_bad),
    )

    p_rose_ok = _project(
        tmp, "v3-rose-ok",
        ["A rose grew beside the path."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"blockProps": [visible_rose_bush([1.0, 0.0, 1.0])]})},
        },
        duration=2.0,
    )
    f_rose_ok, _ = check(p_rose_ok)
    _report(
        "fw3_visible_rose_bush_passes",
        not any("MISSING_NARRATED_PROP" in x and "rose" in x for x in f_rose_ok),
        "\n".join(f_rose_ok),
    )

    # 4. Offscreen wave pops fail the staged helper; visible pops pass.
    cam = [{"f": 0, "pos": [0.0, 2.0, 10.0], "look": [0.0, 1.0, 0.0], "fov": 50.0}]
    off_errs = preflight._wave_pop_offscreen_errors(
        "01", [{"cells": [[0, 0, -20, 10]], "from": "air", "to": "base"}], cam, 9 / 16
    )
    on_errs = preflight._wave_pop_offscreen_errors(
        "01", [{"cells": [[0, 0, 0, 10]], "from": "air", "to": "base"}], cam, 9 / 16
    )
    _report(
        "fw3_wave_pop_offscreen_helper",
        bool(off_errs) and any("WAVE_POP_OFFSCREEN" in e for e in off_errs) and not on_errs,
        f"off={off_errs} on={on_errs}",
    )

    # 5. Promise narration with no state change fails in fw3 but only warns in fw2.
    promise_ak = {
        "frameworkVersion": 3, "cast": BASE_CAST,
        "shots": {"01": _shot()},
    }
    p_prom = _project(tmp, "v3-promise-ignored", ["She hid the poppy before he saw."], promise_ak, duration=2.0)
    f_prom, _ = check(p_prom)
    _report(
        "fw3_promise_unanimated_fails",
        any("PROMISE_UNANIMATED" in x for x in f_prom),
        "\n".join(f_prom),
    )

    p_prom2 = _project(
        tmp, "v3-promise-fw2",
        ["She hid the poppy before he saw."],
        {
            "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0, "item": "poppy"}]}})},
        },
        duration=2.0,
    )
    f_prom2, w_prom2 = check(p_prom2)
    _report(
        "fw3_promise_fw2_compatible",
        not any("PROMISE_" in x for x in f_prom2),
        f"fails={f_prom2}\nwarns={w_prom2}",
    )

    # 6. Montage narration over one unchanged setup fails; tagged montage with >=2 beats passes.
    p_mont = _project(
        tmp, "v3-montage-single",
        ["She said sorry all day long."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot()},
        },
        duration=2.0,
    )
    f_mont, _ = check(p_mont)
    _report(
        "fw3_montage_single_beat_fails",
        any("MONTAGE_SINGLE_BEAT" in x for x in f_mont),
        "\n".join(f_mont),
    )

    p_mont_ok = _project(
        tmp, "v3-montage-ok",
        ["She said sorry all day long."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"tags": ["montage"], "bursts": [{"f": 10}, {"f": 30}]})},
        },
        duration=2.0,
    )
    f_mont_ok, _ = check(p_mont_ok)
    _report(
        "fw3_montage_tagged_beats_pass",
        not any("MONTAGE_SINGLE_BEAT" in x for x in f_mont_ok),
        "\n".join(f_mont_ok),
    )

    # 7. Pickup / drop / promise timing against words.json + shots.json (30 fps, shot 01 = 0..59).
    def with_timing(proj: Path) -> None:
        (proj / "anim" / "shots.json").write_text(json.dumps({"fps": 30, "shots": [
            {"id": "01", "a": 0, "b": 59, "trans": "cut", "cam": "medium", "cues": []},
        ]}), encoding="utf-8")

    p_pick_late = _project(
        tmp, "v3-pickup-late",
        ["She picked up the poppy and smiled."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0}, {"f": 50, "item": "poppy"}]}})},
        },
        duration=2.0,
    )
    with_timing(p_pick_late)
    f_pl, _ = check(p_pick_late)
    _report(
        "fw3_pickup_timing_fails_when_late",
        any("PICKUP_TIMING" in x for x in f_pl) and not any("PICKUP_UNANIMATED" in x for x in f_pl),
        "\n".join(f_pl),
    )

    p_pick_ok = _project(
        tmp, "v3-pickup-on-time",
        ["She picked up the poppy and smiled."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0}, {"f": 15, "item": "poppy"}]}})},
        },
        duration=2.0,
    )
    with_timing(p_pick_ok)
    f_pok, _ = check(p_pick_ok)
    _report(
        "fw3_pickup_timing_passes_on_time",
        not any("PICKUP_TIMING" in x or "PICKUP_UNANIMATED" in x for x in f_pok),
        "\n".join(f_pok),
    )

    p_drop_late = _project(
        tmp, "v3-drop-late",
        ["She dropped the torch."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"items": [{"item": "torch", "from": [0, 1, 0], "land": [0, 0, 0], "f": 60, "toss": 6}]})},
        },
        duration=2.0,
    )
    with_timing(p_drop_late)
    f_dl, _ = check(p_drop_late)
    _report(
        "fw3_drop_timing_fails_when_late",
        any("DROP_TIMING" in x for x in f_dl) and not any("DROP_UNANIMATED" in x for x in f_dl),
        "\n".join(f_dl),
    )

    p_drop_ok = _project(
        tmp, "v3-drop-on-time",
        ["She dropped the torch."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"items": [{"item": "torch", "from": [0, 1, 0], "land": [0, 0, 0], "f": 10, "toss": 4}]})},
        },
        duration=2.0,
    )
    with_timing(p_drop_ok)
    f_dok, _ = check(p_drop_ok)
    _report(
        "fw3_drop_timing_passes_on_time",
        not any("DROP_TIMING" in x or "DROP_UNANIMATED" in x for x in f_dok),
        "\n".join(f_dok),
    )

    p_prom_late = _project(
        tmp, "v3-promise-late",
        ["She hid the poppy before he saw."],
        {
            "frameworkVersion": 3, "cast": BASE_CAST,
            "shots": {"01": _shot(raw={"held": {"hero": [{"f": 0, "item": "poppy"}, {"f": 50}]}})},
        },
        duration=2.0,
    )
    with_timing(p_prom_late)
    f_prom_late, _ = check(p_prom_late)
    _report(
        "fw3_promise_timing_fails_when_late",
        any("PROMISE_TIMING" in x for x in f_prom_late) and not any("PROMISE_UNANIMATED" in x for x in f_prom_late),
        "\n".join(f_prom_late),
    )


def fixture_smoke_ship_gates(tmp: Path) -> None:
    """Per-shot review evidence gate + visual audit manifest verifier."""
    import os
    import time
    import ship_check

    review_body = (
        "card: kitten hook\npreflight: 0 fail\nframes inspected: sheet.png\n"
        "fix: reworked\nkept WARN: none\nmute: follow it; at its word; watched\n"
    )
    p_rev = _project(
        tmp, "v3-review-pershot",
        ["A kitten meowed in the rain."],
        {"frameworkVersion": 3, "cast": BASE_CAST, "shots": {"01": _shot()}},
        duration=2.0,
    )
    (p_rev / "review.md").write_text(review_body + "- [01] cat meowed\n", encoding="utf-8")
    weak = ship_check.review_errors("v3-review-pershot", p_rev, shot_ids=["01"])
    _report(
        "review_per_shot_rejects_thin_line",
        any("REVIEW_WEAK_PER_SHOT_EVIDENCE" in x for x in weak),
        "\n".join(weak),
    )

    (p_rev / "review.md").write_text(review_body + "| 01–05 | kitten meowed in the rain with no detail |\n", encoding="utf-8")
    missing_line = ship_check.review_errors("v3-review-pershot", p_rev, shot_ids=["01"])
    _report(
        "review_per_shot_rejects_range_table_only",
        any("REVIEW_MISSING_PER_SHOT_EVIDENCE" in x for x in missing_line),
        "\n".join(missing_line),
    )

    (p_rev / "review.md").write_text(
        review_body + "- [01] Hero turns toward camera while rain falls on kitten.\n",
        encoding="utf-8",
    )
    good_rev = ship_check.review_errors("v3-review-pershot", p_rev, shot_ids=["01"])
    legacy_rev = ship_check.review_errors("v3-review-pershot", p_rev)
    _report(
        "review_per_shot_accepts_concrete_line",
        not good_rev and not legacy_rev,
        f"good={good_rev} legacy={legacy_rev}",
    )

    # visual_audit_errors against a synthetic audit dir/manifest
    proj = tmp / "projects" / "v3-audit"
    staged = proj / "staged"
    audit = proj / "audit"
    (proj / "anim").mkdir(parents=True)
    staged.mkdir(parents=True)
    audit.mkdir(parents=True)
    (staged / "plan.json").write_text(json.dumps({"shots": [
        {"shotId": "01", "startFrame": 0, "endFrame": 59},
        {"shotId": "02", "startFrame": 60, "endFrame": 119},
    ]}), encoding="utf-8")
    direction = staged / "direction.json"
    direction.write_text("{}", encoding="utf-8")
    tile = audit / "shot_01_f0.png"
    tile.write_bytes(b"tile")
    sheet = audit / "sheet.png"
    sheet.write_bytes(b"sheet")
    now = time.time()
    os.utime(direction, (now - 20, now - 20))
    os.utime(tile, (now, now))
    os.utime(sheet, (now, now))
    base_manifest = {
        "slug": "v3-audit",
        "scale": 0.5,
        "tileWidth": 540,
        "tileHeight": 960,
        "cols": 2,
        "perSheet": 4,
        "fullCoverage": True,
        "coveredShots": 2,
        "totalShots": 2,
        "missingShots": [],
        "sheets": ["sheet.png"],
        "frames": [
            {"shotId": "01", "frame": 0, "meta": "hero", "file": "shot_01_f0.png", "anchor": False},
            {"shotId": "02", "frame": 60, "meta": "hero", "file": "shot_01_f0.png", "anchor": False},
        ],
    }
    ok_errs = ship_check.visual_audit_errors(
        "v3-audit", proj, audit_dir=audit, staged_dir=staged, manifest=base_manifest
    )
    _report("visual_audit_accepts_fresh_complete_2x2", not ok_errs, "\n".join(ok_errs))

    bad_small = dict(base_manifest, scale=0.25, tileWidth=300, tileHeight=500, cols=4)
    small_errs = ship_check.visual_audit_errors(
        "v3-audit", proj, audit_dir=audit, staged_dir=staged, manifest=bad_small
    )
    joined_small = "\n".join(small_errs)
    _report(
        "visual_audit_rejects_small_or_wrong_layout",
        "VISUAL_AUDIT_TOO_SMALL" in joined_small
        and "VISUAL_AUDIT_TILES_TOO_SMALL" in joined_small
        and "VISUAL_AUDIT_LAYOUT" in joined_small,
        joined_small,
    )

    missing_frames = dict(base_manifest, frames=[base_manifest["frames"][0]], fullCoverage=False, coveredShots=1, missingShots=["02"])
    miss_errs = "\n".join(ship_check.visual_audit_errors(
        "v3-audit", proj, audit_dir=audit, staged_dir=staged, manifest=missing_frames
    ))
    _report(
        "visual_audit_rejects_missing_shot",
        "VISUAL_AUDIT_MISSING_SHOTS" in miss_errs and "INCOMPLETE VISUAL AUDIT" in miss_errs,
        miss_errs,
    )

    legacy_manifest = {k: v for k, v in base_manifest.items() if k not in ("frames", "scale", "tileWidth", "tileHeight", "cols", "perSheet")}
    legacy_errs = "\n".join(ship_check.visual_audit_errors(
        "v3-audit", proj, audit_dir=audit, staged_dir=staged, manifest=legacy_manifest
    ))
    _report(
        "visual_audit_rejects_legacy_manifest",
        "VISUAL_AUDIT_BAD_MANIFEST" in legacy_errs,
        legacy_errs,
    )

    stale_manifest = dict(base_manifest)
    stale_errs = "\n".join(ship_check.visual_audit_errors(
        "v3-audit", proj, audit_dir=audit, staged_dir=staged, manifest=stale_manifest,
        direction_mtime=now + 100,
    ))
    _report(
        "visual_audit_rejects_stale_sheets_tiles",
        "STALE VISUAL AUDIT" in stale_errs and "STALE VISUAL AUDIT TILES" in stale_errs,
        stale_errs,
    )

    missing_tile = json.loads(json.dumps(base_manifest))
    missing_tile["frames"][0]["file"] = "nope.png"
    mt_errs = "\n".join(ship_check.visual_audit_errors(
        "v3-audit", proj, audit_dir=audit, staged_dir=staged, manifest=missing_tile
    ))
    _report(
        "visual_audit_rejects_missing_tile",
        "VISUAL_AUDIT_MISSING_TILE_FILES" in mt_errs,
        mt_errs,
    )


def fixture_qwen_critic_no_yesman(tmp: Path) -> None:
    """Qwen critic must be adversarial and fail closed, never a yesman."""
    import copy

    def env(obj: dict, finish: str = "stop") -> dict:
        return {"choices": [{"finish_reason": finish, "message": {"content": json.dumps(obj)}}], "usage": {}}

    good_floor = {
        "studied_reference": True,
        "at_or_above_reference": True,
        "premise_specificity": "A gate opens only for expected people, stranding an orphan who holds it open for others.",
        "causal_act": "He braces the jammed gate chain so the trapped cart passes and locks himself outside in the rain.",
        "setup_payoff": "The chalk name board and bell planted early pay off when Old Bren writes his name at dawn.",
        "earned_payoff": "Old Bren witnesses the rescue and writes Expected by me while the kids wait at the open gate.",
        "comparison": "Equal to the flower reference: specific premise, costly causal act, witness, identity climax, earned recognition.",
    }
    good_devil = (
        "A harsh viewer could say the gate rule spends too long listing rejections before the storm, "
        "and Old Bren's dawn chalk line risks feeling sentimental unless his witness shot clearly shows him watching."
    )
    good_evidence = [
        {"shot": "01", "observation": "Wide frame shows the orphan sitting outside the tall closed gate with a chalk name board beside him."},
        {"shot": "24", "observation": "Hero braces both boots against the gate post as the jammed chain snaps and the cart rolls through in rain."},
        {"shot": "38", "observation": "Dawn frame shows Old Bren writing the hero's name on the board while the cart kids wait inside the open gate."},
    ]
    good_pass = {
        "verdict": "PASS",
        "reference_floor": good_floor,
        "devils_advocate": good_devil,
        "evidence": good_evidence,
        "blocking_defects": [],
        "notes": [],
    }
    shots = {"01", "24", "38"}

    r = nc.parse_critic_response(env(good_pass), valid_shots=shots)
    _report(
        "critic_accepts_valid_pass_with_reference_devil_evidence",
        r["verdict"] == "PASS" and r["devils_advocate"] == good_devil and len(r["evidence"]) == 3,
        str(r),
    )

    def must_reject(name: str, obj: dict, finish: str = "stop", valid_shots=None) -> None:
        try:
            nc.parse_critic_response(env(obj, finish), valid_shots=valid_shots)
            _report(name, False, "accepted; must fail closed")
        except nc.CriticError:
            _report(name, True)

    p = copy.deepcopy(good_pass); p.pop("reference_floor")
    must_reject("critic_rejects_pass_missing_reference_floor", p)

    p = copy.deepcopy(good_pass); p["reference_floor"]["at_or_above_reference"] = False
    must_reject("critic_rejects_pass_below_reference_floor", p)

    p = copy.deepcopy(good_pass); p["reference_floor"]["studied_reference"] = False
    must_reject("critic_rejects_pass_without_studying_reference", p)

    p = copy.deepcopy(good_pass); p.pop("devils_advocate")
    must_reject("critic_rejects_pass_missing_devils_advocate", p)

    p = copy.deepcopy(good_pass); p["devils_advocate"] = "none"
    must_reject("critic_rejects_pass_placeholder_devils_advocate", p)

    p = copy.deepcopy(good_pass); p["devils_advocate"] = "Looks fine to me."
    must_reject("critic_rejects_pass_thin_devils_advocate", p)

    p = copy.deepcopy(good_pass); p.pop("evidence")
    must_reject("critic_rejects_pass_missing_evidence", p)

    p = copy.deepcopy(good_pass); p["evidence"] = p["evidence"][:2]
    must_reject("critic_rejects_pass_with_only_two_evidence", p, valid_shots=shots)

    p = copy.deepcopy(good_pass)
    for e in p["evidence"]:
        e["shot"] = "01"
    must_reject("critic_rejects_pass_reusing_same_shot_evidence", p, valid_shots=shots)

    p = copy.deepcopy(good_pass); p["evidence"][1]["observation"] = "looks good"
    must_reject("critic_rejects_pass_vague_evidence_observation", p, valid_shots=shots)

    p = copy.deepcopy(good_pass); p["evidence"][1] = {"shot": "24", "observation": "Hero braces the gate as the cart passes through."}
    must_reject("critic_rejects_pass_invented_shot_evidence", p, valid_shots={"01", "02", "03"})

    p = copy.deepcopy(good_pass); p["blocking_defects"] = [{"shot": "12", "issue": "Muddy frame hides the gate.", "fix": "Widen camera."}]
    must_reject("critic_rejects_pass_with_blocking_defect", p, valid_shots=shots)

    must_reject("critic_rejects_truncated_response", good_pass, finish="length", valid_shots=shots)

    fail_ok = {
        "verdict": "FAIL",
        "reference_floor": dict(good_floor, at_or_above_reference=False, comparison="Generic premise below the reference."),
        "devils_advocate": "The premise is generic and the hero never makes a costly causal act.",
        "evidence": [{"shot": "01", "observation": "Shot one shows a static kid beside a closed gate."}],
        "blocking_defects": [{"shot": "STORY", "issue": "Generic premise.", "fix": "Rewrite the idea."}],
        "notes": [],
    }
    rf = nc.parse_critic_response(env(fail_ok), valid_shots=shots)
    _report("critic_accepts_valid_fail", rf["verdict"] == "FAIL" and rf["blocking_defects"][0]["shot"] == "STORY")

    p = copy.deepcopy(fail_ok); p.pop("devils_advocate")
    must_reject("critic_rejects_fail_missing_devils_advocate", p, valid_shots=shots)

    p = copy.deepcopy(fail_ok); p["blocking_defects"] = []
    rs = nc.parse_critic_response(env(p), valid_shots=shots)
    _report(
        "critic_synthesizes_story_defect_on_below_floor_fail",
        any(d["shot"] == "STORY" for d in rs["blocking_defects"]),
        str(rs["blocking_defects"]),
    )

    ref_text, ref_files = nc._reference_context()
    _report(
        "critic_loads_owner_reference_docs_every_run",
        len(ref_files) >= 3
        and any("WHOLESOME-STORY-CRAFT" in f for f in ref_files)
        and "Everyone Gets a Flower Except Me" in ref_text,
        f"files={ref_files} chars={len(ref_text)}",
    )
    _report(
        "critic_prompt_is_explicitly_anti_yesman",
        "yesman" in nc.SYSTEM_PROMPT.lower()
        and "devils_advocate" in nc.SYSTEM_PROMPT
        and "evidence" in nc.SYSTEM_PROMPT,
    )


def fixture_fast_worker_and_limits(tmp: Path) -> None:
    """Director + mini-worker policy: think-first Lightning default, Bolt only for trivial tasks, RPM-aware, shared budget."""
    import nim_ratelimit as nrl
    import nim_worker as nw
    import tts

    _report(
        "worker_defaults_to_thinking_lightning",
        nw.DEFAULT_PROFILE == "think"
        and nw.model_for_profile("think") == nw.DEEP_MODEL == "nvidia/nemotron-3.5-lightning-30b-a3b"
        and nw.model_for_profile("deep") == nw.DEEP_MODEL
        and nw.model_for_profile("fast") == nw.FAST_MODEL == "nvidia/nemotron-3.5-bolt-e4b"
        and nw.thinking_enabled(nw.DEEP_MODEL) is True
        and nw.thinking_enabled(nw.FAST_MODEL) is False
        and nw.DEFAULT_MAX_TOKENS_THINKING == 4096
        and nw.DEFAULT_MAX_TOKENS_FAST == 1024,
    )
    fast_payload = nw.build_request_payload(nw.FAST_MODEL, [{"role": "user", "content": "x"}])
    deep_payload = nw.build_request_payload(nw.DEEP_MODEL, [{"role": "user", "content": "x"}])
    _report(
        "worker_payloads_keep_thinking_enabled",
        "chat_template_kwargs" not in fast_payload
        and "chat_template_kwargs" not in deep_payload
        and fast_payload.get("max_tokens") == 1024
        and deep_payload.get("max_tokens") == 4096,
        f"fast={fast_payload} deep={deep_payload}",
    )
    _report(
        "worker_shared_rpm_budget_is_safe",
        nrl.KEY_RPM_HARD == 28
        and nrl.ROLE_LIMITS["qwen"]["rpm"] == 25
        and nrl.ROLE_LIMITS["worker"]["rpm"] == 24
        and nrl.ROLE_LIMITS["worker"]["per_key_rpm"] == 8
        and nrl.KEY_RPM_HARD < 30
        and nrl.ROLE_LIMITS["worker"]["per_key_rpm"] * len(nrl.KEY_ENV_NAMES) == nrl.ROLE_LIMITS["worker"]["rpm"],
    )
    limit_dir = tmp / "nim-limits"
    nrl.acquire("worker", 1, state_dir=limit_dir)
    nrl.penalize(2, 0.01, state_dir=limit_dir)
    state_raw = (limit_dir / "state.json").read_text(encoding="utf-8")
    state = json.loads(state_raw)
    _report(
        "worker_limiter_records_slot_without_key_material",
        "1" in state.get("keys", {})
        and isinstance(state["keys"]["1"].get("worker"), list)
        and "nvapi-" not in state_raw.lower()
        and "authorization" not in state_raw.lower(),
    )
    msgs = nw.build_messages("Do the task", context_files=[])
    _report(
        "worker_builds_scoped_messages",
        len(msgs) == 2 and msgs[0]["role"] == "system" and msgs[1]["role"] == "user"
        and "THINK FIRST" in msgs[0]["content"],
    )
    budget = nrl.budget_line("worker", 1, state_dir=limit_dir)
    noted = nw.with_budget_note(msgs, 1)
    budget_system = noted[0]["content"]
    _report(
        "worker_prompt_is_think_first_and_rpm_budget_aware",
        "THINK FIRST" in budget_system
        and "SHARED NIM RPM BUDGET" in budget
        and "slot 1=1" in budget
        and "Last 60s calls" in budget
        and "waste" in budget.lower()
        and "worker" in budget.lower()
        and "nvapi-" not in budget.lower(),
        budget[:300],
    )
    d1 = tts.clip_digest("hello", engine="clone", speed=1.15, sentence_pause=0.2,
                         exaggeration=0.35, temperature=0.8, ref_sha256="r", code_sha256="c")
    d2 = tts.clip_digest("hello", engine="clone", speed=1.2, sentence_pause=0.2,
                         exaggeration=0.35, temperature=0.8, ref_sha256="r", code_sha256="c")
    d3 = tts.clip_digest("hello there", engine="clone", speed=1.15, sentence_pause=0.2,
                         exaggeration=0.35, temperature=0.8, ref_sha256="r", code_sha256="c")
    _report("tts_skip_existing_digest_tracks_text_and_settings", len({d1, d2, d3}) == 3)


def fixture_worker_first_framework(tmp: Path) -> None:
    """Worker-first framework: every agent/subagent is told to use nim_worker, env slot pinning, synced skills."""
    import nim_worker as nw

    _report(
        "worker_slot_env_pins_session_subagents",
        nw.SESSION_SLOT_ENV == "NIM_WORKER_SLOT"
        and nw.slot_from_env({}) == 0
        and nw.slot_from_env({"NIM_WORKER_SLOT": "1"}) == 1
        and nw.slot_from_env({"NIM_WORKER_SLOT": "2"}) == 2,
    )
    invalid_env_ok = False
    try:
        nw.slot_from_env({"NIM_WORKER_SLOT": "3"})
    except nw.WorkerError:
        invalid_env_ok = True
    _report("worker_slot_env_rejects_invalid", invalid_env_ok)
    retry_payload = nw.thinking_disabled_retry_payload(
        nw.build_request_payload(nw.DEEP_MODEL, [{"role": "user", "content": "x"}])
    )
    _report(
        "worker_retries_empty_reasoning_with_thinking_disabled",
        retry_payload["chat_template_kwargs"] == {"enable_thinking": False, "thinking": False}
        and retry_payload["model"] == nw.DEEP_MODEL
        and nw._is_thinking_truncation_error("NIM returned reasoning_content but empty final content")
        and nw._is_thinking_truncation_error("finish_reason=length truncated"),
    )

    agents_md = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    _report(
        "agents_md_has_prominent_worker_first_rule",
        "Worker-First Speed Rule" in agents_md
        and "nim_worker.py" in agents_md
        and "NIM_WORKER_SLOT" in agents_md
        and "throughout the build loop" in agents_md
        and "Run worker only before CI" not in agents_md,
    )
    wf = (ROOT / "docs/retention/DIRECTOR-WORKER-WORKFLOW.md").read_text(encoding="utf-8")
    _report(
        "workflow_doc_subagents_use_session_slot",
        "Worker-first rule" in wf
        and "NIM_WORKER_SLOT" in wf
        and "Subagents inherit the session slot" in wf
        and "Never start nested/sub-agents" not in wf,
    )
    skill_paths = [
        ROOT / "skills/mini-worker/SKILL.md",
        ROOT / ".claude/skills/mini-worker/SKILL.md",
        ROOT / ".opencode/skills/mini-worker/SKILL.md",
    ]
    skill_texts = [p.read_text(encoding="utf-8") if p.is_file() else "" for p in skill_paths]
    _report(
        "mini_worker_skill_surfaced_for_all_agent_harnesses",
        len(set(skill_texts)) == 1
        and "name: mini-worker" in skill_texts[0]
        and "nim_worker.py" in skill_texts[0]
        and "NIM_WORKER_SLOT" in skill_texts[0]
        and "When to call it" in skill_texts[0],
    )
    agent_dir = ROOT / "skills/minecraft-story/agents"
    claude_dir = ROOT / ".claude/skills/minecraft-story/agents"
    missing = []
    for d in (agent_dir, claude_dir):
        for p in sorted(d.glob("*.md")):
            text = p.read_text(encoding="utf-8")
            if "nim_worker.py" not in text or "NIM_WORKER_SLOT" not in text or "Worker-first" not in text:
                missing.append(str(p.relative_to(ROOT)))
    formula = (agent_dir / "formula-analyst.md").read_text(encoding="utf-8")
    _report(
        "all_minecraft_story_agents_have_worker_first_block",
        not missing and "tools: Read, Write, Glob, Bash" in formula,
        ", ".join(missing),
    )
    _report(
        "claude_skill_mirror_synced_to_canonical_skills",
        all(
            (claude_dir / p.name).read_text(encoding="utf-8") == p.read_text(encoding="utf-8")
            for p in agent_dir.glob("*.md")
        )
        and (ROOT / ".claude/skills/minecraft-story/SKILL.md").read_text(encoding="utf-8")
            == (ROOT / "skills/minecraft-story/SKILL.md").read_text(encoding="utf-8"),
    )


def fixture_qwen_batched_all_sheets(tmp: Path) -> None:
    """Qwen audits ALL smoke sheets in <=4-image batches, thinks briefly with low effort + RPM budget, strict fail-closed batch JSON."""
    proj = tmp / "batchproj"
    (proj / "anim").mkdir(parents=True)
    (proj / "narration.md").write_text("# Batch Test\n\n```narration\n[01] One line.\n```\n", encoding="utf-8")
    audit = tmp / "smoke-batch"
    audit.mkdir(parents=True)
    sheet_names = ["sheet.png", "sheet_2.png", "sheet_3.png", "sheet_4.png", "sheet_5.png"]
    for name in sheet_names:
        (audit / name).write_bytes(b"fake")
    manifest = {
        "perSheet": 1,
        "sheets": sheet_names,
        "frames": [{"shotId": f"{i:02d}", "frame": 0, "file": f"shot_{i:02d}_f0.png"} for i in range(1, 6)],
    }
    (audit / "audit_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    orig_encode = nc._encode_sheet
    nc._encode_sheet = lambda p: ("ZmFrZQ==", 64, 64, 12)
    try:
        batches, summary = nc.build_batch_payloads("batchproj", proj, nc.DEFAULT_MODEL, audit_dir=audit, max_images=0)
        final_payload, _final_meta = nc.build_final_payload(
            "batchproj", proj, nc.DEFAULT_MODEL, [], audit_summary=summary
        )
    finally:
        nc._encode_sheet = orig_encode

    counts = [len(b["meta"]["images"]) for b in batches]
    _report(
        "critic_batches_all_sheets_at_max_four_images",
        summary["total_images"] == 5
        and summary["audited_all"] is True
        and counts == [4, 1]
        and all(c <= nc.MAX_IMAGES_PER_CALL <= 4 for c in counts)
        and batches[0]["expected_shots"] == {"01", "02", "03", "04"}
        and batches[1]["expected_shots"] == {"05"},
        f"summary={summary} counts={counts}",
    )
    batch_user_texts = [b["payload"]["messages"][1]["content"][0]["text"] for b in batches]
    final_system = final_payload["messages"][0]["content"]
    final_user_text = final_payload["messages"][1]["content"][0]["text"]
    _report(
        "critic_thinks_briefly_low_effort_and_is_rpm_budget_aware",
        all("chat_template_kwargs" not in b["payload"] for b in batches)
        and "chat_template_kwargs" not in final_payload
        and all(b["payload"].get("reasoning_effort") == "low" for b in batches)
        and final_payload.get("reasoning_effort") == "low"
        and all(b["payload"].get("max_tokens") == nc.BATCH_MAX_TOKENS == 6144 for b in batches)
        and final_payload.get("max_tokens") == nc.MAX_TOKENS == 8192
        and "THINK FIRST" in nc.BATCH_SYSTEM_PROMPT
        and "THINK FIRST" in nc.SYSTEM_PROMPT
        and "RPM" in nc.BATCH_SYSTEM_PROMPT
        and "RPM" in nc.SYSTEM_PROMPT
        and all("SHARED NIM RPM BUDGET" in t and "Last 60s calls" in t for t in batch_user_texts)
        and "SHARED NIM RPM BUDGET" in final_user_text
        and final_payload["messages"][1]["content"][0]["type"] == "text"
        and len(final_payload["messages"][1]["content"]) == 1,
        f"batch_keys={sorted(batches[0]['payload'])} final_keys={sorted(final_payload)}",
    )

    def env(obj: dict, finish: str = "stop") -> dict:
        return {"choices": [{"finish_reason": finish, "message": {"content": json.dumps(obj)}}], "usage": {}}

    good_batch = {
        "observations": [
            {"shot": s, "observation": "Hero stands beside the tall wooden gate at dawn."}
            for s in ("01", "02", "03", "04")
        ],
        "defects": [],
        "notes": [],
    }
    sheet_shots = batches[0]["shot_map"]
    parsed = nc.parse_batch_response(env(good_batch), expected_shots=set(batches[0]["expected_shots"]), sheet_shots=sheet_shots)
    _report(
        "critic_accepts_valid_batch_audit",
        len(parsed["observations"]) == 4 and parsed["defects"] == [],
        str(parsed)[:300],
    )

    def must_reject_batch(name: str, obj, finish: str = "stop", expected=None, sheet_map=None) -> None:
        try:
            nc.parse_batch_response(env(obj, finish), expected_shots=expected, sheet_shots=sheet_map)
            _report(name, False, "accepted; must fail closed")
        except nc.CriticError:
            _report(name, True)

    must_reject_batch("critic_batch_rejects_truncated", good_batch, finish="length",
                      expected=set(batches[0]["expected_shots"]), sheet_map=sheet_shots)
    missing_sheet = json.loads(json.dumps(good_batch))
    missing_sheet["observations"] = missing_sheet["observations"][:1]
    must_reject_batch("critic_batch_rejects_missing_sheet_coverage", missing_sheet,
                      expected=set(batches[0]["expected_shots"]), sheet_map=sheet_shots)
    invented = json.loads(json.dumps(good_batch))
    invented["observations"][0]["shot"] = "99"
    must_reject_batch("critic_batch_rejects_invented_shot", invented,
                      expected=set(batches[0]["expected_shots"]), sheet_map=sheet_shots)
    vague = json.loads(json.dumps(good_batch))
    vague["observations"][0]["observation"] = "looks good"
    must_reject_batch("critic_batch_rejects_vague_observation", vague,
                      expected=set(batches[0]["expected_shots"]), sheet_map=sheet_shots)
    no_defects_key = json.loads(json.dumps(good_batch))
    no_defects_key.pop("defects")
    must_reject_batch("critic_batch_requires_defects_list", no_defects_key,
                      expected=set(batches[0]["expected_shots"]), sheet_map=sheet_shots)

    merged = nc._merge_defects(
        [{"shot": "06", "issue": "Narration says hero holds warm bread but a thin dark stick prop appears instead.", "fix": "Use a bread model."}],
        [{"shot": "06", "issue": "Narration says hero holds warm bread but a thin dark stick prop appears instead of bread.", "fix": "Use a bread prop model and verify it renders."}],
        [{"shot": "STORY", "issue": "Below reference floor: missing vulnerability climax.", "fix": "Add identity climax."}],
    )
    _report(
        "critic_merges_near_duplicate_batch_and_final_defects",
        len(merged) == 2 and len(merged[0]["fix"]) > len("Use a bread model."),
        str(merged),
    )


def fixture_beatkit_and_gate_text_clip(tmp: Path) -> None:
    """BeatKit v4 compiler (template -> 0 FAIL / 0 WARN, noun/skin/abstract locks) + gate TEXT_CLIP/BELL/DOOR checks."""
    sys.path.insert(0, str(ROOT / "scripts"))
    sys.path.insert(0, str(ROOT / "scripts" / "mccheck"))
    import beatkit
    import preflight as pf
    import gate as mc_gate
    View = mc_gate.View

    # 1. Template compiles cleanly and passes preflight.check_project(strict_flag=True) with 0 FAIL / 0 WARN
    proj = tmp / "in-this-town-iron-golem-house"
    proj.mkdir(parents=True, exist_ok=True)
    tpl = (ROOT / "templates" / "beat_film_template.py").read_text(encoding="utf-8")
    tpl = tpl.replace("{{TITLE}}", "In This Town, Our Iron Golem Only Guards One House").replace("{{TOPIC}}", "in-this-town")
    (proj / "story.py").write_text(tpl, encoding="utf-8")
    film = beatkit.load_story_py(proj / "story.py")
    errs, warns = beatkit.compile_film(film, proj, register=False, run_builders=True)
    _report("beatkit_template_compiles_cleanly", not errs and not warns, f"errs={errs} warns={warns}")
    unfilled_fails, _ = pf.check_project(proj, strict_flag=True, pre_stage=True)
    _report(
        "beatkit_template_blocks_unfilled_plan_before_edit",
        any("PLAN_UNFILLED_PLACEHOLDER" in f for f in unfilled_fails)
        and any("REFERENCE_STUDY_THIN" in f for f in unfilled_fails),
        f"unfilled_fails={unfilled_fails}",
    )
    (proj / "PLAN.md").write_text(
        "# Episode Plan — In This Town, Our Iron Golem Only Guards One House\n\n"
        "## 1. Story Snapshot\n"
        "- **One-line premise:** A kid guards a crooked house beside a lonely iron golem.\n"
        "- **Setup -> Payoff:**\n"
        "  1. Bread shared early -> town shares bread back at sunrise.\n"
        "  2. Golem watches the door alone -> kid returns to stand guard beside him.\n\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/`: Borrowed 5-beat handoff and upright bright hero props.\n"
        "- `topics/in-this-town/reference/monster-village-part-1/` (`ANALYSIS.md`): Borrowed 2.55s median shot cadence and dusk/storm lighting progression.\n\n"
        "## 3. 6-Point Baseline Scorecard\n"
        "Total: 6/6\n\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- handoff bread: standing with loaf -> friend looks over -> reach forward -> walk close -> pass on word -> friend smiles -> bread stays held.\n\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    fails, pwarns = pf.check_project(proj, strict_flag=True, pre_stage=True)
    _report("beatkit_template_passes_preflight_strict", not fails and not pwarns, f"fails={fails} warns={pwarns}")

    # 2. Rejects missing narrated prop, duplicate cast skin, non-player crouch, and ran-without-motion
    bad_film = beatkit.BeatFilm(
        title="Bad Test",
        topic="in-this-town",
        premise="x",
        cost_act="y",
        payoff="z",
        cast={"hero": "itt_hero", "other": "itt_hero", "golem": "iron_golem"},
        scenes={"t": beatkit.SceneSpec("organic_village")},
        beats=[
            beatkit.Beat("In this town, the gate only opens for expected names.", "t", beatkit.react("golem", "crouch_player")),
            beatkit.Beat("I picked up warm bread and called my dog.", "t", beatkit.talk("hero")),
            beatkit.Beat("I ran all the way back to the bell.", "t", beatkit.stare("hero", "golem")),
        ],
    )
    berrs, bwarns = beatkit.validate_film(bad_film)
    joined_e = "\n".join(berrs)
    joined_w = "\n".join(bwarns)
    _report(
        "beatkit_blocks_skin_crouch_nouns_and_motion",
        all(tok in joined_e for tok in ("DUPLICATE_CAST_SKIN", "CROUCH_BAN", "MISSING_VISUAL_NOUN 'bread'", "MISSING_VISUAL_MOB 'wolf'", "MOTION_MISMATCH", "MISSING_VISUAL_NOUN 'bell'"))
        and "ABSTRACT_HOOK" in joined_w,
        f"errs={berrs} warns={bwarns}",
    )

    # 3. gate.py TEXT_CLIP catches cropped EXPECTED board and allows fully framed board
    board_spec = {"at": [10.0, 2.56, 0.05], "face": "+z", "text": "EXPECTED", "height": 0.42, "mode": "chalk"}
    iss_bad = mc_gate.Issues()
    # Shifted camera right so left side of EXPECTED clips off frame (reproduces CTED/XPECTED crop!)
    v_crop = View([12.2, 1.9, 5.2], [11.9, 2.2, 0.05], 44)
    mc_gate.check_text_and_prop_framing(iss_bad, {"texts": [board_spec]}, [(0, [12.2, 1.9, 5.2], v_crop), (10, [12.2, 1.9, 5.2], v_crop)], mc_gate.Tags([]))
    _report(
        "gate_catches_cropped_diegetic_text",
        any(i[1] == "TEXT_CLIP" and i[0] == "FAIL" for i in iss_bad.rows),
        str(iss_bad.rows),
    )

    iss_good = mc_gate.Issues()
    v_ok = View([10.0, 2.4, 8.8], [10.0, 2.4, 0.05], 50)
    mc_gate.check_text_and_prop_framing(iss_good, {"texts": [board_spec]}, [(0, [10.0, 2.4, 8.8], v_ok), (10, [10.0, 2.4, 8.8], v_ok)], mc_gate.Tags([]))
    _report("gate_accepts_framed_diegetic_text", not iss_good.rows, str(iss_good.rows))

    # 4. gate.py catches offscreen ringing bell and offscreen animating door
    iss_props = mc_gate.Issues()
    d_props = {
        "bells": [{"at": [25, 0, -2], "rings": [10, 22]}],
        "doors": [{"at": [-20, 0, -2], "hinge": "-x", "open": [[0, 0], [10, 1]]}],
    }
    mc_gate.check_text_and_prop_framing(iss_props, d_props, [(0, [0.0, 1.8, 8.0], View([0.0, 1.8, 8.0], [0.0, 1.2, 2.0], 48))], mc_gate.Tags([]))
    rules = {i[1] for i in iss_props.rows if i[0] == "FAIL"}
    _report("gate_catches_offscreen_bell_and_door", {"BELL_OFFSCREEN", "DOOR_OFFSCREEN"} <= rules, str(iss_props.rows))


    # 5. All 3 20k-24k hit source snapshots + autonomous baseline guide + no deprecated root handoff / maxCuts contradiction
    missing_refs = [
        rel for rel in (
            "topics/in-this-town/reference/monster-village-part-1/source/narration.md",
            "topics/in-this-town/reference/monster-village-part-1/source/scene1.tsx",
            "topics/in-this-town/reference/monster-village-part-1/ANALYSIS.md",
            "topics/in-this-town/reference/creeper-parents/source/narration.md",
            "topics/in-this-town/reference/creeper-parents/source/scene1.tsx",
            "topics/in-this-town/reference/creeper-parents/ANALYSIS.md",
            "topics/in-this-town/reference/enderman-parents/source/narration.md",
            "topics/in-this-town/reference/enderman-parents/source/scene1.tsx",
            "topics/in-this-town/reference/enderman-parents/ANALYSIS.md",
            "docs/AUTONOMOUS-BASELINE-GUIDE.md",
            "docs/archive/HANDOFF-NEXT-AGENT.md",
        )
        if not (ROOT / rel).is_file()
    ]
    _report(
        "hit_sources_archived_and_handoff_cleaned",
        not missing_refs and not (ROOT / "HANDOFF-NEXT-AGENT.md").exists(),
        f"missing={missing_refs}",
    )

    cam_choreo = (ROOT / "docs/retention/CAMERA-CHOREOGRAPHY.md").read_text(encoding="utf-8")
    _report(
        "camera_choreography_maxcuts_consistent",
        "maxCuts: 1" not in cam_choreo and "maxCuts: 3" in cam_choreo,
        "expected maxCuts: 3 without stale maxCuts: 1",
    )

    # 6. nim_critic classifies repeated HTTP 503 as CriticOfflineError (fast-fail), NOT silent pass or auth error
    import io
    import urllib.error
    import nim_critic as nc

    orig_req, orig_wait, orig_sleep = nc._request_once, nc._wait_rate_slot, nc.time.sleep
    calls = {"n": 0}
    try:
        def fake_503(_k, _p, _t):
            calls["n"] += 1
            raise urllib.error.HTTPError(nc.NIM_URL, 503, "Service Unavailable", {}, io.BytesIO(b"content safety screening is temporarily unavailable"))

        nc._request_once = fake_503
        nc._wait_rate_slot = lambda _ki: None
        nc.time.sleep = lambda _s: None
        got_offline = False
        try:
            nc.call_with_fallback(["dummy-key"], {"model": "x"}, 5.0)
        except nc.CriticOfflineError:
            got_offline = True
        _report("critic_503_fast_fails_as_offline", got_offline and calls["n"] == 3, f"got_offline={got_offline} calls={calls['n']}")

        calls["n"] = 0
        def fake_400(_k, _p, _t):
            calls["n"] += 1
            raise urllib.error.HTTPError(nc.NIM_URL, 400, "Bad Request", {}, io.BytesIO(b"bad payload"))

        nc._request_once = fake_400
        got_plain_err = False
        try:
            nc.call_with_fallback(["dummy-key"], {"model": "x"}, 5.0)
        except nc.CriticOfflineError:
            got_plain_err = False
        except nc.CriticError:
            got_plain_err = True
        _report("critic_400_remains_hard_critic_error", got_plain_err and calls["n"] == 1, f"got_plain_err={got_plain_err} calls={calls['n']}")
    finally:
        nc._request_once, nc._wait_rate_slot, nc.time.sleep = orig_req, orig_wait, orig_sleep

    # 7. nim_worker._log_worker_usage writes secret-free JSONL entry
    import nim_worker as nw
    orig_nw_root = nw.ROOT
    try:
        nw.ROOT = tmp
        nw._log_worker_usage(slot=1, profile="think", model="m", ok=True, elapsed_s=1.2, reasoning_tokens=50)
        lp = tmp / "out" / "nim-limits" / "worker-usage.jsonl"
        rec = json.loads(lp.read_text(encoding="utf-8").strip()) if lp.is_file() else {}
        _report(
            "worker_usage_log_is_secret_free",
            rec.get("slot") == 1 and rec.get("ok") is True and "nvapi" not in str(rec) and "key" not in rec,
            str(rec),
        )
    finally:
        nw.ROOT = orig_nw_root


def fixture_gary_upgrades_and_anti_monotony(tmp: Path) -> None:
    """Verify 8 new story props (valid fx textures), WORLD_MONOTONY, STATIC_MANNEQUIN_RUN, CALLBACK_MISSING, expanded noun/motion locks, autoColor captions, and compact Gary study."""
    _ = tmp
    sys.path.insert(0, str(ROOT / "scripts"))
    import beatkit
    import mc_fx_textures
    import prefabs

    valid_fx = set(mc_fx_textures.KEYS)
    prop_fns = [
        prefabs.visible_alarm_clock,
        prefabs.visible_bucket,
        prefabs.visible_paintbrush,
        prefabs.visible_frame,
        prefabs.visible_cake,
        prefabs.visible_lamp,
        prefabs.visible_plate,
        prefabs.visible_swing,
    ]
    bad_tex: list[str] = []
    for fn in prop_fns:
        spec = fn([1.0, 0.0, 2.0])
        if not spec.get("boxes") or not spec.get("tags") or not spec.get("path"):
            bad_tex.append(f"{fn.__name__}:missing_fields")
        for bx in spec["boxes"]:
            t = bx.get("tex")
            if t and t not in valid_fx:
                bad_tex.append(f"{fn.__name__}:{t}")
    _report("gary_story_props_valid_and_staged_textures", not bad_tex, str(bad_tex))

    slop_film = beatkit.BeatFilm(
        title="Slop Test",
        topic="in-this-town",
        premise="x",
        cost_act="y",
        payoff="z",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"only": beatkit.SceneSpec("organic_village")},
        setup_payoff=[],
        beats=[
            beatkit.Beat("In this town, nobody owns a bucket.", "only", beatkit.talk("hero")),
            beatkit.Beat("The alarm clock rang loudly.", "only", beatkit.talk("hero", to="friend")),
            beatkit.Beat("I held the cake up high.", "only", beatkit.stare("hero", "friend")),
            beatkit.Beat("I climbed the wall and threw a plate.", "only", beatkit.talk("hero")),
            beatkit.Beat("I looked at the lamp on the swing.", "only", beatkit.react("hero", "wave")),
            beatkit.Beat("I saw a photo in a frame with a paintbrush.", "only", beatkit.react("hero", "nod")),
            beatkit.Beat("A skeleton walked right past us.", "only", beatkit.react("hero", "shrug")),
            beatkit.Beat("We cheered all night.", "only", beatkit.cheer(["hero", "friend"])),
        ],
    )
    errs, _warns = beatkit.validate_film(slop_film)
    je = "\n".join(errs)
    expected_codes = (
        "WORLD_MONOTONY",
        "STATIC_MANNEQUIN_RUN",
        "CALLBACK_MISSING",
        "MISSING_VISUAL_NOUN 'alarm_clock'",
        "MISSING_VISUAL_NOUN 'cake'",
        "MISSING_VISUAL_NOUN 'plate'",
        "MISSING_VISUAL_NOUN 'lamp'",
        "MISSING_VISUAL_NOUN 'swing'",
        "MISSING_VISUAL_NOUN 'frame'",
        "MISSING_VISUAL_NOUN 'paintbrush'",
        "MISSING_VISUAL_MOB 'skeleton'",
        "MOTION_MISMATCH",
    )
    missing_codes = [c for c in expected_codes if c not in je]
    _report("beatkit_mechanical_gates_block_monotony_and_mismatch", not missing_codes, f"missing={missing_codes} errs={errs}")

    # Negation check: beat 01 says "nobody owns a bucket" (no negation regex directly before bucket? verify no crash / check real negation)
    neg_film = beatkit.BeatFilm(
        title="Neg Test",
        topic="in-this-town",
        premise="x",
        cost_act="y",
        payoff="z",
        cast={"hero": "itt_hero"},
        scenes={"a": beatkit.SceneSpec("organic_village"), "b": beatkit.SceneSpec("town_porch")},
        setup_payoff=[("lamp", "sun"), ("plate", "moon")],
        beats=[
            beatkit.Beat("In this town, there is no bucket anywhere.", "a", beatkit.react("hero", "wave")),
            beatkit.Beat("I held a blue bucket.", "b", beatkit.react("hero", "present"), props=["bucket"]),
            beatkit.Beat("I picked up a paintbrush.", "b", beatkit.pickup("hero", "paper"), props=["paintbrush"]),
        ],
    )
    nerrs, _nwarns = beatkit.validate_film(neg_film)
    _report("beatkit_negation_and_new_props_pass_cleanly", not nerrs, str(nerrs))

    cap_beat_ts = (ROOT / "src/minecraft/caption-beat.ts").read_text(encoding="utf-8")
    cap_tsx = (ROOT / "src/minecraft/Captions.tsx").read_text(encoding="utf-8")
    ref_ok = (ROOT / "topics/in-this-town/reference/gary-overslept/ANALYSIS.md").is_file()
    ref_readme = (ROOT / "topics/in-this-town/reference/README.md").read_text(encoding="utf-8")
    _report(
        "captions_autocolor_and_gary_reference_wired",
        "autoKeywordColor" in cap_beat_ts
        and "autoColor" in cap_tsx
        and ref_ok
        and "gary-overslept/ANALYSIS.md" in ref_readme,
    )


def fixture_amnesia_proof_worker_and_ratelimit(tmp: Path) -> None:
    """Verify cross-role RPM starvation fix, worker --plan/--status/exit-4 offline fallback, beatkit newcomer & multi-prop fixes, PLAN.md scaffolding, and laptop-idle doc alignment."""
    import io
    import time as _time
    import urllib.error
    import beatkit
    import new_short
    import nim_ratelimit as nrl
    import nim_worker as nw

    # 1. Cross-role starvation fix: 20 Qwen calls on slot 1 must NOT starve worker on slot 2!
    lim_dir = tmp / "nrl-cross-role"
    lim_dir.mkdir(parents=True, exist_ok=True)
    now = _time.time()
    seeded_state = {
        "version": 1,
        "keys": {
            "1": {"qwen": [now - 10.0 + i * 0.1 for i in range(20)]},
            "2": {},
        },
        "cooldowns": {},
    }
    (lim_dir / "state.json").write_text(json.dumps(seeded_state), encoding="utf-8")
    waited = nrl.acquire("worker", 2, state_dir=lim_dir)
    st = nrl.status(state_dir=lim_dir)
    _report(
        "ratelimit_qwen_on_slot1_does_not_starve_worker_on_slot2",
        waited < 0.5
        and st["slot_counts"].get(1) == 20
        and st["slot_counts"].get(2) == 1
        and st["role_counts"].get("qwen") == 20
        and st["role_counts"].get("worker") == 1
        and st["worker_total_remaining"] == 23
        and st["qwen_total_remaining"] == 5
        and "nvapi-" not in json.dumps(st).lower(),
        f"waited={waited} st={st}",
    )

    # Hard per-key ceiling still blocks combined roles on slot 1 once slot 1 reaches KEY_RPM_HARD=28.
    orig_sleep = nrl.time.sleep
    slept = {"n": 0}
    try:
        cap_dir = tmp / "nrl-hard-cap"
        cap_dir.mkdir(parents=True, exist_ok=True)
        now2 = _time.time()
        cap_state = {
            "version": 1,
            "keys": {
                "1": {
                    "qwen": [now2 - 5.0 + i * 0.05 for i in range(21)],
                    "worker": [now2 - 5.0 + i * 0.05 for i in range(7)],
                }
            },
            "cooldowns": {},
        }
        (cap_dir / "state.json").write_text(json.dumps(cap_state), encoding="utf-8")

        class _StopSleep(Exception):
            pass

        def fake_sleep(_secs: float) -> None:
            slept["n"] += 1
            raise _StopSleep()

        nrl.time.sleep = fake_sleep
        blocked = False
        try:
            nrl.acquire("worker", 1, state_dir=cap_dir)
        except _StopSleep:
            blocked = True
        _report(
            "ratelimit_hard_per_key_28_still_enforced_across_roles",
            blocked and slept["n"] == 1,
            f"blocked={blocked} slept={slept['n']}",
        )
    finally:
        nrl.time.sleep = orig_sleep

    # 2. nim_worker --plan injection + truncation cap + WorkerOfflineError classification
    plan_p = tmp / "PLAN.md"
    plan_p.write_text("# Test Plan\n" + ("goal " * 3000), encoding="utf-8")
    ctx_p = tmp / "ctx.txt"
    ctx_p.write_text("CTX_MARKER", encoding="utf-8")
    msgs = nw.build_messages("Check story", plan_file=str(plan_p), context_files=[str(ctx_p)])
    user_body = msgs[1]["content"]
    _report(
        "worker_plan_injected_before_context_and_capped",
        "PROJECT PLAN:" in user_body
        and "CONTEXT:" in user_body
        and user_body.index("PROJECT PLAN:") < user_body.index("CONTEXT:")
        and "truncated" in user_body
        and len(user_body) < 12000,
        f"len={len(user_body)}",
    )

    no_key_offline = False
    try:
        nw.resolve_slot([], 0)
    except nw.WorkerOfflineError:
        no_key_offline = True
    slot_missing_offline = False
    try:
        nw.resolve_slot(["only-one"], 2)
    except nw.WorkerOfflineError:
        slot_missing_offline = True
    _report(
        "worker_missing_key_or_slot_raises_offline",
        no_key_offline and slot_missing_offline,
        f"no_key={no_key_offline} slot_missing={slot_missing_offline}",
    )

    orig_req, orig_acq, orig_pen, orig_wsleep = nw.request_once, nw.nrl.acquire, nw.nrl.penalize, nw.time.sleep
    wcalls = {"n": 0}
    try:
        nw.nrl.acquire = lambda _r, _s: 0.0
        nw.nrl.penalize = lambda _s, _d: None
        nw.time.sleep = lambda _s: None

        def fake_w503(_k, _p, _t):
            wcalls["n"] += 1
            raise urllib.error.HTTPError(nw.NIM_URL, 503, "Service Unavailable", {}, io.BytesIO(b"down"))

        nw.request_once = fake_w503
        got_503_offline = False
        try:
            nw.call_worker("dummy", 1, {"model": "x"}, max_attempts=4)
        except nw.WorkerOfflineError:
            got_503_offline = True
        _report(
            "worker_503_fast_fails_as_offline_in_two_calls",
            got_503_offline and wcalls["n"] == 2,
            f"offline={got_503_offline} calls={wcalls['n']}",
        )

        wcalls["n"] = 0
        def fake_w429(_k, _p, _t):
            wcalls["n"] += 1
            raise urllib.error.HTTPError(nw.NIM_URL, 429, "Too Many Requests", {}, io.BytesIO(b"rate limited"))

        nw.request_once = fake_w429
        got_429_offline = False
        try:
            nw.call_worker("dummy", 1, {"model": "x"}, max_attempts=2)
        except nw.WorkerOfflineError:
            got_429_offline = True
        _report("worker_429_exhaustion_raises_offline", got_429_offline and wcalls["n"] == 2)

        wcalls["n"] = 0
        def fake_w400(_k, _p, _t):
            wcalls["n"] += 1
            raise urllib.error.HTTPError(nw.NIM_URL, 400, "Bad Request", {}, io.BytesIO(b"bad"))

        nw.request_once = fake_w400
        got_400_plain = False
        try:
            nw.call_worker("dummy", 1, {"model": "x"}, max_attempts=2)
        except nw.WorkerOfflineError:
            got_400_plain = False
        except nw.WorkerError:
            got_400_plain = True
        _report("worker_400_stays_hard_worker_error", got_400_plain and wcalls["n"] == 1)
    finally:
        nw.request_once, nw.nrl.acquire, nw.nrl.penalize, nw.time.sleep = orig_req, orig_acq, orig_pen, orig_wsleep

    # 3. BeatKit newcomer mid-scene bug fix + multi-prop X offset fix
    film_new = beatkit.BeatFilm(
        title="Newcomer Props Test",
        topic="in-this-town",
        premise="x",
        cost_act="y",
        payoff="z",
        cast={"hero": "itt_hero", "newcomer": "itt_girl"},
        scenes={"a": beatkit.SceneSpec("organic_village"), "b": beatkit.SceneSpec("town_porch")},
        setup_payoff=[("lamp", "dawn"), ("bucket", "well")],
        beats=[
            beatkit.Beat("In this town, I carry a lamp and a bucket.", "a", beatkit.walk("hero"), props=["lamp", "bucket"]),
            beatkit.Beat("I talked to a friend in the lane.", "a", beatkit.talk("hero", to="newcomer")),
            beatkit.Beat("I ran home.", "b", beatkit.run("hero")),
        ],
    )
    ak_code = beatkit._generate_autokey_py("newcomer-props-test", film_new)
    _report(
        "beatkit_newcomer_not_assigned_prev_and_props_offset",
        'if \'hero\' in _d["figs"]: _d["figs"][\'hero\']["at"] = "prev"' in ak_code
        and 'if \'newcomer\' in _d["figs"]: _d["figs"][\'newcomer\']["at"] = "prev"' not in ak_code
        and '- 0.41' in ak_code
        and '+ 0.45' in ak_code,
        ak_code[:1200],
    )

    # 4. PLAN_TEMPLATE scaffolding (never overwrites existing PLAN.md)
    pdir = tmp / "plan-scaffold"
    pdir.mkdir(parents=True, exist_ok=True)
    beatkit._write_plan_template(pdir, "Sample Film", "in-this-town")
    plan_txt = (pdir / "PLAN.md").read_text(encoding="utf-8")
    (pdir / "PLAN.md").write_text("KEEP_ME", encoding="utf-8")
    new_short.write_plan_template(pdir, "Overwrite Attempt", "in-this-town")
    _report(
        "plan_template_scaffolds_and_preserves_existing",
        "Sample Film" in plan_txt
        and "plan-scaffold" in plan_txt
        and "NIM_WORKER_OFFLINE" in plan_txt
        and "skip_qwen=true" in plan_txt
        and (pdir / "PLAN.md").read_text(encoding="utf-8") == "KEEP_ME",
    )

    # 5. Doc alignment: no laptop-render contradictions in skill docs & new_short.py; exit-4 fallback present
    skill_md = (ROOT / "skills/minecraft-story/SKILL.md").read_text(encoding="utf-8")
    rules_md = (ROOT / "skills/minecraft-story/RULES.md").read_text(encoding="utf-8")
    new_short_py = (ROOT / "scripts/new_short.py").read_text(encoding="utf-8")
    agents_md = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    wf_md = (ROOT / "docs/retention/DIRECTOR-WORKER-WORKFLOW.md").read_text(encoding="utf-8")
    mini_md = (ROOT / "skills/mini-worker/SKILL.md").read_text(encoding="utf-8")
    _report(
        "docs_laptop_idle_plan_first_and_self_critique_aligned",
        "npm run tts" not in skill_md
        and "npm run smoke -- <slug>" not in skill_md
        and "npm run smoke -- <slug>" not in rules_md
        and "npm run smoke -- {cid}" not in new_short_py
        and "PLAN.md" in agents_md
        and "NIM_WORKER_OFFLINE" in agents_md
        and "skip_qwen=true" in agents_md
        and "PLAN.md" in wf_md
        and "skip_qwen=true" in wf_md
        and "PLAN.md" in mini_md
        and "NIM_WORKER_OFFLINE" in mini_md,
    )


def fixture_second_inspect_fixes(tmp: Path) -> None:
    """Regression suite for round-2 inspect fixes: slot-aware status/cooldown routing, 429 fast-fail, BeatKit grounding/aliases/expr/prop spacing, CI Qwen default, and topic README alignment."""
    import io
    import os
    import re
    import subprocess
    import time as _time
    import urllib.error
    import beatkit
    import nim_critic as nc
    import nim_ratelimit as nrl
    import nim_worker as nw

    now = _time.time()
    # 1. --status reports COOLING_DOWN (exit 4) when pinned slot 1 hits worker cap (8/8) or both keys hit hard cap (28/28).
    st_dir1 = tmp / "nrl-slot1-cap"
    st_dir1.mkdir(parents=True, exist_ok=True)
    (st_dir1 / "state.json").write_text(json.dumps({
        "version": 1,
        "keys": {"1": {"worker": [now - 5 + i * 0.1 for i in range(8)]}, "2": {}},
        "cooldowns": {},
    }), encoding="utf-8")
    env1 = dict(os.environ, NIM_LIMIT_STATE_DIR=str(st_dir1), NIM_WORKER_SLOT="1", NVIDIA_API_KEY="k1", NVIDIA_API_KEY_2="k2")
    r1 = subprocess.run([sys.executable, str(ROOT / "scripts/nim_worker.py"), "--status"], env=env1, capture_output=True, text=True)
    _report(
        "worker_status_slot1_capped_reports_cooling_down",
        r1.returncode == 4 and "COOLING_DOWN" in r1.stdout and "worker_remaining=0" in r1.stdout,
        f"rc={r1.returncode} out={r1.stdout.strip()}",
    )

    st_dir2 = tmp / "nrl-both-hard-cap"
    st_dir2.mkdir(parents=True, exist_ok=True)
    (st_dir2 / "state.json").write_text(json.dumps({
        "version": 1,
        "keys": {
            "1": {"qwen": [now - 5 + i * 0.05 for i in range(28)]},
            "2": {"qwen": [now - 5 + i * 0.05 for i in range(28)]},
            "3": {"qwen": [now - 5 + i * 0.05 for i in range(28)]},
        },
        "cooldowns": {},
    }), encoding="utf-8")
    env2 = dict(os.environ, NIM_LIMIT_STATE_DIR=str(st_dir2), NVIDIA_API_KEY="k1", NVIDIA_API_KEY_2="k2", NVIDIA_API_KEY_3="k3")
    env2.pop("NIM_WORKER_SLOT", None)
    r2 = subprocess.run([sys.executable, str(ROOT / "scripts/nim_worker.py"), "--status"], env=env2, capture_output=True, text=True)
    _report(
        "worker_status_both_hard_capped_reports_cooling_down",
        r2.returncode == 4 and "COOLING_DOWN" in r2.stdout and "worker_remaining=0" in r2.stdout,
        f"rc={r2.returncode} out={r2.stdout.strip()}",
    )

    # 2. resolve_slot skips a cooling-down key and fast-fails pinned cooldown > 15s.
    st_dir3 = tmp / "nrl-cd-route"
    st_dir3.mkdir(parents=True, exist_ok=True)
    (st_dir3 / "state.json").write_text(json.dumps({
        "version": 1,
        "keys": {"1": {"worker": [now - 5]}, "2": {"worker": [now - 5 + i * 0.1 for i in range(5)]}},
        "cooldowns": {"1": now + 45.0},
    }), encoding="utf-8")
    orig_env_dir = os.environ.get("NIM_LIMIT_STATE_DIR")
    os.environ["NIM_LIMIT_STATE_DIR"] = str(st_dir3)
    try:
        picked, _ = nw.resolve_slot(["k1", "k2"], 0)
        pinned_offline = False
        try:
            nw.resolve_slot(["k1", "k2"], 1)
        except nw.WorkerOfflineError:
            pinned_offline = True
        _report(
            "worker_resolve_slot_skips_cooldown_and_fast_fails_pinned",
            picked == 2 and pinned_offline,
            f"picked={picked} pinned_offline={pinned_offline}",
        )
    finally:
        if orig_env_dir is None:
            os.environ.pop("NIM_LIMIT_STATE_DIR", None)
        else:
            os.environ["NIM_LIMIT_STATE_DIR"] = orig_env_dir

    # 3. call_worker caps Retry-After penalty at 60s and fast-fails immediately without sleeping.
    orig_req, orig_acq, orig_pen, orig_wsleep = nw.request_once, nw.nrl.acquire, nw.nrl.penalize, nw.time.sleep
    recorded = {"calls": 0, "penalties": [], "sleeps": []}
    try:
        nw.nrl.acquire = lambda _r, _s: 0.0
        nw.nrl.penalize = lambda s, d: recorded["penalties"].append((s, d))
        nw.time.sleep = lambda s: recorded["sleeps"].append(s)

        def fake_huge_ra(_k, _p, _t):
            recorded["calls"] += 1
            raise urllib.error.HTTPError(nw.NIM_URL, 429, "Too Many Requests", {"Retry-After": "120"}, io.BytesIO(b"limit"))

        nw.request_once = fake_huge_ra
        got_off = False
        try:
            nw.call_worker("dummy", 1, {"model": "x"}, max_attempts=4)
        except nw.WorkerOfflineError:
            got_off = True
        _report(
            "worker_huge_retry_after_fast_fails_and_caps_penalty",
            got_off and recorded["calls"] == 1 and not recorded["sleeps"] and recorded["penalties"] == [(1, 60.0)],
            str(recorded),
        )
    finally:
        nw.request_once, nw.nrl.acquire, nw.nrl.penalize, nw.time.sleep = orig_req, orig_acq, orig_pen, orig_wsleep

    # 4. nim_critic 429 retries are capped at 3 per key, penalize exhausted key 1, and fall through to key 2.
    c_orig = (nc._request_once, nc._wait_rate_slot, nc.time.sleep, nc.nrl.penalize)
    c_rec = {"keys": [], "pen": []}
    try:
        def fake_c429(key, _p, _t):
            c_rec["keys"].append(key)
            if key == "k1":
                raise urllib.error.HTTPError(nc.NIM_URL, 429, "Too Many Requests", {}, io.BytesIO(b"busy"))
            return {"choices": [{"finish_reason": "stop", "message": {"content": "{}"}}]}

        nc._request_once = fake_c429
        nc._wait_rate_slot = lambda _ki: None
        nc.time.sleep = lambda _s: None
        nc.nrl.penalize = lambda s, d: c_rec["pen"].append((s, d))
        _resp, ki = nc.call_with_fallback(["k1", "k2"], {"model": "x"}, 5.0)
        _report(
            "critic_429_caps_retries_penalizes_and_falls_back_to_key2",
            ki == 1 and c_rec["keys"] == ["k1", "k1", "k1", "k2"] and len(c_rec["pen"]) == 3 and c_rec["pen"][-1][0] == 1,
            str(c_rec),
        )
    finally:
        nc._request_once, nc._wait_rate_slot, nc.time.sleep, nc.nrl.penalize = c_orig

    # 5. BeatKit fixes: aliases accepted, expr/target/to preserved, grounded table_top in all 6 scenes, non-overlapping props.
    alias_film = beatkit.BeatFilm(
        title="Alias And Expr",
        topic="in-this-town",
        premise="x",
        cost_act="y",
        payoff="z",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"a": beatkit.SceneSpec("organic_village"), "b": beatkit.SceneSpec("town_porch")},
        setup_payoff=[("loaf", "dawn"), ("plate", "cake")],
        beats=[
            beatkit.Beat("In this town, I carry a loaf of bread.", "a", beatkit.pickup("hero", "loaf")),
            beatkit.Beat("I grabbed an iron sword and a fish.", "a", beatkit.pickup("hero", "iron_sword"), props=["cod"]),
            beatkit.Beat("I held a warm lantern while sad.", "b", beatkit.talk("hero", expr="sad"), props=["soul_lantern"]),
            beatkit.Beat("I walked toward my friend.", "b", beatkit.walk("hero", to="friend", expr="worried")),
            beatkit.Beat("I ran past a plate and a cake.", "b", beatkit.run("hero", expr="scared"), props=["plate", "cake"]),
            beatkit.Beat("I waved at my friend.", "b", beatkit.react("hero", "wave", target="friend")),
        ],
    )
    aerrs, _ = beatkit.validate_film(alias_film)
    ak = beatkit._generate_autokey_py("alias-and-expr", alias_film)
    m_plate = re.search(r'visible_plate\(\[spots_all\["b"\]\.get\("table_top", .+?\[0\] ([+-]) ([\d.]+),', ak)
    m_cake = re.search(r'visible_cake\(\[spots_all\["b"\]\.get\("table_top", .+?\[0\] ([+-]) ([\d.]+),', ak)
    px = (float(m_plate.group(2)) * (-1 if m_plate.group(1) == "-" else 1)) if m_plate else None
    cx = (float(m_cake.group(2)) * (-1 if m_cake.group(1) == "-" else 1)) if m_cake else None
    min_sep = (beatkit.PROP_WIDTHS["plate"] + beatkit.PROP_WIDTHS["cake"]) / 2.0
    _report(
        "beatkit_aliases_expr_target_and_non_overlapping_props",
        not aerrs
        and '"expr": \'sad\'' in ak
        and '"expr": \'worried\'' in ak
        and '"expr": \'scared\'' in ak
        and "look='friend'" in ak
        and '"look": \'friend\'' in ak
        and "prop-03-soul-lantern" in ak
        and "prop-03-soul_lantern" not in ak
        and px is not None
        and cx is not None
        and abs(cx - px) >= min_sep + 0.1,
        f"errs={aerrs} px={px} cx={cx} min_sep={min_sep}",
    )

    grounded_ok = (
        beatkit.DEFAULT_SPOTS["organic_village"]["table_top"][1] == 0.0
        and beatkit.DEFAULT_SPOTS["cavern_village"]["table_top"][1] == 0.0
        and beatkit.DEFAULT_SPOTS["smp_spawn"]["table_top"][1] == 0.0
        and beatkit.DEFAULT_SPOTS["house_interior"]["table_top"] == [36.0, 1.0, -1.5]
        and beatkit.DEFAULT_SPOTS["storytime_bedroom"]["table_top"] == [2.0, 1.0, -1.5]
        and beatkit.DEFAULT_SPOTS["storytime_bedroom"]["desk_top"] == [-1.5, 1.0, 0.5]
    )
    _report("beatkit_default_table_top_grounded_in_all_scenes", grounded_ok, str({k: v["table_top"] for k, v in beatkit.DEFAULT_SPOTS.items()}))

    # 6. CI workflow defaults draft passes to 0 NIM RPM & topic READMEs have no local laptop smoke/tts contradictions.
    wf_yml = (ROOT / ".github/workflows/render-chunked-tts.yml").read_text(encoding="utf-8")
    _report(
        "ci_audit_only_skips_qwen_by_default",
        "run_qwen:" in wf_yml and "if: ${{ !inputs.skip_qwen && (!inputs.audit_only || inputs.run_qwen) }}" in wf_yml,
    )
    bad_topic_docs = []
    for rel in (
        "topics/explainer/README.md",
        "topics/server-lore/README.md",
        "topics/in-this-town/README.md",
        "topics/story-time/README.md",
    ):
        txt = (ROOT / rel).read_text(encoding="utf-8")
        if "npm run smoke --" in txt or "npm run tts --" in txt or "npm run stage --" in txt:
            bad_topic_docs.append(rel)
    _report("topic_readmes_aligned_with_laptop_idle_rule", not bad_topic_docs, str(bad_topic_docs))


def fixture_round3_fixes(tmp: Path) -> None:
    """Regression suite for round-3 fixes: bounded acquire wait, worker/critic timeout handling, BeatKit prev refacing & table overflow spill, PLAN.md CLI scaffolding."""
    import io
    import os
    import re
    import subprocess
    import time as _time
    import urllib.error
    import beatkit
    import new_short
    import nim_critic as nc
    import nim_ratelimit as nrl
    import nim_worker as nw
    import preflight

    # 1. nim_ratelimit.acquire bounded wait: free slot succeeds with max_wait_s=0; saturated slot fast-fails with 0 sleeps; negative rejected.
    free_dir = tmp / "nrl-free"
    free_dir.mkdir(parents=True, exist_ok=True)
    w_free = nrl.acquire("worker", 1, state_dir=free_dir, max_wait_s=0.0)
    _report("ratelimit_free_slot_succeeds_with_zero_max_wait", w_free == 0.0, f"waited={w_free}")

    neg_err = False
    try:
        nrl.acquire("worker", 1, state_dir=free_dir, max_wait_s=-1.0)
    except ValueError:
        neg_err = True
    _report("ratelimit_negative_max_wait_rejected", neg_err)

    sat_dir = tmp / "nrl-sat"
    sat_dir.mkdir(parents=True, exist_ok=True)
    now = _time.time()
    (sat_dir / "state.json").write_text(json.dumps({
        "version": 1,
        "keys": {"1": {"worker": [now - 2.0 + i * 0.05 for i in range(8)]}},
        "cooldowns": {},
    }), encoding="utf-8")
    orig_sleep = nrl.time.sleep
    sleep_calls = {"n": 0}
    try:
        nrl.time.sleep = lambda _s: sleep_calls.__setitem__("n", sleep_calls["n"] + 1)
        timed_out = False
        try:
            nrl.acquire("worker", 1, state_dir=sat_dir, max_wait_s=15.0)
        except nrl.RateLimitTimeoutError:
            timed_out = True
        _report(
            "ratelimit_acquire_fast_fails_when_wait_exceeds_max_wait",
            timed_out and sleep_calls["n"] == 0,
            f"timed_out={timed_out} sleeps={sleep_calls['n']}",
        )
    finally:
        nrl.time.sleep = orig_sleep

    # Confirm state.json was NOT polluted with a 9th worker entry after timeout.
    sat_st = nrl.status(state_dir=sat_dir)
    _report("ratelimit_timeout_does_not_record_call", sat_st["slot_counts"].get(1) == 8, str(sat_st))

    # 2. nim_worker.call_worker passes max_wait_s and turns RateLimitTimeoutError into WorkerOfflineError (exit 4).
    orig_acq, orig_req = nw.nrl.acquire, nw.request_once
    seen_kw = {}
    try:
        def fake_timeout_acq(_role, _slot, *, max_wait_s=None):
            seen_kw["max_wait_s"] = max_wait_s
            raise nrl.RateLimitTimeoutError("wait > 15s")

        nw.nrl.acquire = fake_timeout_acq
        nw.request_once = lambda *_a, **_k: (_ for _ in ()).throw(AssertionError("should not call API"))
        got_offline = False
        try:
            nw.call_worker("dummy", 1, {"model": "x"})
        except nw.WorkerOfflineError:
            got_offline = True
        _report(
            "worker_rate_limit_timeout_raises_offline_with_bound",
            got_offline and seen_kw.get("max_wait_s") == nw.WORKER_MAX_WAIT_S,
            f"offline={got_offline} seen={seen_kw}",
        )
    finally:
        nw.nrl.acquire, nw.request_once = orig_acq, orig_req

    # 3. nim_critic.call_with_fallback falls back on key 1 timeout and fails closed (CriticError, NOT CriticOfflineError) if all keys time out.
    c_orig = (nc._request_once, nc._wait_rate_slot)
    try:
        def fake_wait_k1(ki):
            if ki == 0:
                raise nrl.RateLimitTimeoutError("key1 saturated")

        nc._wait_rate_slot = fake_wait_k1
        nc._request_once = lambda key, _p, _t: {"key": key}
        resp, ki = nc.call_with_fallback(["k1", "k2"], {"model": "x"}, 5.0)
        fallback_ok = (ki == 1 and resp["key"] == "k2")

        nc._wait_rate_slot = lambda _ki: (_ for _ in ()).throw(nrl.RateLimitTimeoutError("all saturated"))
        all_fail_closed = False
        try:
            nc.call_with_fallback(["k1", "k2"], {"model": "x"}, 5.0)
        except nc.CriticOfflineError:
            all_fail_closed = False
        except nc.CriticError:
            all_fail_closed = True
        _report(
            "critic_rate_limit_timeout_falls_back_then_fails_closed",
            fallback_ok and all_fail_closed,
            f"fallback_ok={fallback_ok} all_fail_closed={all_fail_closed}",
        )
    finally:
        nc._request_once, nc._wait_rate_slot = c_orig

    # 4. BeatKit prev-reused facing recomputation: talk/handoff/stare/reveal_up produce 0 HEAD_TWIST warnings and 0 backward-reach errors.
    prev_film = beatkit.BeatFilm(
        title="Prev Reface E2E",
        topic="in-this-town",
        premise="A kid guards one glowing lantern when a wolf crosses the lane.",
        cost_act="She drops her lantern at the porch door to block the dark.",
        payoff="Her friend brings warm bread beside the well at dawn.",
        cast={"hero": "itt_hero", "friend": "itt_girl", "vill": "villager_farmer"},
        scenes={"lane": beatkit.SceneSpec("organic_village"), "porch": beatkit.SceneSpec("town_porch")},
        setup_payoff=[("lantern", "dawn"), ("bread", "feast")],
        beats=[
            beatkit.Beat("In this town, a lantern locks the night outside.", "lane", beatkit.talk("hero", to="friend"), props=["lantern"]),
            beatkit.Beat("My friend walked past me.", "lane", beatkit.walk("friend", dst="center")),
            beatkit.Beat("I held my bread and spoke.", "lane", beatkit.talk("hero", to="friend"), props=["bread"]),
            beatkit.Beat("The baker stared straight at me.", "lane", beatkit.stare("vill", "hero")),
            beatkit.Beat("I kicked the door open.", "porch", beatkit.open_door("hero", kick=True)),
            beatkit.Beat("My friend asked what broke.", "porch", beatkit.talk("friend", to="hero")),
            beatkit.Beat("I handed her the bread.", "porch", beatkit.handoff("hero", "friend", "bread")),
            beatkit.Beat("We talked quietly side by side.", "porch", beatkit.talk("hero", to="friend")),
            beatkit.Beat("I talked to the baker outside.", "lane", beatkit.talk("hero", to="vill")),
            beatkit.Beat("Everyone cheered together.", "lane", beatkit.cheer(["hero", "friend", "vill"])),
        ],
    )
    proj_r = tmp / "projects" / "prev-reface-e2e"
    p_errs, p_warns = beatkit.compile_film(prev_film, proj_r, register=False, run_builders=True)
    (proj_r / "PLAN.md").write_text(
        "# Plan\n## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/`: Applied upright prop handoffs and framing variety.\n"
        "- `topics/in-this-town/reference/monster-village-part-1/` (`ANALYSIS.md`): Applied 2.55s median shot cadence and dusk/storm lighting progression.\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "## 4. 7-Step Key-Verb Action Plan\n- handoff: hold prop -> look over -> reach -> contact -> switch -> react -> keep held.\n",
        encoding="utf-8",
    )
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        pf_fails, pf_warns = preflight.check_project(proj_r, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    ht_warns = [w for w in pf_warns if "HEAD_TWIST" in w]
    non_asset_fails = [f for f in pf_fails if "missing audio file" not in f and "HOOK_NO_TWIST" not in f]
    _report(
        "beatkit_prev_reface_zero_head_twist_and_handoff_clean",
        not p_errs and not ht_warns and not non_asset_fails,
        f"compile={p_errs} ht_warns={ht_warns} fails={non_asset_fails}",
    )

    # Direct Z-axis behind-actor case: front actor must turn to ~+-180° instead of twisting neck at 0°.
    ak_prev = (proj_r / "anim" / "build_autokey.py").read_text(encoding="utf-8")
    ns: dict = {"__file__": str(proj_r / "anim" / "build_autokey.py")}
    exec(compile(ak_prev.split("def build_autokey")[0], "<reface>", "exec"), ns)
    z_figs = {"front": {"at": "prev", "facing": 0.0, "look": "back"}, "back": {"at": "prev", "facing": 0.0, "look": "front"}}
    ns["_reface_pair"](z_figs, "front", "back", {"front": [0.0, 0.0, 4.0], "back": [0.0, 0.0, 1.0]})
    _report(
        "beatkit_reface_pair_handles_z_axis_behind_actor",
        abs(abs(z_figs["front"]["facing"]) - 180.0) < 1.0 and abs(z_figs["back"]["facing"]) < 1.0,
        str(z_figs),
    )

    # 5. Wide multi-prop combos spill safely onto floor y=0.0 on narrow 2-block tables with TABLE_PROP_OVERFLOW warning.
    wide_film = beatkit.BeatFilm(
        title="Wide Props Test",
        topic="in-this-town",
        premise="A frame and swing guard the room.",
        cost_act="She sets the swing beside the table.",
        payoff="They hang the frame together.",
        cast={"hero": "itt_hero"},
        scenes={
            "room": beatkit.SceneSpec("house_interior"),
            "bed": beatkit.SceneSpec("storytime_bedroom"),
            "porch": beatkit.SceneSpec("town_porch"),
        },
        setup_payoff=[("frame", "wall"), ("swing", "yard")],
        beats=[
            beatkit.Beat("In this town, every frame guards a swing.", "room", beatkit.react("hero", "wave"), props=["frame", "swing"]),
            beatkit.Beat("A vase sat by the frame and swing.", "bed", beatkit.react("hero", "nod"), props=["frame", "swing", "vase"]),
            beatkit.Beat("A plate sat beside a cake.", "porch", beatkit.react("hero", "present"), props=["plate", "cake"]),
        ],
    )
    w_errs, w_warns = beatkit.validate_film(wide_film)
    w_ak = beatkit._generate_autokey_py("wide-props-test", wide_film)
    _aklines = w_ak.splitlines()
    def _shot_line(sid_):
        for _i, _ln in enumerate(_aklines):
            if "_add_shot(sb," in _ln and f"'{sid_}'" in _ln:
                return _ln
        return ""
    b01_line = _shot_line("01")
    b02_line = _shot_line("02")
    b03_line = _shot_line("03")
    _report(
        "beatkit_wide_props_spill_to_floor_on_narrow_tables",
        not w_errs
        and any("[01] TABLE_PROP_OVERFLOW" in w for w in w_warns)
        and any("[02] TABLE_PROP_OVERFLOW" in w for w in w_warns)
        and not any("[03] TABLE_PROP_OVERFLOW" in w for w in w_warns)
        and "visible_frame(spots_all[\"room\"].get(\"table_top\"" in b01_line
        and "visible_swing([spots_all[\"room\"].get(\"table_top\"" in b01_line
        and ", 0.0, spots_all[\"room\"].get(\"table_top\"" in b01_line
        and "visible_swing([spots_all[\"bed\"].get(\"table_top\"" in b02_line
        and ", 0.0, spots_all[\"bed\"].get(\"table_top\"" in b02_line
        and "visible_vase([spots_all[\"bed\"].get(\"table_top\"" in b02_line
        and ", 0.0, spots_all[\"porch\"]" not in b03_line,
        f"errs={w_errs} warns={w_warns}\nb01={b01_line}\nb02={b02_line}\nb03={b03_line}",
    )

    # 6. CLI scaffolding check: both new_short.py and beatkit.py new create PLAN.md (isolated fake ROOT).
    fake_root = tmp / "fake-repo"
    (fake_root / "projects").mkdir(parents=True)
    (fake_root / "src").mkdir(parents=True)
    (fake_root / "templates").symlink_to(ROOT / "templates")
    (fake_root / "scripts").symlink_to(ROOT / "scripts")
    (fake_root / "src" / "Root.tsx").write_text("export const Root = () => (\n  <>\n  </>\n);\n", encoding="utf-8")
    ns_orig_root, bk_orig_root, orig_argv = new_short.ROOT, beatkit.ROOT, sys.argv
    try:
        new_short.ROOT = fake_root
        sys.argv = ["new_short.py", "Scaffold Alpha", "--topic", "in-this-town"]
        new_short.main()
        beatkit.ROOT = fake_root
        sys.argv = ["beatkit.py", "new", "Scaffold Beta", "--topic", "in-this-town"]
        beatkit.main()
    finally:
        new_short.ROOT, beatkit.ROOT, sys.argv = ns_orig_root, bk_orig_root, orig_argv
    p_alpha = fake_root / "projects" / "scaffold-alpha" / "PLAN.md"
    p_beta = fake_root / "projects" / "scaffold-beta" / "PLAN.md"
    _report(
        "cli_new_short_and_beatkit_new_scaffold_plan_md",
        p_alpha.is_file()
        and "Scaffold Alpha" in p_alpha.read_text(encoding="utf-8")
        and p_beta.is_file()
        and "Scaffold Beta" in p_beta.read_text(encoding="utf-8"),
    )

    # 7. AGENTS.md & new_short.py align with render-chunked-tts.yml (run_qwen default false on audit_only=true).
    agents_txt = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    ns_txt = (ROOT / "scripts" / "new_short.py").read_text(encoding="utf-8")
    _report(
        "agents_and_new_short_aligned_with_run_qwen_default",
        "skips Qwen automatically unless `run_qwen=true`" in agents_txt
        and "audit_only=true, skip_qwen=true" not in agents_txt
        and "-f audit_only=true -f skip_qwen=true" not in ns_txt,
    )


def fixture_round4_review_fixes(tmp: Path) -> None:
    """Regression suite for adversarial review fixes: newcomer/prev collision separation, alias prop dedup,
    widest-first table spill + clear floor dz, open_chest jump/chest_at, non-finite/bool max_wait_s,
    concurrent flock contention, critic 503->timeout fail-closed, and missing autokey.json preflight safety."""
    import math as _math
    import subprocess
    import time as _time
    import urllib.error
    import beatkit
    import nim_critic as nc
    import nim_ratelimit as nrl
    import preflight

    # 1. BeatKit newcomer/prev collision separation across talk/handoff/stare/reveal_up/defend.
    coll_ok = True
    coll_details = []
    for label, cast, b1, b2 in [
        ("talk_r", {"hero": "itt_hero", "friend": "itt_girl"}, beatkit.run("hero", dst="right"), beatkit.talk("hero", to="friend")),
        ("talk_rev", {"hero": "itt_hero", "friend": "itt_girl"}, beatkit.run("friend", dst="left"), beatkit.talk("hero", to="friend")),
        ("handoff", {"hero": "itt_hero", "friend": "itt_girl"}, beatkit.run("hero", dst="right"), beatkit.handoff("hero", "friend", "bread")),
        ("stare", {"hero": "itt_hero", "friend": "itt_girl"}, beatkit.run("hero", dst="right"), beatkit.stare("hero", "friend")),
        ("reveal_up", {"hero": "itt_hero", "friend": "itt_girl"}, beatkit.run("hero", dst="right"), beatkit.reveal_up("hero", "friend")),
        ("defend", {"hero": "itt_hero", "enemy": "zombie"}, beatkit.talk("enemy"), beatkit.defend("hero", ["enemy"])),
    ]:
        props = ["bread"] if label == "handoff" else []
        film = beatkit.BeatFilm(
            title=f"Sep {label}", topic="in-this-town", premise="x", cost_act="y", payoff="z",
            cast=cast,
            scenes={"lane": beatkit.SceneSpec("organic_village")},
            setup_payoff=[("bread", "a"), ("lantern", "b")],
            beats=[
                beatkit.Beat("First beat.", "lane", b1),
                beatkit.Beat("Second beat with bread." if props else "Second beat.", "lane", b2, props=props),
                beatkit.Beat("Third beat.", "lane", beatkit.react("hero", "wave")),
            ],
        )
        proj = tmp / f"sep-{label}"
        errs, _ = beatkit.compile_film(film, proj, register=False, run_builders=True)
        ak = json.loads((proj / "anim" / "autokey.json").read_text(encoding="utf-8"))
        figs = ak["shots"]["02"]["figs"]
        ids = list(cast.keys())
        pa, pb = figs[ids[0]]["at"], figs[ids[1]]["at"]
        dist = _math.hypot(pa[0] - pb[0], pa[2] - pb[2])
        has_facing = isinstance(figs[ids[0]].get("facing"), (int, float)) and isinstance(figs[ids[1]].get("facing"), (int, float))
        if errs or dist < 1.2 or not has_facing:
            coll_ok = False
            coll_details.append(f"{label}: errs={errs} dist={dist:.2f} figs={figs}")
    _report("beatkit_separates_newcomer_from_prev_actor_and_refaces", coll_ok, "; ".join(coll_details))

    # 2. BeatKit alias deduplication for active props and pickup action items.
    alias_dedup_film = beatkit.BeatFilm(
        title="Alias Dedup", topic="in-this-town", premise="x", cost_act="y", payoff="z",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"room": beatkit.SceneSpec("house_interior")},
        setup_payoff=[("bread", "a"), ("frame", "b")],
        beats=[
            beatkit.Beat("I grabbed a loaf of bread by a frame and cake.", "room", beatkit.pickup("hero", "loaf"), props=["bread", "frame", "cake"]),
            beatkit.Beat("I spoke about bread.", "room", beatkit.talk("hero", to="friend"), props=["bread", "loaf"]),
            beatkit.Beat("I waved by a frame.", "room", beatkit.react("hero", "wave"), props=["frame", "picture"]),
        ],
    )
    ap0 = beatkit._active_beat_props(alias_dedup_film.beats[0])
    ap1 = beatkit._active_beat_props(alias_dedup_film.beats[1])
    ap2 = beatkit._active_beat_props(alias_dedup_film.beats[2])
    _report(
        "beatkit_active_props_dedupes_aliases_and_action_item",
        ap0 == ["frame", "cake"] and ap1 == ["bread"] and ap2 == ["frame"],
        f"ap0={ap0} ap1={ap1} ap2={ap2}",
    )

    # 3. Widest-first spill keeps small vase on table and spills wide swing onto clear floor (z=1.1 in bedroom/interior).
    sv_placements, sv_warn = beatkit._layout_beat_props(["swing", "vase"], "storytime_bedroom")
    sv_map = {name: on_fl for name, _dx, on_fl in sv_placements}
    _report(
        "beatkit_spill_puts_widest_prop_on_clear_floor",
        sv_warn is not None and sv_map == {"vase": False, "swing": True} and beatkit.FLOOR_SPILL_DZ >= 2.4,
        f"map={sv_map} dz={beatkit.FLOOR_SPILL_DZ} warn={sv_warn}",
    )

    # 4. open_chest(jump=True) emits raw.chests (not props) at open-air chest_at and passes preflight --strict cleanly.
    chest_film = beatkit.BeatFilm(
        title="Chest Jump E2E", topic="in-this-town",
        premise="A kid finds a glowing lantern inside a chest.",
        cost_act="She leaps over the chest to hide the key.",
        payoff="Her friend brings bread beside the well.",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"lane": beatkit.SceneSpec("organic_village"), "room": beatkit.SceneSpec("house_interior")},
        setup_payoff=[("key", "chest"), ("bread", "well")],
        beats=[
            beatkit.Beat("In this town, a lantern guards the lane.", "lane", beatkit.talk("hero", to="friend"), props=["lantern"]),
            beatkit.Beat("I picked up a key.", "lane", beatkit.pickup("hero", "key"), props=["key"]),
            beatkit.Beat("We entered the room.", "room", beatkit.talk("hero", to="friend")),
            beatkit.Beat("I opened the chest.", "room", beatkit.open_chest("hero", jump=True)),
        ],
    )
    proj_c = tmp / "projects" / "chest-jump-e2e"
    ce, _ = beatkit.compile_film(chest_film, proj_c, register=False, run_builders=True)
    (proj_c / "PLAN.md").write_text(
        "# Plan\n## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/`: Applied open-air chest action and persistent open lid state.\n"
        "- `topics/in-this-town/reference/creeper-parents/` (`ANALYSIS.md`): Applied 2.03s median shot pacing and physical action comedy.\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "## 4. 7-Step Key-Verb Action Plan\n- open chest: approach -> crouch -> reach lid -> flip open -> peek inside -> react -> lid stays open.\n",
        encoding="utf-8",
    )
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        cf, cw = preflight.check_project(proj_c, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    non_audio_cf = [f for f in cf if "missing audio file" not in f and "HOOK_NO_TWIST" not in f]
    _report(
        "beatkit_open_chest_jump_uses_raw_chests_and_clears_nightstand",
        not ce and not non_audio_cf and not [w for w in cw if "HEAD_TWIST" in w],
        f"ce={ce} cf={non_audio_cf} cw={cw}",
    )

    # 5. nim_ratelimit.acquire rejects NaN, inf, bool max_wait_s and bool slot.
    r4_dir = tmp / "nrl-invalid"
    r4_dir.mkdir(parents=True, exist_ok=True)
    rejected = 0
    for bad_mw in (float("nan"), float("inf"), float("-inf"), True, False):
        try:
            nrl.acquire("worker", 1, state_dir=r4_dir, max_wait_s=bad_mw)
        except ValueError:
            rejected += 1
    bool_slot_err = False
    try:
        nrl.acquire("worker", True, state_dir=r4_dir, max_wait_s=1.0)  # type: ignore[arg-type]
    except ValueError:
        bool_slot_err = True
    _report("ratelimit_rejects_nonfinite_and_bool_bounds", rejected == 5 and bool_slot_err, f"rejected={rejected} bool_slot={bool_slot_err}")

    # 6. Concurrent 2-process flock contention: exactly 1 acquires slot 8, the other times out cleanly with zero state corruption.
    c_dir = tmp / "nrl-conc"
    c_dir.mkdir(parents=True, exist_ok=True)
    now = _time.time()
    (c_dir / "state.json").write_text(json.dumps({
        "version": 1, "keys": {"1": {"worker": [now - 2.0 + i * 0.05 for i in range(7)]}}, "cooldowns": {}
    }), encoding="utf-8")
    child = "\n".join([
        "import sys",
        f"sys.path.insert(0, {str(ROOT / 'scripts')!r})",
        "from pathlib import Path",
        "import nim_ratelimit as nrl",
        "try:",
        f"    nrl.acquire('worker', 1, state_dir=Path({str(c_dir)!r}), max_wait_s=1.0)",
        "    print('OK')",
        "except nrl.RateLimitTimeoutError:",
        "    print('TIMEOUT')",
    ])
    p1 = subprocess.Popen([sys.executable, "-c", child], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    p2 = subprocess.Popen([sys.executable, "-c", child], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    o1, _ = p1.communicate(timeout=10)
    o2, _ = p2.communicate(timeout=10)
    outcomes = sorted([o1.strip(), o2.strip()])
    _report(
        "ratelimit_concurrent_flock_single_winner_clean_timeout",
        p1.returncode == 0 and p2.returncode == 0 and outcomes == ["OK", "TIMEOUT"] and nrl.status(state_dir=c_dir)["slot_counts"].get(1) == 8,
        f"outcomes={outcomes} counts={nrl.status(state_dir=c_dir)['slot_counts']}",
    )

    # 7. nim_critic fails closed (CriticError, NOT CriticOfflineError) if key 1 hit 503 and fallback key 2 timed out on rate limit.
    c_orig = (nc._request_once, nc._wait_rate_slot, nc.time.sleep)
    try:
        nc.time.sleep = lambda _s: None
        def fake_wait(ki):
            if ki == 1:
                raise nrl.RateLimitTimeoutError("key2 saturated")
        nc._wait_rate_slot = fake_wait
        def fake_503(_k, _p, _t):
            raise urllib.error.HTTPError(nc.NIM_URL, 503, "Service Unavailable", hdrs=None, fp=None)  # type: ignore[arg-type]
        nc._request_once = fake_503
        got_fail_closed = False
        try:
            nc.call_with_fallback(["k1", "k2"], {"model": "x"}, 5.0)
        except nc.CriticOfflineError:
            got_fail_closed = False
        except nc.CriticError:
            got_fail_closed = True
        _report("critic_503_then_fallback_rate_timeout_fails_closed", got_fail_closed)
    finally:
        nc._request_once, nc._wait_rate_slot, nc.time.sleep = c_orig

    # 8. preflight.check_project does not crash with UnboundLocalError when anim/autokey.json is missing.
    no_ak = tmp / "no-autokey"
    (no_ak / "anim").mkdir(parents=True, exist_ok=True)
    (no_ak / "narration.md").write_text("# Test\n\n```narration\n[01] Hello world.\n```\n", encoding="utf-8")
    (no_ak / "sound.json").write_text(json.dumps({"film": "no-autokey", "music": {"track": "assets/music/InThisTownMusic.aac", "sections": []}, "beds": [], "sfx": []}), encoding="utf-8")
    (no_ak / "anim" / "project.json").write_text(json.dumps({"slug": "no-autokey", "topic": "in-this-town"}), encoding="utf-8")
    preflight.ROOT = tmp
    try:
        pf_ok = True
        try:
            preflight.check_project(no_ak, strict_flag=True, pre_stage=True)
        except UnboundLocalError:
            pf_ok = False
    finally:
        preflight.ROOT = orig_root
    _report("preflight_missing_autokey_no_unbound_local_error", pf_ok)


def fixture_framework_anti_mismatch_upgrades(tmp: Path) -> None:
    """Verify homograph noun disambiguation, INVALID_AT_WORD, BELL_SILENCE_MISMATCH, SKY_TIME_MISMATCH,
    NARRATION_CONTRADICTION, RAIN_MISSING, REPEAT_ACTION_SPAM, BeatKit crowd spacing/handoff reach/near bell/
    in-hand held props/somber walk/word-boundary card, door_open_peek zero yellow peek, preflight O(N) &
    ACTOR_OVERLAP/HANDOFF_TOO_FAR/STORY_PY_DRIFT/PEEK_GLOW_BAN, and ship_check DRAFT review blocking."""
    import math as _math
    import beatkit
    import preflight
    import ship_check
    from prefabs import door_open_peek

    # 1. Homograph verbs/adjectives do NOT falsely require visible_ring/visible_rose_bush/visible_swing/visible_paintbrush/visible_key
    homo_film = beatkit.BeatFilm(
        title="Homograph Check",
        topic="in-this-town",
        premise="A bell rings at dawn when the sun rose.",
        cost_act="She pulled the bell rope outside.",
        payoff="The bell rings out over the town.",
        cast={"hero": "itt_hero"},
        scenes={"sq": beatkit.SceneSpec("organic_village", sky="day"), "po": beatkit.SceneSpec("town_porch", sky="day")},
        setup_payoff=[("bell", "dawn"), ("door", "home")],
        beats=[
            beatkit.Beat("In this town, the bell only rings for travelers.", "sq", beatkit.ring_bell("hero")),
            beatkit.Beat("The sun rose slowly over the hill.", "sq", beatkit.react("hero", "look_up")),
            beatkit.Beat("The door swings open wide in the breeze.", "po", beatkit.open_door("hero")),
            beatkit.Beat("I brushed past the wall on a key moment.", "po", beatkit.walk("hero", dst="center")),
            beatkit.Beat("I held a gold ring in my hand.", "po", beatkit.react("hero", "hold_close"), props=["ring"]),
            beatkit.Beat("I saw a rose by the well.", "sq", beatkit.react("hero", "happy"), props=["rose"]),
        ],
    )
    herrs, _ = beatkit.validate_film(homo_film)
    _report("beatkit_homographs_no_false_positive_nouns", not herrs, f"errs={herrs}")

    # Real noun 'ring' / 'rose' still required when NOT a verb!
    req_film = beatkit.BeatFilm(
        title="Real Noun Req",
        topic="in-this-town",
        premise="A ring and rose matter.",
        cost_act="She hides the ring.",
        payoff="She keeps the rose.",
        cast={"hero": "itt_hero"},
        scenes={"sq": beatkit.SceneSpec("organic_village", sky="day"), "po": beatkit.SceneSpec("town_porch", sky="day")},
        setup_payoff=[("ring", "hand"), ("rose", "well")],
        beats=[
            beatkit.Beat("In this town, a gold ring never lies.", "sq", beatkit.react("hero", "wave")),
            beatkit.Beat("She picked a red rose.", "po", beatkit.react("hero", "nod")),
            beatkit.Beat("She saw the ring.", "sq", beatkit.react("hero", "sad")),
        ],
    )
    rerrs, _ = beatkit.validate_film(req_film)
    _report(
        "beatkit_real_ring_and_rose_nouns_still_required",
        any("MISSING_VISUAL_NOUN 'ring'" in e for e in rerrs) and any("MISSING_VISUAL_NOUN 'rose'" in e for e in rerrs),
        f"errs={rerrs}",
    )

    # 2. INVALID_AT_WORD, BELL_SILENCE_MISMATCH, SKY_TIME_MISMATCH, NARRATION_CONTRADICTION, RAIN_MISSING, REPEAT_ACTION_SPAM
    bad_meta = beatkit.BeatFilm(
        title="Meta Bugs",
        topic="in-this-town",
        premise="A silent bell at night.",
        cost_act="She grabs a loaf.",
        payoff="It rings.",
        cast={"hero": "itt_hero"},
        scenes={"day_sq": beatkit.SceneSpec("organic_village", sky="day"), "po": beatkit.SceneSpec("town_porch", sky="night")},
        setup_payoff=[("bell", "rings"), ("loaf", "shared")],
        beats=[
            beatkit.Beat("In this town, the bell stays silent.", "day_sq", beatkit.ring_bell("hero")),
            beatkit.Beat("So every single night, the bell stays silent.", "day_sq", beatkit.ring_bell("hero")),
            beatkit.Beat("I grabbed a warm loaf from the oven.", "day_sq", beatkit.pickup("hero", "loaf", at="bread"), props=["bread"]),
            beatkit.Beat("A girl in a torn coat waited outside.", "po", beatkit.react("hero", "worried")),
            beatkit.Beat("She had no coat in the pouring rain.", "po", beatkit.react("hero", "sad")),
            beatkit.Beat("I rang the bell again.", "day_sq", beatkit.ring_bell("hero")),
            beatkit.Beat("The bell swung again.", "day_sq", beatkit.ring_bell("hero")),
            beatkit.Beat("The bell echoed again.", "day_sq", beatkit.ring_bell("hero")),
        ],
    )
    merrs, mwarns = beatkit.validate_film(bad_meta)
    me_j, mw_j = "\n".join(merrs), "\n".join(mwarns)
    _report(
        "beatkit_catches_at_word_silence_sky_contra_rain_spam",
        all(k in me_j for k in ("BELL_SILENCE_MISMATCH", "SKY_TIME_MISMATCH", "INVALID_AT_WORD 'bread'"))
        and 'Did you mean at="loaf"?' in me_j
        and all(k in mw_j for k in ("NARRATION_CONTRADICTION", "RAIN_MISSING", "REPEAT_ACTION_SPAM")),
        f"errs={merrs}\nwarns={mwarns}",
    )

    # Reverse alias suggestions for INVALID_AT_WORD (including underscore canonicals & PROP_BUILDER_MAP siblings)
    at_alias_film = beatkit.BeatFilm(
        title="At Alias Hints",
        topic="in-this-town",
        premise="Aliases guide weak models.",
        cost_act="She drops the sword.",
        payoff="She keeps the poppy.",
        cast={"hero": "itt_hero"},
        scenes={"a": beatkit.SceneSpec("organic_village", sky="day")},
        setup_payoff=[("sword", "poppy"), ("frame", "soup")],
        beats=[
            beatkit.Beat("In this town, she drew a sword.", "a", beatkit.pickup("hero", "sword", at="@iron_sword")),
            beatkit.Beat("I picked a bright poppy.", "a", beatkit.pickup("hero", "poppy", at="flower")),
            beatkit.Beat("I hung a frame beside a photo.", "a", beatkit.pickup("hero", "letter", at="picture"), props=["frame"]),
            beatkit.Beat("I ate hot soup alone.", "a", beatkit.pickup("hero", "bread", at="missing"), props=["bread"]),
            beatkit.Beat("She lifted a loaf in silence.", "a", beatkit.pickup("hero", "loaf", at="bread+2")),
            beatkit.Beat("Two warm loaves cooled nearby.", "a", beatkit.pickup("hero", "bread", at="bread")),
            beatkit.Beat("Red poppies bloomed outside.", "a", beatkit.pickup("hero", "flower", at="flower")),
            beatkit.Beat("More poppies lined the path.", "a", beatkit.pickup("hero", "poppy", at="poppy")),
        ],
    )
    aa_errs, _ = beatkit.validate_film(at_alias_film)
    aa_by_bid = {e[:4]: e for e in aa_errs if "INVALID_AT_WORD" in e}
    _report(
        "beatkit_invalid_at_word_suggests_spoken_aliases",
        'Did you mean at="sword"?' in aa_by_bid.get("[01]", "")
        and 'Did you mean at="poppy"?' in aa_by_bid.get("[02]", "")
        and 'Did you mean at="frame" or at="photo"?' in aa_by_bid.get("[03]", "")
        and "Did you mean" not in aa_by_bid.get("[04]", "")
        and 'Did you mean at="loaf"?' in aa_by_bid.get("[05]", "")
        and 'Did you mean at="loaves"?' in aa_by_bid.get("[06]", "")
        and 'Did you mean at="poppies"?' in aa_by_bid.get("[07]", "")
        and 'Did you mean at="poppies"?' in aa_by_bid.get("[08]", ""),
        f"aa_errs={aa_errs}",
    )

    # Contradiction skipped when a loss verb ("lost") bridges the beats
    loss_film = beatkit.BeatFilm(
        title="Loss OK",
        topic="in-this-town",
        premise="A coat lost in storm.",
        cost_act="She gave her coat.",
        payoff="She gets a new one.",
        cast={"hero": "itt_hero"},
        scenes={"a": beatkit.SceneSpec("organic_village"), "b": beatkit.SceneSpec("town_porch", sky="night")},
        setup_payoff=[("coat", "warm"), ("rain", "calm")],
        beats=[
            beatkit.Beat("In this town, she wore a torn coat.", "a", beatkit.react("hero", "wave")),
            beatkit.Beat("She lost it, so now she has no coat.", "b", beatkit.react("hero", "sad")),
            beatkit.Beat("We shared warmth indoors.", "a", beatkit.react("hero", "happy")),
        ],
    )
    _le, lw = beatkit.validate_film(loss_film)
    _report("beatkit_contradiction_allows_loss_verb", not any("NARRATION_CONTRADICTION" in w for w in lw), str(lw))

    # 3. BeatKit compilation: 7-actor crowd zero overlap, bell near hero + silent rings=[], handoff <= 2.2m,
    #    held item in hand (ZERO dead hold/bite/present!), somber walk has no bounce, word-boundary card truncation
    crowd_film = beatkit.BeatFilm(
        title="Crowd Bell Handoff",
        topic="in-this-town",
        premise="A bell stays silent until a traveler gets bread.",
        cost_act="Hero walks out and hands her bread.",
        payoff="The whole town welcomes her.",
        cast={
            "hero": "itt_hero", "dad": "itt_dad", "traveler": "itt_girl",
            "n-a": "villager_farmer", "n-b": "villager_librarian", "n-c": "villager_butcher", "t-kid": "villager_kid",
        },
        scenes={"sq": beatkit.SceneSpec("organic_village", sky="day"), "nt": beatkit.SceneSpec("organic_village", sky="night")},
        setup_payoff=[("bell", "rings"), ("bread", "shared")],
        beats=[
            beatkit.Beat("In this town, the bell stays silent all morning long.", "sq", beatkit.ring_bell("hero", silent=True), props=["rope"]),
            beatkit.Beat("A girl in a torn coat stumbles through the pouring rain toward our bakery windows.", "nt", beatkit.walk("traveler", dst="center", src="left"), actors=["traveler"], mood="tense", rain=True),
            beatkit.Beat("I hold warm bread out to her.", "nt", beatkit.react("hero", "present"), actors=["hero", "traveler"], props=["bread"], mood="tense", rain=True),
            beatkit.Beat("Dad hands her a warm loaf of bread.", "sq", beatkit.handoff("dad", "traveler", "bread"), actors=["hero", "dad", "traveler"], props=["bread"]),
            beatkit.Beat("The whole town comes out with warm lanterns to cheer beside us.", "sq", beatkit.walk("n-a", dst="right", src="left"), actors=["hero", "dad", "traveler", "n-a", "n-b", "n-c", "t-kid"], props=["lantern"], mood="hope"),
        ],
    )
    proj_cb = tmp / "projects" / "crowd-bell-e2e"
    ce, cw = beatkit.compile_film(crowd_film, proj_cb, register=False, run_builders=True)
    ak_cb = json.loads((proj_cb / "anim" / "autokey.json").read_text(encoding="utf-8"))
    s1 = ak_cb["shots"]["01"]
    bell_at = s1["raw"]["bells"][0]["at"]
    hero_at = s1["figs"]["hero"]["at"]
    bell_dist = _math.hypot(bell_at[0] - hero_at[0], bell_at[2] - hero_at[2])
    s1_subj_has_bell = any(isinstance(t, dict) and isinstance(t.get("at"), list) for t in ((s1.get("compose") or {}).get("see") or []))
    s2 = ak_cb["shots"]["02"]
    s2_has_bounce = any(a.get("kind") == "bounce" for a in (s2["acts"].get("traveler") or []))
    s3 = ak_cb["shots"]["03"]
    s3_held = bool(s3["raw"].get("held")) and any(p.get("heldBy") == "hero" for p in (s3.get("props") or []))
    s3_hero_acts = {a.get("kind") for a in (s3["acts"].get("hero") or [])}
    s3_real_act = ("palms" in s3_hero_acts) and ("lift" not in s3_hero_acts) and not (s3_hero_acts & {"hold", "bite", "present"})
    s4 = ak_cb["shots"]["04"]
    dp_g, dp_r = s4["figs"]["dad"]["at"], s4["figs"]["traveler"]["at"]
    handoff_d = _math.hypot(dp_g[0] - dp_r[0], dp_g[2] - dp_r[2])
    s4_giver_acts = {a.get("kind") for a in (s4["acts"].get("dad") or [])}
    s4_real_handoff = "reach" in s4_giver_acts and "present" not in s4_giver_acts
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        cbf, _cbw = preflight.check_project(proj_cb, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    overlap_fails = [f for f in cbf if "ACTOR_OVERLAP" in f or "HANDOFF_TOO_FAR" in f or "BELL_SILENCE_MISMATCH" in f]
    s2_py = (proj_cb / "anim" / "build_autokey.py").read_text(encoding="utf-8")
    s2_line = s2_py.split("# [02]")[1].split("_add_shot(sb")[1].splitlines()[0]
    card_ok = ("card='tense: " in s2_line) and ("...'" in s2_line) and ("...'" not in s2_line.replace("...'", "") or "our...'" not in s2_line) and ("towa'" not in s2_line)
    _report(
        "beatkit_crowd_bell_handoff_held_walk_card_clean",
        not ce
        and s1["raw"]["bells"][0]["rings"] == []
        and bell_dist <= 3.0
        and s1_subj_has_bell
        and not s2_has_bounce
        and card_ok
        and s3_held
        and s3_real_act
        and handoff_d <= 2.2
        and s4_real_handoff
        and not overlap_fails,
        f"ce={ce} bell_d={bell_dist:.2f} subj_bell={s1_subj_has_bell} bounce={s2_has_bounce} card_ok={card_ok} held={s3_held} s3_acts={s3_hero_acts} ho_d={handoff_d:.2f} s4_acts={s4_giver_acts} fails={overlap_fails}",
    )

    # 3b. Interior voxel awareness + act["who"] lead_holder + real eat/bite/cradle/happy_tears acts + "@word" handoff timing
    int_film = beatkit.BeatFilm(
        title="Interior Crowd And Holder",
        topic="in-this-town",
        premise="A traveler eats bread inside a tiny bakery while a bell hangs beside them.",
        cost_act="Dad walks over and hands her bread.",
        payoff="She eats and smiles indoors.",
        cast={
            "hero": "itt_hero", "dad": "itt_dad", "traveler": "itt_girl",
            "n-a": "villager_farmer", "n-b": "villager_librarian", "n-c": "villager_butcher",
        },
        scenes={"bk": beatkit.SceneSpec("house_interior", sky="day"), "sq": beatkit.SceneSpec("organic_village", sky="day")},
        setup_payoff=[("bell", "inside"), ("bread", "shared")],
        beats=[
            beatkit.Beat("In this town, the bell stays silent indoors.", "bk", beatkit.ring_bell("hero", silent=True), props=["rope"]),
            beatkit.Beat("She bites into the warm loaf and smiles.", "bk", beatkit.react("traveler", "happy"), actors=["hero", "dad", "traveler"], props=["bread"]),
            beatkit.Beat("She cradles the warm loaf in both arms.", "bk", beatkit.react("traveler", "happy_tears"), actors=["hero", "traveler"], props=["bread"]),
            beatkit.Beat("Everyone gathers inside the tiny warm room.", "bk", beatkit.react("hero", "wave"), actors=["hero", "dad", "traveler", "n-a", "n-b", "n-c"]),
            beatkit.Beat("Dad walks across and hands her warm bread.", "sq", beatkit.walk("dad", dst="far_left", src="left"), actors=["hero", "dad", "traveler"], props=["bread"]),
            beatkit.Beat("He brings the warm bread straight to her.", "sq", beatkit.handoff("dad", "traveler", "bread", at="bread"), actors=["hero", "dad", "traveler"], props=["bread"]),
            beatkit.Beat("Two newcomers hand bread beside the crowd.", "bk", beatkit.handoff("n-a", "n-b", "bread"), actors=["hero", "n-a", "n-b"], props=["bread"]),
        ],
    )
    proj_in = tmp / "projects" / "interior-holder-e2e"
    ie, _iw = beatkit.compile_film(int_film, proj_in, register=False, run_builders=True)
    ak_in = json.loads((proj_in / "anim" / "autokey.json").read_text(encoding="utf-8"))
    ibell = ak_in["shots"]["01"]["raw"]["bells"][0]["at"]
    ibell_clear_of_table = not (ibell[0] in (35, 36) and ibell[2] == -2)
    i2_held = ak_in["shots"]["02"]["raw"].get("held") or {}
    i2_acts_t = {a.get("kind") for a in (ak_in["shots"]["02"]["acts"].get("traveler") or [])}
    i3_acts_t = {a.get("kind") for a in (ak_in["shots"]["03"]["acts"].get("traveler") or [])}
    i4_figs = ak_in["shots"]["04"]["figs"]
    i4_in_room = all(
        28.5 <= v["at"][0] <= 38.5 and -4.5 <= v["at"][2] <= 3.5
        for v in i4_figs.values() if isinstance(v.get("at"), list)
    )
    i6_items = ak_in["shots"]["06"]["raw"].get("items") or []
    i6_f_resolved = bool(i6_items) and isinstance(i6_items[0].get("pickup", {}).get("f"), int) and i6_items[0]["pickup"]["f"] >= 15
    i7_figs = ak_in["shots"]["07"]["figs"]
    i7_pts = [v["at"] for v in i7_figs.values() if isinstance(v.get("at"), list)]
    i7_clear = len(i7_pts) >= 2 and all(
        _math.hypot(i7_pts[a][0] - i7_pts[b][0], i7_pts[a][2] - i7_pts[b][2]) >= 0.8
        for a in range(len(i7_pts)) for b in range(a + 1, len(i7_pts))
    )
    # Also verify ring-next-to-bell + contrast bell silence + 'took' loss verb
    edge_film = beatkit.BeatFilm(
        title="Edge Cases",
        topic="in-this-town",
        premise="A gold ring beside a bell.",
        cost_act="He took her coat.",
        payoff="Tonight it rings for me.",
        cast={"hero": "itt_hero"},
        scenes={"sq": beatkit.SceneSpec("organic_village", sky="day"), "nt": beatkit.SceneSpec("organic_village", sky="night")},
        setup_payoff=[("ring", "kept"), ("bell", "rung")],
        beats=[
            beatkit.Beat("In this town, he dropped a gold ring beside the bell.", "sq", beatkit.ring_bell("hero")),
            beatkit.Beat("It never rings for strangers. Tonight it rings for me.", "nt", beatkit.ring_bell("hero")),
            beatkit.Beat("He took her warm coat in the hallway.", "sq", beatkit.react("hero", "wave")),
            beatkit.Beat("She shivered with no coat outside.", "nt", beatkit.react("hero", "sad")),
        ],
    )
    ee, ew = beatkit.validate_film(edge_film)
    _report(
        "beatkit_interior_walls_bell_holder_eat_handoff_edges",
        not ie
        and ibell_clear_of_table
        and "traveler" in i2_held and "hero" not in i2_held
        and {"lift", "nod"}.issubset(i2_acts_t) and "bite" not in i2_acts_t and "hold" not in i2_acts_t
        and "patChest" in i3_acts_t and "hold" not in i3_acts_t
        and i4_in_room
        and i6_f_resolved
        and i7_clear
        and any("MISSING_VISUAL_NOUN 'ring'" in e for e in ee)
        and not any("BELL_SILENCE_MISMATCH" in e for e in ee)
        and not any("NARRATION_CONTRADICTION" in w for w in ew),
        f"ie={ie} ibell={ibell} i2_held={i2_held} i2_acts={i2_acts_t} i3_acts={i3_acts_t} i4_in={i4_in_room} i6_items={i6_items} i7_pts={i7_pts} ee={ee} ew={ew}",
    )

    # 4. door_open_peek never emits neon-yellow 'peek'; town_torch_rescue emits 'reach' (never dead 1p 'present')
    from prefabs import town_torch_rescue
    dp = door_open_peek([1, 0, -3], [1.0, 0.0, -1.5])
    ttr = town_torch_rescue("hero", [[0, 0, 4], [2, 0, 4]], target_pos=[3, 1, 4])
    _report(
        "door_open_peek_no_yellow_peek_act",
        all(a.get("kind") != "peek" for a in dp["acts"])
        and any(a.get("kind") == "reach" for a in ttr["acts"]["hero"])
        and all(a.get("kind") != "present" for a in ttr["acts"]["hero"]),
        f"dp={dp['acts']} ttr={ttr['acts']}",
    )

    # 5. preflight catches ACTOR_OVERLAP, PEEK_GLOW_BAN, STORY_PY_DRIFT, BELL_SILENCE_MISMATCH, SKY_TIME_MISMATCH, HANDOFF_TOO_FAR (and does NOT duplicate per shot!)
    proj_pf = tmp / "projects" / "pf-anti-mismatch"
    (proj_pf / "sets").mkdir(parents=True, exist_ok=True)
    (proj_pf / "anim").mkdir(parents=True, exist_ok=True)
    (proj_pf / "sets" / "dayset.voxel.json").write_text(json.dumps({"sky": {"preset": "day"}, "palette": {}, "ops": []}), encoding="utf-8")
    (proj_pf / "narration.md").write_text(
        "# Test\n\n```narration\n[01] In this town, every night the bell stays silent.\n[02] Edited line out of sync.\n```\n",
        encoding="utf-8",
    )
    (proj_pf / "story.py").write_text(
        "FILM = BeatFilm(beats=[\nBeat(say='In this town, every night the bell stays silent.'),\nBeat(say='Original story line.'),\n])\n",
        encoding="utf-8",
    )
    (proj_pf / "anim" / "project.json").write_text(json.dumps({"slug": "pf-anti-mismatch", "topic": "in-this-town", "frameworkVersion": 3}), encoding="utf-8")
    (proj_pf / "anim" / "autokey.json").write_text(json.dumps({
        "frameworkVersion": 3,
        "cast": {"hero": {"mob": "player", "skin": "wide/itt_red"}, "friend": {"mob": "player", "skin": "wide/itt_girl"}},
        "shots": {
            "01": {
                "id": "01", "set": "dayset",
                "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}, "friend": {"at": [0.0, 0.0, 4.0], "facing": 0}},
                "acts": {"hero": [{"kind": "peek", "f": 2, "len": 10}, {"kind": "bite", "f": 4, "len": 10}, {"kind": "hold", "f": 6, "len": 10}]},
                "raw": {"bells": [{"at": [1, 0, 3], "rings": [10]}]},
            },
            "02": {
                "id": "02", "set": "dayset", "cut": True,
                "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}, "friend": {"at": [5.5, 0.0, 4.0], "facing": 0}},
                "acts": {"hero": [{"kind": "present", "f": 4, "len": 10}]},
                "raw": {"items": [{"item": "bread", "from": [0.0, 1.05, 4.0], "land": [0.0, 1.05, 4.0], "f": 6, "toss": 1, "pickup": {"f": 7, "by": "friend", "len": 5}}]},
            },
            "03": {
                "id": "03", "set": "dayset", "cut": True,
                "figs": {
                    "hero": {"walk": {"via": [[-2.0, 0.0, 4.0], [1.0, 0.0, 4.0]]}},
                    "friend": {"walk": {"via": [[3.0, 0.0, 4.0], [1.0, 0.0, 4.0]]}},
                },
                "acts": {"hero": [{"kind": "present", "f": 2, "len": 10}, {"kind": "present", "f": 30, "len": 5}], "friend": [{"kind": "present", "f": 4, "len": 10}]},
                "raw": {"pov": [{"actor": "hero", "f0": 0, "f1": 20}]},
            },
            "04": {
                "id": "04", "set": "dayset", "cut": True,
                "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}, "friend": {"at": [2.0, 0.0, 4.0], "facing": 0}},
                "acts": {"hero": [{"kind": "nod", "f": 2, "n": 1}]},
            },
            "05": {
                "id": "05", "set": "dayset",
                "figs": {"hero": {"walk": {"via": ["prev", [2.0, 0.0, 4.0]]}}, "friend": {"at": "prev", "facing": 0}},
                "acts": {"hero": [{"kind": "nod", "f": 2, "n": 1}]},
            },
        },
    }), encoding="utf-8")
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        pff, pfw = preflight.check_project(proj_pf, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    pfj = "\n".join(pff)
    pfwj = "\n".join(pfw)
    ho_count = sum(1 for x in pff if "HANDOFF_TOO_FAR" in x)
    dead_present_fails = [x for x in pff if "DEAD_ACT_PRESENT" in x]
    # Ensure historical non-v3 (frameworkVersion: 2) episodes keep dead acts & ACTOR_OVERLAP_END as WARNs (not false FAILs)
    proj_v2 = tmp / "projects" / "pf-legacy-v2"
    (proj_v2 / "sets").mkdir(parents=True, exist_ok=True)
    (proj_v2 / "anim").mkdir(parents=True, exist_ok=True)
    (proj_v2 / "sets" / "dayset.voxel.json").write_text(json.dumps({"sky": {"preset": "day"}, "palette": {}, "ops": []}), encoding="utf-8")
    (proj_v2 / "narration.md").write_text("# T\n\n```narration\n[01] In this town, cats glow.\n[02] Dogs bark.\n```\n", encoding="utf-8")
    (proj_v2 / "anim" / "project.json").write_text(json.dumps({"slug": "pf-legacy-v2", "topic": "in-this-town", "frameworkVersion": 2}), encoding="utf-8")
    (proj_v2 / "anim" / "autokey.json").write_text(json.dumps({
        "frameworkVersion": 2,
        "cast": {"hero": {"mob": "player", "skin": "wide/itt_red"}, "friend": {"mob": "player", "skin": "wide/itt_girl"}},
        "shots": {
            "01": {
                "id": "01", "set": "dayset",
                "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}},
                "acts": {"hero": [{"kind": "bite", "f": 2, "len": 8}, {"kind": "hold", "f": 4, "len": 8}, {"kind": "present", "f": 6, "len": 8}]},
            },
            "02": {
                "id": "02", "set": "dayset", "cut": True,
                "figs": {
                    "hero": {"walk": {"via": [[-2.0, 0.0, 4.0], [1.0, 0.0, 4.0]]}},
                    "friend": {"walk": {"via": [[3.0, 0.0, 4.0], [1.0, 0.0, 4.0]]}},
                },
                "acts": {"hero": [{"kind": "nod", "f": 2, "n": 1}]},
            },
        },
    }), encoding="utf-8")
    # Also ensure dynamic Beat(say=f"...") skips STORY_PY_DRIFT cleanly without false FAIL
    proj_dyn = tmp / "projects" / "pf-dyn-story"
    (proj_dyn / "sets").mkdir(parents=True, exist_ok=True)
    (proj_dyn / "anim").mkdir(parents=True, exist_ok=True)
    (proj_dyn / "narration.md").write_text("# T\n\n```narration\n[01] In this town, cats glow.\n```\n", encoding="utf-8")
    (proj_dyn / "story.py").write_text("X='cats'\nFILM = BeatFilm(beats=[Beat(say=f'In this town, {X} glow.')])\n", encoding="utf-8")
    (proj_dyn / "anim" / "project.json").write_text(json.dumps({"slug": "pf-dyn-story", "topic": "in-this-town", "frameworkVersion": 3}), encoding="utf-8")
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        v2f, v2w = preflight.check_project(proj_v2, strict_flag=False, pre_stage=True)
        dynf, dynw = preflight.check_project(proj_dyn, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    v2fj, v2wj = "\n".join(v2f), "\n".join(v2w)
    _report(
        "preflight_catches_overlap_peek_drift_bell_sky_handoff_once",
        all(k in pfj for k in (
            "STORY_PY_DRIFT", "SKY_TIME_MISMATCH", "BELL_SILENCE_MISMATCH", "PEEK_GLOW_BAN",
            "ACTOR_OVERLAP", "HANDOFF_TOO_FAR", "DEAD_ACT_BITE", "DEAD_ACT_HOLD", "ACTOR_OVERLAP_END",
        ))
        and not any(k in pfwj for k in ("DEAD_ACT_BITE", "DEAD_ACT_HOLD", "DEAD_ACT_PRESENT", "ACTOR_OVERLAP_END"))
        and len(dead_present_fails) == 3
        and any("shot 02" in x and "'hero'" in x for x in dead_present_fails)
        and any("shot 03" in x and "'friend'" in x for x in dead_present_fails)
        and any("shot 03" in x and "'hero'" in x for x in dead_present_fails)
        and any("shot 05" in x and "ACTOR_OVERLAP_END" in x for x in pff)
        and not any(k in v2fj for k in ("DEAD_ACT_BITE", "DEAD_ACT_HOLD", "DEAD_ACT_PRESENT", "ACTOR_OVERLAP_END"))
        and all(k in v2wj for k in ("DEAD_ACT_BITE", "DEAD_ACT_HOLD", "DEAD_ACT_PRESENT", "ACTOR_OVERLAP_END"))
        and not any("STORY_PY_DRIFT" in x for x in dynf)
        and ho_count == 1,
        f"ho_count={ho_count} dp={dead_present_fails} fails={pff} warns={pfw} v2f={v2f} v2w={v2w} dynf={dynf}",
    )

    # 5b. town_porch static prop / pickup / open_door / bell proximity E2E (zero 13-20m stranded props)
    tp_film = beatkit.BeatFilm(
        title="Town Porch Props E2E",
        topic="in-this-town",
        premise="A bakery stall displays a plate and cake beside the street.",
        cost_act="She leaves a letter at the door and rings the bell.",
        payoff="Everyone shares the bread.",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"porch": beatkit.SceneSpec("town_porch", sky="day")},
        setup_payoff=[("plate", "cake"), ("letter", "bell")],
        beats=[
            beatkit.Beat("In this town, we greet neighbors outside.", "porch", beatkit.react("hero", "wave")),
            beatkit.Beat("I grabbed the bread from the counter.", "porch", beatkit.pickup("hero", "bread", spot="table_top")),
            beatkit.Beat("A plate sat beside a cake on the counter.", "porch", beatkit.run("hero", expr="happy"), props=["plate", "cake"]),
            beatkit.Beat("I kicked the door open beside a letter.", "porch", beatkit.open_door("hero", kick=True), props=["letter"]),
            beatkit.Beat("I rang the bell beside a lamp.", "porch", beatkit.ring_bell("hero"), props=["lamp"]),
            beatkit.Beat("I waved at my friend outside.", "porch", beatkit.react("hero", "wave", target="friend")),
        ],
    )
    proj_tp = tmp / "projects" / "town-porch-props-e2e"
    tp_errs, _ = beatkit.compile_film(tp_film, proj_tp, register=False, run_builders=True)
    (proj_tp / "PLAN.md").write_text(
        "# Plan\n## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/`: Applied upright props at table/door/bell stations.\n"
        "- `topics/in-this-town/reference/gary-overslept/` (`ANALYSIS.md`): Applied crisp 1.80s prop readability.\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "## 4. 7-Step Key-Verb Action Plan\n- wave friend: stand porch -> turn head -> raise arm -> swing wave -> friend smiles -> arm lowers.\n",
        encoding="utf-8",
    )
    tp_ak = json.loads((proj_tp / "anim" / "autokey.json").read_text(encoding="utf-8"))
    tp_spots = json.loads((proj_tp / "sets" / "spots.json").read_text(encoding="utf-8"))["porch"]
    tp_table = tp_spots["table_top"]
    def _hero_end_xz(shot_obj: dict) -> list[float]:
        fh = shot_obj["figs"]["hero"]
        if fh.get("walk") and fh["walk"].get("via"):
            return fh["walk"]["via"][-1]
        if fh.get("keys"):
            return fh["keys"][-1]["at"]
        return fh["at"]
    s2 = tp_ak["shots"]["02"]
    s3 = tp_ak["shots"]["03"]
    s4 = tp_ak["shots"]["04"]
    s5 = tp_ak["shots"]["05"]
    s6 = tp_ak["shots"]["06"]
    d2_table = _math.hypot(_hero_end_xz(s2)[0] - tp_table[0], _hero_end_xz(s2)[2] - tp_table[2])
    d3_table = _math.hypot(_hero_end_xz(s3)[0] - tp_table[0], _hero_end_xz(s3)[2] - tp_table[2])
    s4_prop = s4["raw"]["blockProps"][0]["path"][0]["at"]
    d4_door = _math.hypot(s4_prop[0] - tp_spots["door_front"][0], s4_prop[2] - tp_spots["door_front"][2])
    s5_prop = s5["raw"]["blockProps"][0]["path"][0]["at"]
    s5_bell = s5["raw"]["bells"][0]["at"]
    d5_bell = _math.hypot(s5_prop[0] - s5_bell[0], s5_prop[2] - s5_bell[2])
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        tpf, _ = preflight.check_project(proj_tp, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    tp_bad_fails = [f for f in tpf if "missing audio file" not in f and "HOOK_NO_TWIST" not in f and "MISSING_VISUAL_NOUN" not in f]
    _report(
        "beatkit_town_porch_static_props_and_table_zone_proximity",
        not tp_errs
        and bool(s2.get("cut"))
        and not s3.get("cut")
        and bool(s4.get("cut"))
        and bool(s5.get("cut"))
        and not s6.get("cut")
        and d2_table <= 2.5
        and d3_table <= 3.5
        and d4_door <= 3.0
        and d5_bell <= 3.0
        and not tp_bad_fails,
        f"errs={tp_errs} d2={d2_table:.2f} d3={d3_table:.2f} d4={d4_door:.2f} d5={d5_bell:.2f} cuts={(s2.get('cut'), s3.get('cut'), s4.get('cut'), s5.get('cut'), s6.get('cut'))} fails={tp_bad_fails}",
    )

    # 5c. Round-2 audit regressions: table floor-spill cut, porch_rail pickup proximity, open_door front_spot,
    #     prev-pinned drop origin, and _separate_keys_end no in-place mid_k mutation / ground detour preservation.
    tp2_film = beatkit.BeatFilm(
        title="Town Porch Audit Regressions",
        topic="in-this-town",
        premise="Every prop and drop stays beside the acting character.",
        cost_act="She moves from counter to porch rail and post door.",
        payoff="She drops the letter at her own feet.",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"porch": beatkit.SceneSpec("town_porch", sky="day")},
        setup_payoff=[("plate", "cake"), ("letter", "bread")],
        beats=[
            beatkit.Beat("In this town, a plate sits on the counter.", "porch", beatkit.react("hero", "wave"), props=["plate"]),
            beatkit.Beat("Then cake, vase, letter, and plate crowd the counter.", "porch", beatkit.react("hero", "shrug"), props=["plate", "cake", "vase", "letter"]),
            beatkit.Beat("I grabbed the bread from the rail.", "porch", beatkit.pickup("hero", "bread", spot="porch_rail")),
            beatkit.Beat("I grabbed the bread near a vase on the rail.", "porch", beatkit.pickup("hero", "bread", spot="porch_rail"), props=["vase"]),
            beatkit.Beat("I kicked open the post door beside a letter.", "porch", beatkit.open_door("hero", door_spot="post_door", front_spot="post_front", kick=True), props=["letter"]),
            beatkit.Beat("My friend and I talked outside.", "porch", beatkit.talk("hero", "friend")),
            beatkit.Beat("I dropped the letter right where I stood.", "porch", beatkit.drop("hero", "letter")),
        ],
    )
    proj_tp2 = tmp / "projects" / "town-porch-audit-e2e"
    tp2_errs, _ = beatkit.compile_film(tp2_film, proj_tp2, register=False, run_builders=True)
    tp2_ak = json.loads((proj_tp2 / "anim" / "autokey.json").read_text(encoding="utf-8"))
    tp2_sp = json.loads((proj_tp2 / "sets" / "spots.json").read_text(encoding="utf-8"))["porch"]
    t2_s1, t2_s2, t2_s3, t2_s4, t2_s5, t2_s6, t2_s7 = (tp2_ak["shots"][f"0{i}"] for i in range(1, 8))
    spilled_cake = t2_s2["raw"]["blockProps"][-1]["path"][0]["at"]
    d_t2_hero_cake = t2_s2["figs"]["hero"]["at"][2] - spilled_cake[2]
    d_t2_pr3 = _math.hypot(t2_s3["figs"]["hero"]["at"][0] - tp2_sp["porch_rail"][0], t2_s3["figs"]["hero"]["at"][2] - tp2_sp["porch_rail"][2])
    d_t2_pr4 = _math.hypot(t2_s4["figs"]["hero"]["at"][0] - tp2_sp["porch_rail"][0], t2_s4["figs"]["hero"]["at"][2] - tp2_sp["porch_rail"][2])
    s5_letter = t2_s5["raw"]["blockProps"][0]["path"][0]["at"]
    d_t2_post = _math.hypot(s5_letter[0] - tp2_sp["post_front"][0], s5_letter[2] - tp2_sp["post_front"][2])
    hero_drop_x = t2_s6["figs"]["hero"]["at"][0]
    drop_from_x = t2_s7["raw"]["items"][0]["from"][0]
    # Direct check of _separate_keys_end immutability + ground detour preservation
    _ns_sk: dict = {"__file__": str(proj_tp2 / "anim" / "build_autokey.py")}
    _sk_src = (proj_tp2 / "anim" / "build_autokey.py").read_text(encoding="utf-8").split("\ndef build_autokey")[0]
    exec(_sk_src, _ns_sk)
    _shared_mid = [1.0, 1.3, 2.0]
    _sk_spots = {"center": [0.0, 0.0, 0.0], "left": [-2.0, 0.0, 0.0], "right": [2.0, 0.0, 0.0]}
    _sk_figs = {
        "hero": {"keys": [{"f": 0, "at": [-2.0, 0.0, 0.0]}, {"f": 6, "at": _shared_mid}, {"f": 12, "at": [2.0, 0.0, 0.0]}]},
        "friend": {"at": [2.0, 0.0, 0.0]},
        "cat": {"at": [0.0, 0.0, 0.0]},
    }
    _ns_sk["_separate_keys_end"](_sk_figs, "hero", _sk_spots, {})
    _detour_pt = [1.0, 0.0, 3.0]
    _sk_figs2 = {
        "hero": {"keys": [{"f": 0, "at": [-2.0, 0.0, 3.0]}, {"f": 6, "at": list(_detour_pt)}, {"f": 12, "at": [2.0, 0.0, 0.0]}]},
        "friend": {"at": [2.0, 0.0, 0.0]},
        "cat": {"at": [0.0, 0.0, 0.0]},
    }
    _ns_sk["_separate_keys_end"](_sk_figs2, "hero", _sk_spots, {})
    _report(
        "beatkit_round2_audit_regressions",
        not tp2_errs
        and abs(t2_s1["figs"]["hero"]["at"][0] - tp2_sp["table_top"][0]) >= 0.8
        and bool(t2_s2.get("cut"))
        and d_t2_hero_cake >= 0.7
        and bool(t2_s3.get("cut")) and d_t2_pr3 <= 2.2
        and d_t2_pr4 <= 2.2
        and d_t2_post <= 2.5
        and abs(drop_from_x - hero_drop_x) <= 0.25
        and _shared_mid == [1.0, 1.3, 2.0]
        and _sk_figs["hero"]["keys"][1]["at"] != _shared_mid
        and _sk_figs2["hero"]["keys"][1]["at"] == _detour_pt,
        f"errs={tp2_errs} s1x={t2_s1['figs']['hero']['at'][0]} s2cut={t2_s2.get('cut')} dz_cake={d_t2_hero_cake:.2f} "
        f"pr3={d_t2_pr3:.2f} pr4={d_t2_pr4:.2f} post={d_t2_post:.2f} drop_dx={abs(drop_from_x - hero_drop_x):.2f} "
        f"shared_mid={_shared_mid} detour={_sk_figs2['hero']['keys'][1]['at']}",
    )

    # 6. ship_check.review_errors rejects uninspected DRAFT/TBD/TODO review.md AND allows approved Fixes note referencing draft cleanup
    proj_rv = tmp / "projects" / "draft-review-proj"
    proj_rv.mkdir(parents=True, exist_ok=True)
    (proj_rv / "review.md").write_text(
        "# Review\n\n> **STATUS: DRAFT (NOT INSPECTED, NOT PASSED).**\n\n"
        "- premise: concrete test\n- gate: preflight 0 fail\n- frames: sheet pending\n- fixes: none yet\n- kept warn: none\n"
        "- [01] DRAFT (inspect CI smoke sheet before shipping): hero walks down the street\n"
        "- [02] TODO: check lighting and framing after smoke sheet download\n"
        "1. Mute test: pending CI smoke sheet inspection.\n2. At its word: pending.\n3. Watched: no.\n",
        encoding="utf-8",
    )
    rv_errs = ship_check.review_errors("draft-review-proj", proj_rv, shot_ids=["01", "02"])
    rvj = "\n".join(rv_errs)
    (proj_rv / "review.md").write_text(
        "# Review\n\n> **STATUS: APPROVED**\n\n"
        "- premise: concrete test\n- gate: preflight 0 fail\n- frames: inspected sheet-01.png\n"
        "- fixes: replaced pending CI smoke sheet inspection placeholders with real notes\n- kept warn: none\n"
        "- [01] hero stands beside the lit cobblestone well in daylight\n"
        "1. Mute test: clear.\n2. At its word: yes.\n3. Watched: yes.\n4. Follow it: yes.\n",
        encoding="utf-8",
    )
    rv_ok = ship_check.review_errors("draft-review-proj", proj_rv, shot_ids=["01"])
    _report(
        "ship_check_rejects_draft_review",
        "REVIEW_IS_DRAFT" in rvj and "REVIEW_DRAFT_PER_SHOT_EVIDENCE" in rvj and "'02'" in rvj and not rv_ok,
        f"rv_errs={rv_errs} rv_ok={rv_ok}",
    )


def fixture_round3_setup_payoff_and_pickup(tmp: Path) -> None:
    """Regressions for malformed BeatFilm.setup_payoff handling and preflight PICKUP_TOO_FAR (enforce_v3)."""
    import beatkit
    import preflight
    def _mk_film(topic: str, n_beats: int, sp):
        beats = [
            beatkit.Beat("In this town, the bell sits still.", "sq", beatkit.react("hero", "wave"))
            if i == 0
            else beatkit.Beat("I waved at my friend outside.", "sq", beatkit.react("hero", "wave", target="friend"))
            for i in range(n_beats)
        ]
        return beatkit.BeatFilm(
            title="Setup Payoff Guard Test",
            topic=topic,
            premise="Test premise for callback guards.",
            cost_act="Hero waves beside the square.",
            payoff="Friend waves back.",
            cast={"hero": "itt_hero", "friend": "itt_girl"},
            scenes={"sq": beatkit.SceneSpec("organic_village", sky="day")},
            setup_payoff=sp,
            beats=beats,
        )

    malformed_cases = [
        ("3tuple_and_valid", [("bell", "rings", "extra"), ("door", "opens")], "itt", 6, True, True),
        ("1tuple_plus_2valid", [("only-one",), ("a", "b"), ("c", "d")], "itt", 6, True, False),
        ("2char_strings", ["ab", "cd"], "itt", 6, True, True),
        ("mixed_non_pairs", [None, {"a": "b"}, (123, "b"), ("a", None), ()], "itt", 6, True, True),
        ("str_container", "bell -> rings", "itt", 6, True, True),
        ("single_pair_tuple", ("bell", "rings"), "itt", 6, True, True),
        ("dict_container", {"bell": "rings"}, "itt", 6, True, True),
        ("falsy_zero", 0, "itt", 6, True, True),
        ("falsy_empty_str", "", "itt", 6, True, True),
        ("falsy_empty_dict", {}, "itt", 6, True, True),
        ("explainer_3tuple", [("a", "b", "c")], "explainer", 3, True, False),
    ]
    bad_sp = []
    for label, sp, tkey, n_beats, expect_fmt, expect_miss in malformed_cases:
        topic = "in-this-town" if tkey == "itt" else tkey
        film = _mk_film(topic, n_beats, sp)
        errs, _ = beatkit.validate_film(film)
        draft = beatkit._generate_review_draft(film)
        has_fmt = any("CALLBACK_FORMAT" in e for e in errs)
        has_miss = any("CALLBACK_MISSING" in e for e in errs)
        if has_fmt != expect_fmt or has_miss != expect_miss or "## Earned Ending Ledger" not in draft:
            bad_sp.append((label, has_fmt, has_miss, errs))
    # Valid edge cases: None / [] (no format error; CALLBACK_MISSING only on in-this-town >= 6) and list of 2-lists
    f_none = _mk_film("in-this-town", 6, None)
    e_none, _ = beatkit.validate_film(f_none)
    d_none = beatkit._generate_review_draft(f_none)
    f_lists = _mk_film("in-this-town", 6, [["bell", "rings"], ["door", "opens"]])
    e_lists, _ = beatkit.validate_film(f_lists)
    d_lists = beatkit._generate_review_draft(f_lists)
    f_expl_none = _mk_film("explainer", 3, None)
    e_expl_none, _ = beatkit.validate_film(f_expl_none)
    f_empty_pair = _mk_film("in-this-town", 6, [("bell", "rings"), ("door", "")])
    e_empty_pair, _ = beatkit.validate_film(f_empty_pair)
    _report(
        "beatkit_setup_payoff_malformed_guards",
        not bad_sp
        and not any("CALLBACK_FORMAT" in e for e in e_none)
        and any("CALLBACK_MISSING" in e for e in e_none)
        and "list every planted prop/line" in d_none
        and not any("CALLBACK_" in e for e in e_lists)
        and "- bell -> rings" in d_lists and "- door -> opens" in d_lists
        and not any("CALLBACK_" in e for e in e_expl_none)
        and not any("CALLBACK_FORMAT" in e for e in e_empty_pair)
        and any("CALLBACK_MISSING" in e for e in e_empty_pair),
        f"bad_sp={bad_sp} e_none={e_none} e_lists={e_lists} e_expl_none={e_expl_none} e_empty_pair={e_empty_pair}",
    )

    # PICKUP_TOO_FAR under enforce_v3 (FAIL on v3, WARN on v2)
    def _mk_pickup_proj(name: str, fw_ver: int, shots: dict) -> tuple[list[str], list[str]]:
        pdir = tmp / "projects" / name
        (pdir / "sets").mkdir(parents=True, exist_ok=True)
        (pdir / "anim").mkdir(parents=True, exist_ok=True)
        (pdir / "sets" / "dayset.voxel.json").write_text(json.dumps({"sky": {"preset": "day"}, "palette": {}, "ops": []}), encoding="utf-8")
        nar_lines = "\n".join(f"[{sid}] In this town, a prop sits here." for sid in sorted(shots))
        (pdir / "narration.md").write_text(f"# T\n\n```narration\n{nar_lines}\n```\n", encoding="utf-8")
        (pdir / "anim" / "project.json").write_text(json.dumps({"slug": name, "topic": "in-this-town", "frameworkVersion": fw_ver}), encoding="utf-8")
        (pdir / "anim" / "autokey.json").write_text(json.dumps({
            "frameworkVersion": fw_ver,
            "cast": {"hero": {"mob": "player", "skin": "wide/itt_red"}, "friend": {"mob": "player", "skin": "wide/itt_girl"}},
            "shots": shots,
        }), encoding="utf-8")
        orig_root = preflight.ROOT
        preflight.ROOT = tmp
        try:
            return preflight.check_project(pdir, strict_flag=(fw_ver >= 3), pre_stage=True)
        finally:
            preflight.ROOT = orig_root

    pk_v3_shots = {
        # 01: distant stationary pickup, no giver -> PICKUP_TOO_FAR
        "01": {
            "id": "01", "set": "dayset",
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "bread", "from": [6.0, 0.2, 4.0], "land": [6.0, 0.2, 4.0], "f": 0, "toss": 1, "pickup": {"f": 10, "by": "hero", "len": 5}}]},
        },
        # 02: tossed/landed pickup far from actor (from != land) -> PICKUP_TOO_FAR
        "02": {
            "id": "02", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "key", "from": [0.0, 1.0, 4.0], "land": [7.0, 0.2, 4.0], "f": 2, "toss": 1, "pickup": {"f": 12, "by": "hero", "len": 5}}]},
        },
        # 03: slow/non-toss pickup (no toss, len=12) far from actor -> PICKUP_TOO_FAR
        "03": {
            "id": "03", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "poppy", "from": [6.0, 0.2, 4.0], "land": [6.0, 0.2, 4.0], "f": 0, "pickup": {"f": 10, "by": "hero", "len": 12}}]},
        },
        # 04: non-numeric toss/len -> must not crash, still emits PICKUP_TOO_FAR
        "04": {
            "id": "04", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "apple", "from": [6.0, 0.2, 4.0], "land": [6.0, 0.2, 4.0], "f": 0, "toss": "yes", "pickup": {"f": 10, "by": "hero", "len": "fast"}}]},
        },
        # 05: walk-by pickup via walk.via (default speed=0.12) arrives at [5.04,0,4] by f=42 -> OK
        "05": {
            "id": "05", "set": "dayset", "cut": True,
            "figs": {"hero": {"walk": {"via": [[0.0, 0.0, 4.0], [10.0, 0.0, 4.0]]}}},
            "raw": {"items": [{"item": "bread", "from": [5.0, 0.2, 4.0], "land": [5.0, 0.2, 4.0], "f": 0, "toss": 1, "pickup": {"f": 42, "by": "hero", "len": 5}}]},
        },
        # 06: walk-by pickup via keys passes directly over prop -> OK
        "06": {
            "id": "06", "set": "dayset", "cut": True,
            "figs": {"hero": {"keys": [{"f": 0, "at": [0.0, 0.0, 4.0]}, {"f": 20, "at": [10.0, 0.0, 4.0]}]}},
            "raw": {"items": [{"item": "bread", "from": [5.0, 0.2, 4.0], "land": [5.0, 0.2, 4.0], "f": 0, "toss": 1, "pickup": {"f": 10, "by": "hero", "len": 5}}]},
        },
        # 07: walk stops short (closest = 4.0m > 3.2m) -> PICKUP_TOO_FAR
        "07": {
            "id": "07", "set": "dayset", "cut": True,
            "figs": {"hero": {"walk": {"via": [[0.0, 0.0, 4.0], [2.0, 0.0, 4.0]]}}},
            "raw": {"items": [{"item": "bread", "from": [6.0, 0.2, 4.0], "land": [6.0, 0.2, 4.0], "f": 0, "toss": 1, "pickup": {"f": 10, "by": "hero", "len": 5}}]},
        },
        # 08: close pickup (2.0m <= 3.2m) -> OK
        "08": {
            "id": "08", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "bread", "from": [2.0, 0.2, 4.0], "land": [2.0, 0.2, 4.0], "f": 0, "toss": 1, "pickup": {"f": 10, "by": "hero", "len": 5}}]},
        },
        # 09: distant handoff with giver -> HANDOFF_TOO_FAR ONLY (no duplicate PICKUP_TOO_FAR)
        "09": {
            "id": "09", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}, "friend": {"at": [6.0, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "bread", "from": [0.0, 1.05, 4.0], "land": [0.0, 1.05, 4.0], "f": 5, "toss": 1, "pickup": {"f": 6, "by": "friend", "len": 5}}]},
        },
        # 10: close handoff with giver -> OK (neither HANDOFF_TOO_FAR nor PICKUP_TOO_FAR)
        "10": {
            "id": "10", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 4.0], "facing": 0}, "friend": {"at": [1.8, 0.0, 4.0], "facing": 0}},
            "raw": {"items": [{"item": "bread", "from": [0.0, 1.05, 4.0], "land": [0.0, 1.05, 4.0], "f": 5, "toss": 1, "pickup": {"f": 6, "by": "friend", "len": 5}}]},
        },
        # 11: hidden/riding/missing actors -> skipped cleanly
        "11": {
            "id": "11", "set": "dayset", "cut": True,
            "figs": {"hero": {"hidden": True, "at": [0.0, 0.0, 4.0]}, "friend": {"ride": "horse", "at": [0.0, 0.0, 4.0]}},
            "raw": {"items": [
                {"item": "bread", "from": [8.0, 0.2, 4.0], "land": [8.0, 0.2, 4.0], "f": 0, "pickup": {"f": 10, "by": "hero", "len": 5}},
                {"item": "key", "from": [8.0, 0.2, 4.0], "land": [8.0, 0.2, 4.0], "f": 0, "pickup": {"f": 10, "by": "friend", "len": 5}},
                {"item": "poppy", "from": [8.0, 0.2, 4.0], "land": [8.0, 0.2, 4.0], "f": 0, "pickup": {"f": 10, "by": "ghost", "len": 5}},
            ]},
        },
    }
    p3f, p3w = _mk_pickup_proj("pf-pickup-v3", 3, pk_v3_shots)
    pk_fail_shots = [next((s for s in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11") if f"shot {s}:" in x), "?") for x in p3f if "PICKUP_TOO_FAR" in x]
    ho_fail_shots = [next((s for s in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11") if f"shot {s}:" in x), "?") for x in p3f if "HANDOFF_TOO_FAR" in x]
    p2f, p2w = _mk_pickup_proj("pf-pickup-v2", 2, {"01": pk_v3_shots["01"]})
    _report(
        "preflight_pickup_too_far_enforce_v3",
        sorted(pk_fail_shots) == ["01", "02", "03", "04", "07"]
        and ho_fail_shots == ["09"]
        and not any("PICKUP_TOO_FAR" in x for x in p3w)
        and not any("PICKUP_TOO_FAR" in x for x in p2f)
        and any("PICKUP_TOO_FAR" in x for x in p2w),
        f"pk_fail_shots={pk_fail_shots} ho_fail_shots={ho_fail_shots} p3w={[x for x in p3w if 'PICKUP' in x]} p2f={[x for x in p2f if 'PICKUP' in x]} p2w={[x for x in p2w if 'PICKUP' in x]}",
    )

    # Extra PICKUP_TOO_FAR / HANDOFF_TOO_FAR adversarial checks (precedence, len=0, vertical, inf, timing, cell, named via)
    adv_shots = {
        # 01: disjoint at=[0,0,0] + walk.via=[[10,0,0],[12,0,0]] -> NO phantom segment, prop at 5m MUST FAIL
        "01": {
            "id": "01", "set": "dayset",
            "figs": {"hero": {"at": [0.0, 0.0, 0.0], "walk": {"via": [[10.0, 0.0, 0.0], [12.0, 0.0, 0.0]]}}},
            "raw": {"items": [{"item": "bread", "from": [5.0, 0.2, 0.0], "land": [5.0, 0.2, 0.0], "f": 0, "pickup": {"f": 5, "by": "hero", "len": 5}}]},
        },
        # 02: disjoint at=[0,0,0] + keys=[10..12] -> NO phantom segment, prop at 5m MUST FAIL
        "02": {
            "id": "02", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 0.0], "keys": [{"f": 0, "at": [10.0, 0.0, 0.0]}, {"f": 20, "at": [12.0, 0.0, 0.0]}]}},
            "raw": {"items": [{"item": "bread", "from": [5.0, 0.2, 0.0], "land": [5.0, 0.2, 0.0], "f": 0, "pickup": {"f": 5, "by": "hero", "len": 5}}]},
        },
        # 03: vertical-only telekinetic pickup (dy=8.0m, dxz=0.0m) -> PICKUP_TOO_FAR vertically
        "03": {
            "id": "03", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 0.0]}},
            "raw": {"items": [{"item": "bread", "from": [0.0, 8.0, 0.0], "land": [0.0, 8.0, 0.0], "f": 0, "pickup": {"f": 5, "by": "hero", "len": 5}}]},
        },
        # 04: handoff with len=0 -> HANDOFF_TOO_FAR (NOT PICKUP_TOO_FAR)
        "04": {
            "id": "04", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 0.0]}, "friend": {"at": [6.0, 0.0, 0.0]}},
            "raw": {"items": [{"item": "bread", "from": [0.0, 1.05, 0.0], "land": [0.0, 1.05, 0.0], "f": 5, "toss": 1, "pickup": {"f": 6, "by": "friend", "len": 0}}]},
        },
        # 05: handoff with disjoint at=[0,0,0] + walk.via=[[10,0,0],[12,0,0]] -> HANDOFF_TOO_FAR (NOT ACTOR_OVERLAP)
        "05": {
            "id": "05", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 0.0]}, "friend": {"at": [0.0, 0.0, 0.0], "walk": {"via": [[10.0, 0.0, 0.0], [12.0, 0.0, 0.0]]}}},
            "raw": {"items": [{"item": "bread", "from": [0.0, 1.05, 0.0], "land": [0.0, 1.05, 0.0], "f": 5, "toss": 1, "pickup": {"f": 6, "by": "friend", "len": 5}}]},
        },
        # 06: keys-walk reaches [10,0,0] at f=30, pickup at f=0 -> PICKUP_TOO_FAR (10m away at pickup time!)
        "06": {
            "id": "06", "set": "dayset", "cut": True,
            "figs": {"hero": {"keys": [{"f": 0, "at": [0.0, 0.0, 0.0]}, {"f": 30, "at": [10.0, 0.0, 0.0]}]}},
            "raw": {"items": [{"item": "bread", "from": [10.0, 0.2, 0.0], "land": [10.0, 0.2, 0.0], "f": 0, "pickup": {"f": 0, "by": "hero", "len": 5}}]},
        },
        # 07: keys-walk reaches [10,0,0] at f=30, pickup at f=28 -> OK (0.67m away!)
        "07": {
            "id": "07", "set": "dayset", "cut": True,
            "figs": {"hero": {"keys": [{"f": 0, "at": [0.0, 0.0, 0.0]}, {"f": 30, "at": [10.0, 0.0, 0.0]}]}},
            "raw": {"items": [{"item": "bread", "from": [10.0, 0.2, 0.0], "land": [10.0, 0.2, 0.0], "f": 0, "pickup": {"f": 28, "by": "hero", "len": 5}}]},
        },
        # 08: walk.via (speed=0.25) reaches [10,0,0] at f=40, pickup at f=0 -> FAIL
        "08": {
            "id": "08", "set": "dayset", "cut": True,
            "figs": {"hero": {"walk": {"via": [[0.0, 0.0, 0.0], [10.0, 0.0, 0.0]], "start": 0, "speed": 0.25}}},
            "raw": {"items": [{"item": "bread", "from": [10.0, 0.2, 0.0], "land": [10.0, 0.2, 0.0], "f": 0, "pickup": {"f": 0, "by": "hero", "len": 5}}]},
        },
        # 09: walk.via (speed=0.25) reaches [10,0,0] at f=40, pickup at f=36 -> OK (1.0m away!)
        "09": {
            "id": "09", "set": "dayset", "cut": True,
            "figs": {"hero": {"walk": {"via": [[0.0, 0.0, 0.0], [10.0, 0.0, 0.0]], "start": 0, "speed": 0.25}}},
            "raw": {"items": [{"item": "bread", "from": [10.0, 0.2, 0.0], "land": [10.0, 0.2, 0.0], "f": 0, "pickup": {"f": 36, "by": "hero", "len": 5}}]},
        },
        # 10: cell-only mined-block item 10.5m away -> PICKUP_TOO_FAR
        "10": {
            "id": "10", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 0.0]}},
            "raw": {"items": [{"item": "cobblestone", "cell": [10, 0, 0], "f": 0, "pickup": {"f": 5, "by": "hero", "len": 5}}]},
        },
        # 11: inf toss/len -> must not crash OverflowError, still PICKUP_TOO_FAR
        "11": {
            "id": "11", "set": "dayset", "cut": True,
            "figs": {"hero": {"at": [0.0, 0.0, 0.0]}},
            "raw": {"items": [{"item": "bread", "from": [6.0, 0.2, 0.0], "land": [6.0, 0.2, 0.0], "f": 0, "toss": float("inf"), "pickup": {"f": 5, "by": "hero", "len": float("inf")}}]},
        },
        # 12: unresolvable named spot in walk.via -> skip cleanly (no false FAIL)
        "12": {
            "id": "12", "set": "dayset", "cut": True,
            "figs": {"hero": {"walk": {"via": [[0.0, 0.0, 0.0], "door_front"]}}},
            "raw": {"items": [{"item": "bread", "from": [6.0, 0.2, 0.0], "land": [6.0, 0.2, 0.0], "f": 0, "pickup": {"f": 5, "by": "hero", "len": 5}}]},
        },
    }
    af, _aw = _mk_pickup_proj("pf-pickup-adv-v3", 3, adv_shots)
    _ids = tuple(f"{i:02d}" for i in range(1, 13))
    adv_pk = sorted(next((s for s in _ids if f"shot {s}:" in x), "?") for x in af if "PICKUP_TOO_FAR" in x)
    adv_ho = sorted(next((s for s in _ids if f"shot {s}:" in x), "?") for x in af if "HANDOFF_TOO_FAR" in x)
    adv_ov = [x for x in af if "ACTOR_OVERLAP" in x]
    adv_vert = any("shot 03:" in x and "vertically" in x for x in af)
    _report(
        "preflight_pickup_adversarial_precedence_timing_and_vertical",
        adv_pk == ["01", "02", "03", "06", "08", "10", "11"]
        and adv_ho == ["04", "05"]
        and not adv_ov
        and adv_vert,
        f"adv_pk={adv_pk} adv_ho={adv_ho} adv_ov={adv_ov} adv_vert={adv_vert}",
    )

    # BeatKit fresh-cut, beat-1, newcomer, and prev-placed custom-spot pickup E2E + _walk_to_pickup wall/speed checks
    bp_film = beatkit.BeatFilm(
        title="Custom Spot Pickup E2E",
        topic="in-this-town",
        premise="A hero grabs a key by the chest and bread by the door.",
        cost_act="She runs past the post to gather the letter.",
        payoff="Her friend catches up on the porch.",
        cast={"hero": "itt_hero", "friend": "itt_girl"},
        scenes={"room": beatkit.SceneSpec("house_interior"), "porch": beatkit.SceneSpec("town_porch")},
        setup_payoff=[("key", "chest"), ("bread", "door")],
        beats=[
            beatkit.Beat("I grabbed a key quietly.", "room", beatkit.pickup("hero", "key", spot="chest_at")),
            beatkit.Beat("I grabbed bread by the steps.", "porch", beatkit.pickup("hero", "bread", spot="door_front")),
            beatkit.Beat("I grabbed an apple near the post.", "porch", beatkit.pickup("hero", "apple", spot="post_front")),
            beatkit.Beat("My friend grabbed a poppy by the steps.", "porch", beatkit.pickup("friend", "poppy", spot="door_front")),
        ],
    )
    proj_bp = tmp / "projects" / "custom-spot-pickup-e2e"
    bp_errs, _ = beatkit.compile_film(bp_film, proj_bp, register=False, run_builders=True)
    orig_root = preflight.ROOT
    preflight.ROOT = tmp
    try:
        bp_f, _ = preflight.check_project(proj_bp, strict_flag=True, pre_stage=True)
    finally:
        preflight.ROOT = orig_root
    bp_pk_fails = [x for x in bp_f if "PICKUP_TOO_FAR" in x or "ACTOR_OVERLAP" in x]
    # Direct _walk_to_pickup radius-fallback & long-walk arrival check
    ak_bp = (proj_bp / "anim" / "build_autokey.py").read_text(encoding="utf-8")
    ns_bp: dict = {"__file__": str(proj_bp / "anim" / "build_autokey.py")}
    exec(compile(ak_bp.split("\ndef build_autokey")[0], "<pk_adv>", "exec"), ns_bp)
    # Block inner radius 1.6m around [10,0,0] while leaving radius 2.4m clear
    inner_blk = {(x, z) for x in range(8, 13) for z in range(-2, 3) if not (x == 7 or x == 12)}
    figs_r, acts_r = {"hero": {"at": "prev", "facing": 0}}, [{"do": "pickup", "who": "hero", "item": "bread", "f": 8, "from": [10.0, 0.0, 0.0]}]
    ns_bp["_walk_to_pickup"](figs_r, "hero", [10.0, 0.0, 0.0], acts_r, {"hero": [0.0, 0.0, 0.0]}, blocked_xz=inner_blk)
    dst_r = figs_r["hero"]["walk"]["via"][-1]
    spd_r = figs_r["hero"]["walk"]["speed"]
    arr_r = acts_r[0]["f"]
    dist_r = ((dst_r[0] - 0.0) ** 2 + (dst_r[2] - 0.0) ** 2) ** 0.5
    inner_cell = (int(__import__("math").floor(dst_r[0])), int(__import__("math").floor(dst_r[2])))
    _report(
        "beatkit_pickup_custom_spot_fresh_cut_and_walk_arrival",
        not bp_errs and not bp_pk_fails and inner_cell not in inner_blk and spd_r * arr_r >= dist_r - 0.2,
        f"bp_errs={bp_errs} bp_pk_fails={bp_pk_fails} dst_r={dst_r} inner_cell={inner_cell} spd={spd_r} arr={arr_r} dist={dist_r:.2f}",
    )


def fixture_reference_gate_remaster(tmp: Path) -> None:
    """Verify 6-reference baseline enforcement in reference_gate.py, nim_critic.py, AGENTS.md, and scaffolds."""
    import reference_gate as rg
    import nim_critic as nc

    base_plan = (
        "# Episode Plan — Test\n\n"
        "## 1. Story Snapshot\n"
        "- **One-line premise:** A skeleton returns a lost bell to a piglin guard.\n"
        "- **Setup -> Payoff:**\n"
        "  1. Cracked bell at cave mouth -> rung at sunrise tower.\n"
        "  2. Guard ignores hero -> guard drops shield and waves.\n\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/`: Applied 7-step verb decomposition and upright held prop readability.\n"
        "- `topics/in-this-town/reference/creeper-parents/` (`ANALYSIS.md`): Applied 2.03s median cuts and physical comedy from flashing/hissing traits.\n\n"
        "## 3. 6-Point Baseline Scorecard\n"
        "Score: 6/6\n\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- ring bell: holding mallet -> hears alarm -> windup shoulder -> swing forward -> clang on word -> guards turn -> bell keeps swaying.\n\n"
        "## 5. Burst Allowlist\n- shot 12: bell chime gold spark\n"
    )
    rg_presets = ["birds_eye", "two_shot", "low_angle", "face_closeup", "over_shoulder", "wide"]
    rg_pool = ["lookHands", "sigh", "hipsHands", "shrug", "patChest", "wipeBrow", "lookUp", "armsCrossed", "doubleTake", "headDrop", "point", "wave"]
    two_zone_shots = {
        f"{i:02d}": {
            "set": "cave-night" if i <= 6 else "village-dawn",
            "cam": {"shot": rg_presets[(i - 1) % len(rg_presets)], "subject": "hero", "fov": 48, "fovTo": 41, "azimuth": -18, "azimuthTo": 18},
            "figs": {"hero": {"walk": {"via": [[0, 0, 0], [1.2, 0, 0]], "start": 0, "speed": 0.08}}} if i % 2 == 0 else {"hero": {"at": [0, 0, 0], "facing": 0}},
            "acts": {"hero": [{"kind": rg_pool[(i - 1) % len(rg_pool)], "f": 0, "len": 12}, {"kind": "reach", "f": 14, "len": 12}, {"kind": rg_pool[(i + 3) % len(rg_pool)], "f": 26, "len": 12}, {"kind": "expr", "f": 4, "expr": "worried" if i % 2 else "happy"}]},
            "raw": (
                {"worldMarks": [{"at": [0, 2.2, 2], "text": "CLANG", "color": "#ffd84d", "from": 4}]} if i == 1
                else {"shake": [{"f": 6, "len": 8, "amp": 0.04}]} if i == 12
                else {}
            ),
        }
        for i in range(1, 13)
    }
    good_proj = tmp / "rg-good"
    (good_proj / "anim").mkdir(parents=True, exist_ok=True)
    (good_proj / "PLAN.md").write_text(base_plan, encoding="utf-8")
    (good_proj / "narration.md").write_text("[01] In this town, the skeleton carried a cracked bell to the gate.\n", encoding="utf-8")
    (good_proj / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (good_proj / "anim" / "autokey.json").write_text(
        json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "skeleton"}}, "shots": two_zone_shots}),
        encoding="utf-8",
    )
    gf, gw = rg.check_reference_compliance(good_proj, strict_flag=True)
    _report("reference_gate_accepts_valid_fw4_project", not gf and not gw, f"fails={gf} warns={gw}")

    bad_proj = tmp / "rg-bad"
    (bad_proj / "anim").mkdir(parents=True, exist_ok=True)
    (bad_proj / "PLAN.md").write_text(
        "# Plan\n"
        "- **One-line premise:** (concrete character + obstacle)\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/nobody-can-touch-me/`: borrowed camera stuff\n"
        "The snow golem is a staged box-prop (the engine has no snow-golem actor).\n",
        encoding="utf-8",
    )
    (bad_proj / "narration.md").write_text(
        "[01] The snow golem works all summer.\n"
        "[02] I sewed him a wool suit with a measuring tape.\n"
        "[03] The books were screaming. The cat had opinions.\n"
        "[04] I found a creeper, arms out to a scarecrow.\n",
        encoding="utf-8",
    )
    reskin_shots = {
        f"{i:02d}": {"set": ["square-day", "square-night", "square-dawn"][i % 3], "raw": {"bursts": [{"f": 2, "at": [0, 1, 0], "colors": ["#fff"]}] * 3}}
        for i in range(1, 13)
    }
    (bad_proj / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (bad_proj / "anim" / "autokey.json").write_text(
        json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}, "c": {"mob": "creeper"}}, "shots": reskin_shots}),
        encoding="utf-8",
    )
    bf, _ = rg.check_reference_compliance(bad_proj, strict_flag=True)
    codes = ("PLAN_UNFILLED_PLACEHOLDER", "REFERENCE_FOLDER_INVALID", "REFERENCE_STUDY_THIN",
             "SCORECARD_MISSING", "ACTION_PLAN_MISSING", "SINGLE_BASE_ZONE", "BOX_PROP_FAKE_MOB",
             "UNBUILT_HERO_MOB", "UNSTAGEABLE_PROP", "LEVEL_ZERO_PROSE", "ANATOMY_HALLUCINATION", "BURST_SPAM")
    missing_codes = [c for c in codes if not any(c in line for line in bf)]
    _report("reference_gate_catches_all_dec23_failure_modes", not missing_codes, f"missing={missing_codes} fails={bf}")

    ref_text, ref_files = nc._reference_context()
    _report(
        "critic_loads_all_six_reference_docs_incl_handbook_and_gary",
        any("REFERENCE_BASELINE_CARD.md" in f for f in ref_files)
        and any("MAKING_A_VIDEO_THAT_IS_NOT_BORING.md" in f for f in ref_files)
        and any("gary-overslept/ANALYSIS.md" in f for f in ref_files)
        and "7-Step Action Decomposition" in ref_text,
        f"files={ref_files} chars={len(ref_text)}",
    )

    agents_txt = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    ref_readme = (ROOT / "topics/in-this-town/reference/README.md").read_text(encoding="utf-8")
    real_folders = rg.available_reference_folders()
    _report(
        "docs_link_real_reference_folders_no_ghost_links",
        "topics/in-this-town/reference/" in agents_txt
        and "MAKING_A_VIDEO_THAT_IS_NOT_BORING.md" in agents_txt
        and "REFERENCE_BASELINE_CARD.md" in agents_txt
        and "nobody-can-touch-me" not in ref_readme
        and all(f in ref_readme for f in real_folders)
        and len(real_folders) >= 6,
        f"real_folders={sorted(real_folders)}",
    )


def fixture_remaster_v5_anti_slop_and_tester(tmp: Path) -> None:
    """Verify v5 anti-slop, anti-clone, honesty, raw physical continuity, --digest, and tester.py asset embedding."""
    import reference_gate as rg
    import tester as tester_mod

    # 1. --digest includes all 6 reference folders and real on-disk metrics
    digest = rg.build_reference_digest()
    real_folders = sorted(rg.available_reference_folders())
    _report(
        "reference_gate_digest_covers_all_six_real_bundles",
        all(f in digest for f in real_folders) and "1.80s" in digest and "MAKING_A_VIDEO_THAT_IS_NOT_BORING.md" in digest,
        f"len={len(digest)} folders={real_folders}",
    )

    # 2. Synthetic slop project hitting every loophole that previously passed 0 FAIL, 0 WARN
    slop = tmp / "slop-golem-clone"
    (slop / "anim").mkdir(parents=True, exist_ok=True)
    (slop / "sets").mkdir(parents=True, exist_ok=True)
    (slop / "sets" / "market-day.voxel.json").write_text(
        json.dumps({"palette": {"sp": "spruce_planks"}, "ops": [{"op": "block", "at": [0, 1, -2], "block": "sp"}]}),
        encoding="utf-8",
    )
    (slop / "sets" / "mine-tunnel.voxel.json").write_text(
        json.dumps({"palette": {"fn": "furnace[facing=south,lit=true]"}, "ops": [{"op": "block", "at": [3, 0, -2], "block": "fn"}]}),
        encoding="utf-8",
    )
    (slop / "sets" / "gate-night.voxel.json").write_text(
        json.dumps({"palette": {"g": "grass_block"}, "ops": [{"op": "block", "at": [0, -1, 0], "block": "g"}]}),
        encoding="utf-8",
    )
    (slop / "PLAN.md").write_text(
        "# Episode Plan — The Player Who Bought A Broken Iron Golem\n\n"
        "## 1. Story Snapshot\n"
        "- **Cast & scenes (4 distinct base zones):** market, mine-tunnel, gate.\n\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/`: borrowed general ideas and nice pacing style.\n"
        "- `topics/in-this-town/reference/gary-overslept/`: borrowed 1.80s pacing and 145.4 brightness.\n\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "- 5-beat handoff and earned silence included.\n\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- we will animate every single key moment cleanly with strong motion and clear dramatic timing across all shots.\n\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    nar_lines = [
        "# The Player Who Bought A Broken Iron Golem",
        "# clip 01-hook",
        "[01] This player traded every emerald for a broken iron golem.",
        "[02] The smith held out a sword and Leo dropped an emerald.",
        "[03] The golem stood in the square.",
        "[04] Leo slapped up a sign on the post.",
        "[05] Leo walked into the tunnel.",
        "[06] Stone cracked and iron fell.",
        "[07] He smelted two iron ingots inside.",
        "[08] Leo pressed the ingot to his chest.",
        "[09] Cracks ran across his back.",
        "[10] A zombie hit him hard.",
        "[11] Leo slammed the final ingot in.",
        "[12] He launched them back down the road.",
        "[13] He set a red poppy right beside him.",
        "[14] Subscribe if you'd fix a friend nobody else wanted.",
    ]
    (slop / "narration.md").write_text("\n".join(nar_lines) + "\n", encoding="utf-8")
    (slop / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (slop / "anim" / "shots.json").write_text(
        json.dumps({"fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 90, "b": i * 90 - 1, "cam": "wide"} for i in range(1, 15)]}),
        encoding="utf-8",
    )
    s_shots = {
        "01": {"set": "market-day", "cam": {"shot": "wide", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2], "facing": 0}}, "acts": {}, "raw": {}},
        "02": {"set": "market-day", "cam": {"shot": "wide", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
               "acts": {"hero": [{"kind": "reach", "f": 4, "len": 12, "target": [4, 2, 2]}]},
               "raw": {"items": [{"item": "emerald", "from": [0, 1, 2], "land": [0.2, 1.5, -1.6], "f": 10}]}},
        "03": {"set": "market-day", "cam": {"shot": "face_closeup", "subject": "golem-high"}, "figs": {"golem-high": {"at": [0, 0, 2], "facing": 0}}, "acts": {}, "raw": {}},
        "04": {"set": "market-day", "cam": {"shot": "face_closeup", "subject": "golem-high"}, "figs": {"hero": {"at": [0, 0, 3], "facing": 0}},
               "acts": {}, "raw": {"texts": [{"at": [-4, 2.5, -1.4], "face": "+z", "text": "SCRAP"}]}},
        "05": {"set": "mine-tunnel", "cam": {"shot": "three_quarter", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2], "facing": 0}}, "acts": {}, "raw": {}},
        "06": {"set": "mine-tunnel", "cam": {"shot": "low_angle", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
               "acts": {"hero": [{"kind": "mine", "f": 4, "len": 16}]},
               "raw": {"bursts": [{"f": 10, "at": [0, 1, 0], "colors": ["#fff"], "cause": "ore"}]}},
        "07": {"set": "mine-tunnel", "cam": {"shot": "two_shot", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
               "acts": {"hero": [{"kind": "palms", "f": 4, "len": 16}]},
               "raw": {"held": {"hero": [{"f": 0, "item": "iron_pickaxe"}, {"f": 12, "item": "iron_ingot"}]}}},
        "08": {"set": "gate-night", "cam": {"shot": "three_quarter", "subject": "golem-med"}, "figs": {"hero": {"at": [0, 0, 2]}, "golem-med": {"at": [1, 0, 2]}},
               "acts": {}, "raw": {"held": {"hero": [{"f": 0, "item": "iron_ingot"}, {"f": 12}]}}},
        "09": {"set": "gate-night", "cam": {"shot": "high_angle", "subject": "golem-med"}, "figs": {"golem-med": {"at": [0, 0, 2], "facing": 20}}, "acts": {}, "raw": {}},
        "10": {"set": "gate-night", "cam": {"shot": "low_angle", "subject": "golem-low"}, "figs": {"golem-low": {"at": [0, 0, 2]}, "z1": {"at": [2, 0, 2]}}, "acts": {}, "raw": {}},
        "11": {"set": "gate-night", "cam": {"shot": "hero", "subject": "golem"}, "figs": {"hero": {"at": [0, 0, 2]}, "golem": {"at": [1, 0, 2]}},
               "acts": {}, "raw": {"held": {"hero": [{"f": 0, "item": "iron_ingot"}, {"f": 14}]}}},
        "12": {"set": "gate-night", "cam": {"shot": "two_shot", "subject": "z1"}, "figs": {"golem": {"at": [0, 0, 2]}, "z1": {"walk": {"via": [[1, 0, 2], [6, 0, 2]], "speed": 0.15}}}, "acts": {}, "raw": {}},
        "13": {"set": "gate-night", "cam": {"shot": "three_quarter", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2]}},
               "acts": {"hero": [{"kind": "palms", "f": 4, "len": 16}]},
               "raw": {"held": {"hero": [{"f": 0, "item": "poppy"}]}}},
        "14": {"set": "gate-night", "cam": {"shot": "medium", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2]}}, "acts": {}, "raw": {}},
    }
    (slop / "anim" / "autokey.json").write_text(
        json.dumps({
            "frameworkVersion": 4,
            "cast": {
                "hero": {"mob": "player"},
                "golem-high": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"]},
                "golem-med": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_medium"]},
                "golem-low": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_low"]},
                "golem": {"mob": "iron_golem"},
                "z1": {"mob": "zombie"},
            },
            "shots": s_shots,
        }),
        encoding="utf-8",
    )
    sf, sw = rg.check_reference_compliance(slop, strict_flag=True, require_real_shots=True)
    want_codes = (
        "PLAN_ZONE_COUNT_LIE", "REFERENCE_STUDY_UNVERIFIED", "ACTION_PLAN_THIN",
        "PLAN_CLAIM_UNBACKED", "BURST_ALLOWLIST_MISMATCH", "REFERENCE_PLOT_CLONE",
        "NO_EARNED_SILENCE", "CTA_KILLS_PAYOFF", "FLAT_SYNOPSIS_NARRATION",
        "PLACEHOLDER_SHOTS_JSON", "ZONE_CAMP_STREAK", "FLAT_WIDE_REPEAT",
        "DUPLICATE_CLOSEUP", "REACH_TOO_FAR", "ITEM_INSIDE_BLOCK",
        "SLAP_SIGN_UNANIMATED", "BLOCK_BREAK_UNANIMATED", "HELD_ITEM_MORPH",
        "SMELT_UNANIMATED", "VARIANT_SWAP_BEFORE_CONTACT", "BACK_REVEAL_FACING_FRONT",
        "VARIANT_HEAL_NO_CAUSE", "KNOCKBACK_UNANIMATED", "PLACE_UNANIMATED",
    )
    missing = [c for c in want_codes if not any(c in ln for ln in sf)]
    _report("reference_gate_v5_catches_all_slop_and_physical_cheats", not missing, f"missing={missing} fails={len(sf)} warns={len(sw)}")

    # 3. Genuine original fw4 12-cue short with earned silence, real files cited, real handoff, varied framing passes!
    clean = tmp / "clean-original-fw4"
    (clean / "anim").mkdir(parents=True, exist_ok=True)
    (clean / "PLAN.md").write_text(
        "# Episode Plan — One Pumpkin For Rain\n\n"
        "## 1. Story Snapshot\n"
        "- **Cast & scenes (2 distinct base zones):** alley, cottage.\n\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/enderman-parents/` (`ANALYSIS.md`): borrowed vertical height framing and silent pumpkin clue.\n"
        "- `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/` (`HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md`): borrowed wait 2.0 earned silence and zero-CTA ending.\n\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- drop crate (02): carries crate -> storm starts -> shoulders dip -> releases crate -> lands at f=10 -> cat jumps -> crate stays open.\n"
        "- hand pumpkin (06): holds pumpkin -> hears thunder -> lifts chest-high -> extends forward -> switch at f=12 -> friend gasps -> friend keeps wearing.\n"
        "- open door (10): waits outside -> knock heard -> leans back -> pulls latch -> swings open f=8 -> warm light spills -> door stays ajar.\n\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    (clean / "narration.md").write_text(
        "# One Pumpkin For Rain\n\n"
        "# clip 01-hook\n"
        "[01] Why won't our tall baker step outside without a carved pumpkin?\n"
        "[02] Rain hits the alley and he's already bolting for cover.\n"
        "[03] \"Hold the door!\" he yelled over the thunder.\n"
        "[04] I didn't understand until I spotted the tiny burn marks.\n"
        "[05] So I grabbed the last pumpkin off the shelf.\n"
        "[06] I handed it straight across the wet step.\n"
        "[07] \"Wait... what about you?\" he whispered.\n"
        "# clip 02-silence wait 1.2\n"
        "[08] Nothing moved except the rain on my coat.\n"
        "[09] He tilted the pumpkin right back over my head.\n"
        "[10] Then he opened the cottage door and pulled me inside.\n"
        "[11] Neither of us needed a umbrella ever again.\n"
        "[12] Warm bread waited on the shelf while rain hammered the glass.\n",
        encoding="utf-8",
    )
    c_shots = {}
    presets = ["three_quarter", "two_shot", "low_angle", "over_shoulder", "medium", "two_shot", "face_closeup", "high_angle", "hero", "three_quarter", "medium", "two_shot"]
    c_pool = ["sigh", "hipsHands", "shrug", "patChest", "wipeBrow", "lookUp", "armsCrossed", "doubleTake", "headDrop", "point", "wave", "lean"]
    for i in range(1, 13):
        sid = f"{i:02d}"
        raw = {}
        if i == 6:
            raw = {"held": {"hero": [{"f": 0, "item": "carved_pumpkin"}, {"f": 12}], "baker": [{"f": 12, "item": "carved_pumpkin"}]}, "shake": [{"f": 12, "len": 6, "amp": 0.03}]}
        elif i == 1:
            raw = {"worldMarks": [{"at": [0, 2.2, 2], "text": "RAIN", "color": "#93c5fd", "from": 4}]}
        c_shots[sid] = {
            "set": "alley-rain" if i <= 6 else "cottage-warm",
            "cam": {"shot": presets[i - 1], "subject": "hero" if i % 2 else "two:hero,baker", "fov": 48, "fovTo": 41, "azimuth": -18, "azimuthTo": 18},
            "figs": (
                {"hero": {"walk": {"via": [[0, 0, 2], [-1.0, 0, 2]], "start": 0, "speed": 0.05}}, "baker": {"at": [1.5, 0, 2], "facing": 90}}
                if (i % 2 == 0 and i != 6) else {"hero": {"at": [0, 0, 2], "facing": 0}, "baker": {"at": [1.5, 0, 2], "facing": 90}}
            ),
            "acts": {
                "hero": [{"kind": "lookHands", "f": 0, "len": 12}, {"kind": c_pool[(i - 1) % len(c_pool)], "f": 14, "len": 14}, {"kind": c_pool[(i + 2) % len(c_pool)], "f": 44, "len": 16}, {"kind": "expr", "f": 4, "expr": "worried" if i <= 6 else "happy"}],
                "baker": [{"kind": "reach", "f": 4, "len": 12}, {"kind": "headShake", "f": 20}, {"kind": c_pool[(i + 5) % len(c_pool)], "f": 44, "len": 16}],
            },
            "raw": raw,
        }
    (clean / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (clean / "anim" / "shots.json").write_text(
        json.dumps({"fps": 30, "shots": (lambda durs: [
            {"id": f"{i:02d}", "a": sum(durs[:i - 1]), "b": sum(durs[:i]) - 1, "cam": presets[i - 1]}
            for i in range(1, 13)
        ])([36, 48, 54, 42, 66, 78, 39, 57, 45, 72, 36, 60])}),
        encoding="utf-8",
    )
    (clean / "anim" / "autokey.json").write_text(
        json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}, "baker": {"mob": "villager"}}, "shots": c_shots}),
        encoding="utf-8",
    )
    cf, cw = rg.check_reference_compliance(clean, strict_flag=True, require_real_shots=True)
    _report("reference_gate_v5_accepts_original_clean_fw4_short", not cf and not cw, f"fails={cf} warns={cw}")

    # 4. tester.py embeds iron_golem crackiness overlays + item/block sprites cleanly without touching master tester.html
    sample_files = [[
        "anim/autokey.json",
        json.dumps({
            "cast": {"g": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"]}},
            "shots": {"01": {"raw": {"held": {"h": [{"f": 0, "item": "emerald"}, {"f": 5, "item": "poppy"}]}, "items": [{"item": "iron_ingot"}]}}},
        }),
    ]]
    ent = tester_mod.collect_embed_entity_textures(sample_files)
    itx = tester_mod.collect_embed_item_textures(sample_files)
    master_html = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    _report(
        "tester_embeds_golem_crackiness_and_item_sprites_master_clean",
        "entity/iron_golem/iron_golem_crackiness_high" in ent
        and "emerald" in itx and "iron_ingot" in itx and "poppy" in itx
        and "data:image/png;base64" not in master_html
        and "_loadItemSpriteMat" in master_html
        and "fxState.texts" in master_html
        and "_resolveGenSubject" in master_html,
        f"ent_crack={'entity/iron_golem/iron_golem_crackiness_high' in ent} itx={sorted(itx.keys())}",
    )


def fixture_v6_review_regressions(tmp: Path) -> None:
    """Verify every bug found in the v5 review pass is genuinely fixed (zero regressions, zero loopholes)."""
    import re
    import beatkit
    import reference_gate as rg
    import tester as tester_mod

    # 1. Carved air interior in voxel.json must NOT false-flag ITEM_INSIDE_BLOCK (and removed furnace must NOT count as furnace!)
    carve = tmp / "v6-carve"
    (carve / "anim").mkdir(parents=True, exist_ok=True)
    (carve / "sets").mkdir(parents=True, exist_ok=True)
    (carve / "sets" / "cave-a.voxel.json").write_text(
        json.dumps({
            "palette": {"st": "stone", "air": "air", "fn": "furnace"},
            "ops": [
                {"op": "fill", "from": [-3, 0, -3], "to": [3, 4, 3], "block": "st"},
                {"op": "block", "at": [1, 1, 1], "block": "fn"},
                {"op": "fill", "from": [-2, 1, -2], "to": [2, 3, 2], "block": "air"},
            ],
        }),
        encoding="utf-8",
    )
    solids, furnaces = rg._solid_voxel_set(carve / "sets" / "cave-a.voxel.json")
    _report(
        "v6_solid_voxel_set_respects_carved_air_overwrite",
        (0, 1, 0) not in solids and (1, 1, 1) not in solids and (1, 1, 1) not in furnaces and (-3, 0, -3) in solids,
        f"solids_has_010={(0,1,0) in solids} furnaces={furnaces}",
    )

    # 2. VARIANT_SWAP_BEFORE_CONTACT must ACCEPT the exact fix it recommends (`hidden: True` at f=0 -> reveal at contact)
    swap_ok = tmp / "v6-swap-ok"
    (swap_ok / "anim").mkdir(parents=True, exist_ok=True)
    (swap_ok / "sets").mkdir(parents=True, exist_ok=True)
    (swap_ok / "PLAN.md").write_text(
        "# Plan\n## 1. Story Snapshot\n- Two zones: yard, shed.\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): upright potion prop and burst allowlist.\n"
        "- `topics/in-this-town/reference/gary-overslept/`: 1.80s median cuts and 145.4 bright opening.\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- repair (02): cracked -> approaches -> lifts ingot -> presses chest -> contact f=12 -> sparks -> healed.\n"
        "## 5. Burst Allowlist\n- **02:** partial repair spark\n",
        encoding="utf-8",
    )
    (swap_ok / "narration.md").write_text(
        "# Fix Test\n# clip 01-a\n[01] Why did the iron guard stand still?\n[02] I pressed one ingot in and a crack sealed.\n",
        encoding="utf-8",
    )
    (swap_ok / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (swap_ok / "anim" / "autokey.json").write_text(
        json.dumps({
            "frameworkVersion": 4,
            "cast": {
                "hero": {"mob": "player"},
                "golem-high": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"]},
                "golem-med": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_medium"]},
            },
            "shots": {
                "01": {
                    "set": "yard-day",
                    "cam": {"shot": "three_quarter", "subject": "golem-high"},
                    "figs": {"hero": {"at": [-1, 0, 2], "facing": 60}, "golem-high": {"at": [0, 0, 2], "facing": -60}},
                    "acts": {},
                    "raw": {},
                },
                "02": {
                    "set": "shed-day",
                    "cam": {"shot": "two_shot", "subject": "two:hero,golem-high"},
                    "figs": {
                        "hero": {"at": [-1, 0, 2], "facing": 90},
                        "golem-high": {"at": [0.4, 0, 2], "facing": -90, "keys": [{"f": 0, "hidden": False}, {"f": 12, "hidden": True}]},
                        "golem-med": {"at": [0.4, 0, 2], "facing": -90, "hidden": True, "keys": [{"f": 0, "hidden": True}, {"f": 12, "hidden": False}]},
                    },
                    "acts": {},
                    "raw": {
                        "held": {"hero": [{"f": 0, "item": "iron_ingot"}, {"f": 12}]},
                        "bursts": [{"f": 12, "at": [0.4, 1.5, 2], "cause": "repair"}],
                    },
                },
            },
        }),
        encoding="utf-8",
    )
    sf_ok, sw_ok = rg.check_reference_compliance(swap_ok, strict_flag=True)
    _report(
        "v6_hidden_variant_swap_and_bold_burst_allowlist_pass",
        not sf_ok and not sw_ok,
        f"fails={sf_ok} warns={sw_ok}",
    )

    # 3. Verify bypass closures: bare ANALYSIS.md / buzzword "5-beat" / prop-less handoff / leading silence /
    #    title clone / near-miss CTA / 24-line 2-contraction synopsis / facing=360 & two: back-reveal /
    #    TEXT_INSIDE_BLOCK / SIGN_FLIP_BEFORE_CONTACT / missing shots.json on require_real_shots
    bad = tmp / "v6-bypasses"
    (bad / "anim").mkdir(parents=True, exist_ok=True)
    (bad / "sets").mkdir(parents=True, exist_ok=True)
    (bad / "sets" / "market-day.voxel.json").write_text(
        json.dumps({"palette": {"sb": "stone_bricks"}, "ops": [{"op": "block", "at": [-4, 2, -2], "block": "sb"}]}),
        encoding="utf-8",
    )
    (bad / "sets" / "cave-night.voxel.json").write_text(
        json.dumps({"palette": {"st": "stone"}, "ops": [{"op": "block", "at": [0, -1, 0], "block": "st"}]}),
        encoding="utf-8",
    )
    (bad / "PLAN.md").write_text(
        "# Episode Plan — The Boy Who Bought A Broken Golem\n\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`ANALYSIS.md`): borrowed 5-beat and 7-step nice pacing.\n"
        "- `topics/in-this-town/reference/creeper-parents/` (`ANALYSIS.md`): borrowed general ideas and good style.\n\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n- 5-beat handoff and earned silence\n\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- act (01): a -> b -> c -> d -> e -> f.\n"
        "- act (02): a -> b -> c -> d -> e -> f.\n"
        "- act (03): a -> b -> c -> d -> e -> f.\n\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    nar_lines = ["# The Boy Who Bought A Broken Golem", "# clip 01-lead wait 1.5"]
    nar_lines.append("[01] This kid traded every emerald for a broken golem.")
    for i in range(2, 12):
        nar_lines.append(f"[{i:02d}] He walked down the lane and looked at the cracks.")
    nar_lines[6] = "[05] Cracks ran across his back in the lantern glow."
    nar_lines[7] = "[06] He flipped the sign at sunrise."
    nar_lines.append("[12] Subscribe if you'd save a wolf in the rain.")
    (bad / "narration.md").write_text("\n".join(nar_lines) + "\n", encoding="utf-8")
    b_shots = {}
    b_presets = ["three_quarter", "two_shot", "low_angle", "medium", "two_shot", "three_quarter", "high_angle", "hero", "medium", "two_shot", "face_closeup", "low_angle"]
    for i in range(1, 13):
        sid = f"{i:02d}"
        figs = {"hero": {"at": [-3.0, 0.0, -1.0], "facing": 180}, "golem-med": {"at": [0.0, 0.0, 2.0], "facing": 360}}
        acts = {}
        raw = {}
        if i == 2:
            acts = {"hero": [{"kind": "present"}, {"kind": "lookHands"}], "golem-med": [{"kind": "reach"}]}
        if i == 4:
            raw = {"texts": [{"at": [-4.0, 2.5, -1.45], "face": "+z", "text": "SCRAP"}]}
        if i == 5:
            figs["golem-med"]["facing"] = 360
        if i == 6:
            raw = {"texts": [{"at": [-4.0, 2.5, -1.45], "face": "+z", "text": "SAFE"}]}
        b_shots[sid] = {
            "set": "market-day" if i <= 6 else "cave-night",
            "cam": {"shot": b_presets[i - 1], "subject": "two:hero,golem-med" if i == 5 else "hero"},
            "figs": figs,
            "acts": acts,
            "raw": raw,
        }
    (bad / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (bad / "anim" / "autokey.json").write_text(
        json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}, "golem-med": {"mob": "iron_golem"}}, "shots": b_shots}),
        encoding="utf-8",
    )
    bf, _ = rg.check_reference_compliance(bad, strict_flag=True, require_real_shots=True)
    b_txt = "\n".join(bf)
    need = [
        "REFERENCE_STUDY_UNVERIFIED",
        "PLAN_CLAIM_UNBACKED",
        "NO_EARNED_SILENCE",
        "REFERENCE_PLOT_CLONE",
        "FLAT_SYNOPSIS_NARRATION",
        "BACK_REVEAL_FACING_FRONT",
        "TEXT_INSIDE_BLOCK",
        "SIGN_FLIP_BEFORE_CONTACT",
        "PLACEHOLDER_SHOTS_JSON",
    ]
    miss = [k for k in need if k not in b_txt]
    _report("v6_all_bypass_closures_caught", not miss, f"miss={miss} fails={len(bf)}")

    # 4. ship_check.py passes require_real_shots=True, beatkit template uses pause>=0.7 on silence=True,
    #    REFERENCE_BASELINE_CARD.md has no duplicate '## 2.' heading
    ship_txt = (ROOT / "scripts" / "ship_check.py").read_text(encoding="utf-8")
    card_txt = (ROOT / "docs" / "REFERENCE_BASELINE_CARD.md").read_text(encoding="utf-8")
    tpl_txt = (ROOT / "templates" / "beat_film_template.py").read_text(encoding="utf-8")
    h2_count = len(re.findall(r"^##\s+2\.", card_txt, re.M))
    _report(
        "v6_ship_check_card_and_beat_template_aligned",
        "require_real_shots=True" in ship_txt
        and h2_count == 1
        and "pause=1.20" in tpl_txt,
        f"ship_req={'require_real_shots=True' in ship_txt} h2={h2_count}",
    )

    # 5. beatkit warns when silence=True has pause < 0.7
    short_sil = beatkit.BeatFilm(
        title="Short Silence Test",
        topic="in-this-town",
        premise="x", hook_rule="x", cost_act="x", witness="x", payoff="x",
        setup_payoff=[("a", "b"), ("c", "d")],
        cast={"hero": "itt_hero"},
        scenes={"lane": beatkit.SceneSpec("organic_village", sky="day")},
        beats=[beatkit.Beat(say="Why did the cat stop?", scene="lane", action=beatkit.talk("hero"), silence=True, pause=0.25)],
    )
    _, bk_warns = beatkit.validate_film(short_sil)
    _report("v6_beatkit_warns_short_silence", any("silence=True" in w and "0.70s" in w for w in bk_warns), f"warns={bk_warns}")

    # 6. tester.py strips minecraft:/item//block/ prefixes AND master tester.html fixes disposal/HOLD/texts/block-fallback/camera
    pref_files = [[
        "anim/autokey.json",
        json.dumps({"shots": {"01": {"raw": {"held": {"h": [{"f": 0, "item": "minecraft:emerald"}, {"f": 4, "item": "block/poppy"}, {"f": 8, "item": "item/iron_ingot"}]}}}}}),
    ]]
    pref_itx = tester_mod.collect_embed_item_textures(pref_files)
    mhtml = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    _report(
        "v6_tester_shared_mat_hold_texts_fallback_and_camera_fixes",
        sorted(pref_itx.keys()) == ["emerald", "iron_ingot", "poppy"]
        and "sharedItemMat" in mhtml
        and "villager: ['arms', [0, 3.5, -6.2]]" in mhtml
        and "fxState.texts" in mhtml and "tx.mesh.visible" in mhtml
        and "_itemBlockTexUrl" in mhtml
        and "-(rs.facing || 0) * rad" in mhtml
        and "Math.cos(elr) * Math.sin(th) * baseDist" in mhtml
        and "data:image/png;base64" not in mhtml,
        f"pref_itx={sorted(pref_itx.keys())}",
    )


def fixture_v7_engine_and_calibration_fixes(tmp: Path) -> None:
    """Verify engine grip/upright/potion-overlay fixes, ANALYSIS.md generic-word bypass closure, and reference calibration."""
    import reference_gate as rg

    # 1. _line_verifies_reference closes bare ANALYSIS.md + generic single/paired words while keeping real grounded lines passing.
    corpus = rg._load_reference_corpus(rg.REF_DIR)
    z_key = "the-player-who-sold-everything-for-a-zombie"
    c_key = "creeper-parents"
    e_key = "enderman-parents"
    bad_lines = [
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): daylight"),
        (c_key, f"- `topics/in-this-town/reference/{c_key}/` (`ANALYSIS.md`): mob"),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): daylight mob"),
        (c_key, f"- `topics/in-this-town/reference/{c_key}/` (`ANALYSIS.md`): borrowed nice mobs and daylight style."),
    ]
    good_lines = [
        (e_key, f"- `topics/in-this-town/reference/{e_key}/` (`ANALYSIS.md`): borrowed vertical height framing and silent pumpkin clue."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): upright potion readability and burst allowlist."),
    ]
    bad_ok = all(not rg._line_verifies_reference(ln, k, corpus[k]) for k, ln in bad_lines)
    good_ok = all(rg._line_verifies_reference(ln, k, corpus[k]) for k, ln in good_lines)
    _report("v7_analysis_md_generic_word_bypass_closed", bad_ok and good_ok, f"bad_ok={bad_ok} good_ok={good_ok}")

    # 2. Calibration against real reference bundles (no self-match, no false CTA/hook/continuous-move/wide-payoff FAILs).
    zf, _zw = rg.check_reference_compliance(rg.REF_DIR / z_key / "source", strict_flag=True, fw_ver=4)
    of, ow = rg.check_reference_compliance(rg.REF_DIR / "how-to-make-a-perfect-short-by-the-owner" / "source", strict_flag=True, fw_ver=4)
    z_txt = "\n".join(zf)
    o_codes = [ln.split("FAIL: ", 1)[1].split(":", 1)[0].split(" ", 1)[0] for ln in of]
    _report(
        "v7_reference_bundle_calibration",
        "REFERENCE_PLOT_CLONE" not in z_txt
        and "CTA_KILLS_PAYOFF" not in z_txt
        and "FLAT_WIDE_REPEAT" not in z_txt
        and "NO_EARNED_SILENCE" in z_txt
        and "SINGLE_BASE_ZONE" in z_txt
        and (set(o_codes) - {"ACT_DEAD_TAIL_FREEZE", "SINGLE_ACTOR_REAR_ANGLE", "HELD_PROP_NOT_RENDERED", "EXCESSIVE_LOOK_CAM", "ACTOR_PHASING", "SIDE_PROFILE_SPAM", "STATIC_BLOCKING", "SHOT_TYPE_REPEAT_STREAK", "SHOTS_JSON_WIDE_SPAM", "ROBOTIC_CRABWALK_MOONWALK", "WALK_ANIM_IN_PLACE"}) == {"PLAN_MISSING"}
        and any("VARIANT_HEAL_NO_CAUSE" in w for w in ow),
        f"z_fails={len(zf)} o_codes={o_codes} ow={ow}",
    )

    # 3. Anti-bypass checks for every calibrated rule (ensure none opened a cheat hole).
    def _mk_cal(name: str, topic: str, cues: list[str], shots: dict, cast: dict | None = None) -> tuple[list[str], list[str]]:
        p = tmp / name
        (p / "anim").mkdir(parents=True, exist_ok=True)
        (p / "PLAN.md").write_text(
            "# Plan\n## 1. Story Snapshot\n- Two zones: alley, hut.\n"
            "## 2. Reference Study Ledger\n"
            f"- `topics/in-this-town/reference/{e_key}/` (`ANALYSIS.md`): vertical height framing and silent pumpkin clue.\n"
            f"- `topics/in-this-town/reference/{z_key}/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): upright potion prop and burst allowlist.\n"
            "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
            "## 4. 7-Step Key-Verb Action Plan\n"
            "- a (01): s1 -> s2 -> s3 -> s4 -> s5 -> s6.\n"
            "- b (02): s1 -> s2 -> s3 -> s4 -> s5 -> s6.\n"
            "- c (03): s1 -> s2 -> s3 -> s4 -> s5 -> s6.\n"
            "## 5. Burst Allowlist\n- none\n",
            encoding="utf-8",
        )
        lines = ["# Fresh Original Tale", "# clip 01-a"] + cues
        (p / "narration.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        (p / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": topic}), encoding="utf-8")
        (p / "anim" / "autokey.json").write_text(
            json.dumps({"frameworkVersion": 4, "cast": cast or {"hero": {"mob": "player"}}, "shots": shots}),
            encoding="utf-8",
        )
        return rg.check_reference_compliance(p, strict_flag=True, fw_ver=4)

    # 3a. server-lore Subscribe over tender poppy ending MUST FAIL; over non-tender friend triumph ending MUST PASS CTA check.
    base_12 = [f"[{i:02d}] \"Wait!\" he didn't move past the lantern?" if i == 1 else f"[{i:02d}] He crossed the alley toward the warm hut." for i in range(1, 12)]
    base_12.append("# clip 02-silence wait 1.0")
    base_shots_12 = {
        f"{i:02d}": {
            "set": "alley-day" if i <= 6 else "hut-dawn",
            "cam": {"shot": ["three_quarter", "two_shot", "low_angle", "medium"][i % 4], "subject": "hero"},
            "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
            "acts": {}, "raw": {},
        }
        for i in range(1, 13)
    }
    sl_tender_f, _ = _mk_cal("cal-sl-tender", "server-lore", base_12[:-2] + ["[11] He set a poppy beside the grave.", "[12] Subscribe to cheer him up."], base_shots_12)
    sl_ok_f, _ = _mk_cal("cal-sl-ok", "server-lore", base_12[:-1] + ["[12] Subscribe if you'd build a bridge too."], base_shots_12)
    itt_f, _ = _mk_cal("cal-itt-cta", "in-this-town", base_12[:-2] + ["[11] He felt safe with his friend.", "[12] Subscribe to join the squad."], base_shots_12)

    # 3b. Wide->wide mid-film (different subjects) & final-shot (same subject) FAIL; final-shot (diff subject) PASSES.
    w_shots = json.loads(json.dumps(base_shots_12))
    w_shots["03"]["cam"] = {"shot": "wide", "subject": "hero"}
    w_shots["04"]["cam"] = {"shot": "wide", "subject": "other"}
    w_shots["11"]["cam"] = {"shot": "wide", "subject": "hero"}
    w_shots["12"]["cam"] = {"shot": "wide", "subject": "hero"}
    wf_bad, _ = _mk_cal("cal-wide-bad", "server-lore", base_12[:-1] + ["[12] The gate stood open at dawn."], w_shots)
    w_ok = json.loads(json.dumps(base_shots_12))
    w_ok["11"]["cam"] = {"shot": "wide", "subject": "a"}
    w_ok["12"]["cam"] = {"shot": "wide", "subject": "b"}
    wf_ok, _ = _mk_cal("cal-wide-ok", "server-lore", base_12[:-1] + ["[12] The gate stood open at dawn."], w_ok)

    # 3c. Continuous follow_rear passes ONLY when move != 'cut' and azimuthTo==azimuth & fovTo==fov.
    fr_bad = json.loads(json.dumps(base_shots_12))
    fr_bad["03"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 150, "azimuthTo": 160, "fov": 60, "fovTo": 64}
    fr_bad["04"]["cam"] = {"shot": "follow_rear", "subject": "hero", "move": "cut", "azimuth": 160, "azimuthTo": 168, "fov": 64, "fovTo": 68}
    fr_bad["08"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 150, "azimuthTo": 155, "fov": 60, "fovTo": 62}
    fr_bad["09"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 160, "azimuthTo": 168, "fov": 62, "fovTo": 66}
    frf_bad, _ = _mk_cal("cal-fr-bad", "in-this-town", base_12[:-1] + ["[12] The lantern shone outside."], fr_bad)
    fr_ok = json.loads(json.dumps(base_shots_12))
    fr_ok["03"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 150, "azimuthTo": 160, "fov": 60, "fovTo": 64}
    fr_ok["04"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 160, "azimuthTo": 168, "fov": 64, "fovTo": 68}
    frf_ok, _ = _mk_cal("cal-fr-ok", "in-this-town", base_12[:-1] + ["[12] The lantern shone outside."], fr_ok)

    # 3d. Same-set silent heal with "next morning" still FAILS; cross-set with "next morning" WARNs only.
    g_cast = {"hero": {"mob": "player"}, "golem-cracked": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"]}, "golem": {"mob": "iron_golem"}}
    h_same = json.loads(json.dumps(base_shots_12))
    h_same["02"]["figs"] = {"golem-cracked": {"at": [0, 0, 2]}}
    h_same["03"]["figs"] = {"golem": {"at": [0, 0, 2]}}
    h_cross = json.loads(json.dumps(h_same))
    h_cross["03"]["set"] = "hut-dawn"
    cues_skip = list(base_12[:-1]) + ["[12] The lantern shone outside."]
    cues_skip[2] = "[03] The next morning, we stepped outside."
    hsf, _ = _mk_cal("cal-heal-same", "in-this-town", cues_skip, h_same, g_cast)
    hcf, hcw = _mk_cal("cal-heal-cross", "in-this-town", cues_skip, h_cross, g_cast)

    # 3e. Dict-order toggling between two actors 20m apart with same subject='hero' MUST still FAIL ZONE_CAMP_STREAK.
    tgl = json.loads(json.dumps(base_shots_12))
    for i in range(1, 8):
        sid = f"{i:02d}"
        tgl[sid]["set"] = "alley-day"
        tgl[sid]["cam"] = {"shot": ["three_quarter", "two_shot", "low_angle", "medium"][i % 4], "subject": "hero"}
        if i % 2:
            tgl[sid]["figs"] = {"hero": {"at": [0, 0, 2]}, "far": {"at": [25, 0, 2]}}
        else:
            tgl[sid]["figs"] = {"far": {"at": [25, 0, 2]}, "hero": {"at": [0, 0, 2]}}
    tgf, _ = _mk_cal("cal-toggle", "in-this-town", base_12[:-1] + ["[12] The lantern shone outside."], tgl)

    # 3f. Flat summary hook still FAILS; conflict hook ("hated") PASSES.
    hf_bad, _ = _mk_cal("cal-hook-bad", "in-this-town", ["[01] Leo walked down the lane today."] + base_12[1:-1] + ["[12] The lantern shone outside."], base_shots_12)
    hf_ok, _ = _mk_cal("cal-hook-ok", "in-this-town", ["[01] In this town, I was hated by others."] + base_12[1:-1] + ["[12] The lantern shone outside."], base_shots_12)

    anti_ok = (
        any("CTA_KILLS_PAYOFF" in x for x in sl_tender_f)
        and not any("CTA_KILLS_PAYOFF" in x for x in sl_ok_f)
        and any("CTA_KILLS_PAYOFF" in x for x in itt_f)
        and sum(1 for x in wf_bad if "FLAT_WIDE_REPEAT" in x) == 2
        and not any("FLAT_WIDE_REPEAT" in x for x in wf_ok)
        and sum(1 for x in frf_bad if "SAME_FRAMING_REPEAT" in x) == 2
        and not any("SAME_FRAMING_REPEAT" in x for x in frf_ok)
        and any("VARIANT_HEAL_NO_CAUSE" in x for x in hsf)
        and not any("VARIANT_HEAL_NO_CAUSE" in x for x in hcf)
        and any("VARIANT_HEAL_NO_CAUSE" in x for x in hcw)
        and any("ZONE_CAMP_STREAK" in x for x in tgf)
        and any("HOOK_WEAK_SUMMARY" in x for x in hf_bad)
        and not any("HOOK_WEAK_SUMMARY" in x for x in hf_ok)
    )
    _report(
        "v7_calibration_rules_block_all_bypasses",
        anti_ok,
        f"sl_t={sl_tender_f} sl_ok={sl_ok_f} wf_bad={wf_bad} frf_bad={frf_bad} hsf={hsf} hcf={hcf} tgf={tgf} hf_bad={hf_bad} hf_ok={hf_ok}",
    )

    # 4. Engine source contracts match ANALYSIS.md §4 & MAKING_A_VIDEO_THAT_IS_NOT_BORING.md §6.2 + synced tester hex.
    actors_ts = (ROOT / "src/minecraft/Actors.tsx").read_text(encoding="utf-8")
    mob_ts = (ROOT / "src/minecraft/mobs/Mob.tsx").read_text(encoding="utf-8")
    item_ts = (ROOT / "src/minecraft/props/Item.tsx").read_text(encoding="utf-8")
    items_ts = (ROOT / "src/minecraft/Items.tsx").read_text(encoding="utf-8")
    types_ts = (ROOT / "src/minecraft/types.ts").read_text(encoding="utf-8")
    compile_ts = (ROOT / "src/director/minecraft/compile.ts").read_text(encoding="utf-8")
    tester_html = (ROOT / "tools/tester/tester.html").read_text(encoding="utf-8")
    _report(
        "v7_engine_held_item_upright_and_potion_overlay_tint",
        '16 * s * 0.82, [0, 0]' in actors_ts
        and 'emissive: 0.18' in actors_ts
        and 'flatVillager' in actors_ts
        and 'model.rig === "humanoid" && g === "item"' in mob_ts
        and 'held.userData.itemFist = new THREE.Vector3(-1, 10 - by, 0)' in mob_ts
        and 'new THREE.Vector3(0, -0.4, 2.6).applyQuaternion(held.quaternion)' in mob_ts
        and '(g !== "hang" && g !== "item") || !held.parent' in mob_ts
        and 'export const compositeItemTexture' in item_ts
        and 'mat.userData.item = true' in item_ts
        and 'spriteOverlayTint' in items_ts
        and 'spriteOverlayTint?: string' in types_ts
        and 'it.layers[0] === "item/potion_overlay"' in compile_ts
        and '"#b784ff"' in compile_ts
        and "'#b784ff'" in tester_html
        and "data:image/png;base64" not in tester_html,
    )


def fixture_v8_review_fixes(tmp: Path) -> None:
    """Verify deep review fixes: generic-pair ledger bypasses, static azimuthTo bypass, pocket spoofing/ping-pong, same-zone heal skip, server-lore tender CTA, and Mob.tsx forward item anchor."""
    import reference_gate as rg
    import shutil as _shutil
    import subprocess as _subprocess

    corpus = rg._load_reference_corpus(rg.REF_DIR)
    z_key = "the-player-who-sold-everything-for-a-zombie"
    g_key = "gary-overslept"
    m_key = "monster-village-part-1"
    c_key = "creeper-parents"

    # 1. Generic 2-word pairs + trivial round percentages MUST fail _line_verifies_reference()
    bad_pairs = [
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed bright opening."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed frame night."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed shot time."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed first line."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed wide close."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed player hand."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed new view."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed camera angle."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed zombie villager."),
        (z_key, f"- `topics/in-this-town/reference/{z_key}/` (`ANALYSIS.md`): borrowed 100% pacing."),
        (g_key, f"- `topics/in-this-town/reference/{g_key}/` (`ANALYSIS.md`): borrowed bright opening."),
        (m_key, f"- `topics/in-this-town/reference/{m_key}/` (`ANALYSIS.md`): borrowed bright opening."),
        (c_key, f"- `topics/in-this-town/reference/{c_key}/` (`ANALYSIS.md`): borrowed first line."),
        (c_key, f"- `topics/in-this-town/reference/{c_key}/` (`ANALYSIS.md`): borrowed wide close."),
    ]
    leaked = [(f, ln) for f, ln in bad_pairs if rg._line_verifies_reference(ln, f, corpus[f])]
    _report("v8_reference_ledger_blocks_generic_pairs", not leaked, f"leaked={leaked}")

    def _mk_v8(name: str, topic: str, cues: list[str], shots: dict, cast: dict | None = None) -> tuple[list[str], list[str]]:
        p = tmp / name
        (p / "anim").mkdir(parents=True, exist_ok=True)
        (p / "PLAN.md").write_text(
            "# Plan\n## 1. Story Snapshot\n- Two zones: alley, hut.\n"
            "## 2. Reference Study Ledger\n"
            f"- `topics/in-this-town/reference/enderman-parents/` (`ANALYSIS.md`): vertical height framing and silent pumpkin clue.\n"
            f"- `topics/in-this-town/reference/{z_key}/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): upright potion prop and burst allowlist.\n"
            "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
            "## 4. 7-Step Key-Verb Action Plan\n"
            "- a (01): s1 -> s2 -> s3 -> s4 -> s5 -> s6.\n"
            "- b (02): s1 -> s2 -> s3 -> s4 -> s5 -> s6.\n"
            "- c (03): s1 -> s2 -> s3 -> s4 -> s5 -> s6.\n"
            "## 5. Burst Allowlist\n- none\n",
            encoding="utf-8",
        )
        (p / "narration.md").write_text("\n".join(["# Fresh Original Tale", "# clip 01-a"] + cues) + "\n", encoding="utf-8")
        (p / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": topic}), encoding="utf-8")
        (p / "anim" / "autokey.json").write_text(
            json.dumps({"frameworkVersion": 4, "cast": cast or {"hero": {"mob": "player"}}, "shots": shots}),
            encoding="utf-8",
        )
        return rg.check_reference_compliance(p, strict_flag=True, fw_ver=4)

    base_cues = [f"[{i:02d}] \"Wait!\" he didn't move past the lantern?" if i == 1 else f"[{i:02d}] He crossed the alley toward the warm hut." for i in range(1, 12)] + ["# clip 02-silence wait 1.0", "[12] The lantern shone outside."]
    base_shots = {
        f"{i:02d}": {
            "set": "alley-day" if i <= 6 else "hut-dawn",
            "cam": {"shot": ["three_quarter", "two_shot", "low_angle", "medium"][i % 4], "subject": "hero"},
            "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
            "acts": {}, "raw": {},
        }
        for i in range(1, 13)
    }

    # 2. Static azimuth==azimuthTo & fov==fovTo MUST still FAIL SAME_FRAMING_REPEAT; elevation jump MUST FAIL; real pullback PASSES.
    st_shots = json.loads(json.dumps(base_shots))
    st_shots["03"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 18, "azimuthTo": 18, "fov": 50, "fovTo": 50}
    st_shots["04"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 18, "azimuthTo": 18, "fov": 50, "fovTo": 50}
    el_shots = json.loads(json.dumps(base_shots))
    el_shots["03"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 150, "azimuthTo": 160, "elevation": 10, "elevationTo": 12, "fov": 60, "fovTo": 64}
    el_shots["04"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 160, "azimuthTo": 168, "elevation": 28, "elevationTo": 30, "fov": 64, "fovTo": 68}
    mv_shots = json.loads(json.dumps(base_shots))
    mv_shots["03"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 150, "azimuthTo": 160, "elevation": 16, "elevationTo": 18, "fov": 60, "fovTo": 64}
    mv_shots["04"]["cam"] = {"shot": "follow_rear", "subject": "hero", "azimuth": 160, "azimuthTo": 168, "elevation": 18, "elevationTo": 20, "fov": 64, "fovTo": 68}
    stf, _ = _mk_v8("v8-fr-static", "in-this-town", base_cues, st_shots)
    elf, _ = _mk_v8("v8-fr-elev", "in-this-town", base_cues, el_shots)
    mvf, _ = _mk_v8("v8-fr-move", "in-this-town", base_cues, mv_shots)
    _report(
        "v8_same_framing_blocks_static_azimuth_to",
        any("SAME_FRAMING_REPEAT" in x for x in stf)
        and any("SAME_FRAMING_REPEAT" in x for x in elf)
        and not any("SAME_FRAMING_REPEAT" in x for x in mvf),
        f"st={stf} el={elf} mv={mvf}",
    )

    # 3. Spoofed cam.subject.at far from actors + A(6)->B(6)->A(6) ping-pong MUST FAIL ZONE_CAMP_STREAK.
    spoof_shots = {
        f"{i:02d}": {
            "set": "alley-day" if i <= 10 else "hut-dawn",
            "cam": {"shot": ["three_quarter", "two_shot", "low_angle", "medium"][i % 4], "subject": {"at": [0.0 if i <= 5 else 25.0, 0.0, 2.0]}},
            "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
            "acts": {}, "raw": {},
        }
        for i in range(1, 13)
    }
    pp_shots = {
        f"{i:02d}": {
            "set": "alley-day" if i <= 18 else "hut-dawn",
            "cam": {"shot": ["three_quarter", "two_shot", "low_angle", "medium"][i % 4], "subject": "hero"},
            "figs": {"hero": {"at": [0.0 if (i <= 6 or 13 <= i <= 18) else 25.0, 0.0, 2.0], "facing": 0}},
            "acts": {}, "raw": {},
        }
        for i in range(1, 20)
    }
    pp_cues = base_cues[:-1] + [f"[{i:02d}] He crossed the alley." for i in range(12, 19)] + ["[19] The lantern shone outside."]
    spf, _ = _mk_v8("v8-zone-spoof", "in-this-town", base_cues, spoof_shots)
    ppf, _ = _mk_v8("v8-zone-pingpong", "in-this-town", pp_cues, pp_shots)
    _report(
        "v8_zone_camp_blocks_spoofed_subject_and_pingpong",
        any("ZONE_CAMP_STREAK" in x for x in spf) and any("ZONE_CAMP_STREAK" in x for x in ppf),
        f"spf={spf} ppf={ppf}",
    )

    # 4. Same base-zone suffix tweak (alley-day -> alley-dawn) with "next morning" MUST still FAIL VARIANT_HEAL_NO_CAUSE.
    g_cast = {"hero": {"mob": "player"}, "golem-cracked": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"]}, "golem": {"mob": "iron_golem"}}
    hs_zone = json.loads(json.dumps(base_shots))
    hs_zone["02"]["set"] = "alley-day"
    hs_zone["02"]["figs"] = {"golem-cracked": {"at": [0, 0, 2]}}
    hs_zone["03"]["set"] = "alley-dawn"
    hs_zone["03"]["figs"] = {"golem": {"at": [0, 0, 2]}}
    cues_skip = list(base_cues)
    cues_skip[2] = "[03] The next morning, we stepped outside."
    hzf, _ = _mk_v8("v8-heal-same-base", "in-this-town", cues_skip, hs_zone, g_cast)
    _report("v8_variant_heal_same_base_zone_still_fails", any("VARIANT_HEAL_NO_CAUSE" in x for x in hzf), f"hzf={hzf}")

    # 5. server-lore Subscribe over "safe home" ending MUST FAIL CTA_KILLS_PAYOFF.
    sh_cues = base_cues[:-2] + ["[11] They were finally safe home.", "[12] Subscribe to join them."]
    shf, _ = _mk_v8("v8-sl-safe-home", "server-lore", sh_cues, base_shots)
    _report("v8_server_lore_safe_home_cta_fails", any("CTA_KILLS_PAYOFF" in x for x in shf), f"shf={shf}")

    # 6. Three.js simulation of Mob.tsx g==="item" forward offset across all raised-arm poses + body pitch/yaw/tilt.
    node_bin = _shutil.which("node")
    three_js = ROOT / "node_modules/three/build/three.module.js"
    if node_bin and three_js.is_file():
        js = f"""
import * as THREE from {json.dumps(str(three_js))};
const by = 4;
const builtRootQ = new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI, 0, 0));
const bx = new THREE.Vector3(1, 0, 0), byv = new THREE.Vector3(0, -1, 0);
const fistLocal = new THREE.Vector3(-1, 10 - by, 0);
const m = new THREE.Matrix4().makeBasis(bx, byv, bx.clone().cross(byv)).setPosition(fistLocal.x, fistLocal.y, fistLocal.z);
const basePos = new THREE.Vector3(), baseQ = new THREE.Quaternion(), baseS = new THREE.Vector3();
m.decompose(basePos, baseQ, baseS);
const cases = [
  ["idle", 0, 0, 0, 0, 0, 0],
  ["reach_90", -Math.PI/2, 0, 0, 0, 0, 0],
  ["lookHands", -0.78, -1.3, 0, 0, 0, 0],
  ["patChest", -0.52, -1.57, 0, 0, 0, 0],
  ["arm_up_120", -2.1, -0.2, 0, 0, 0, 0],
  ["walk_back_35", 0.61, 0, 0, 0, 0, 0],
  ["tilted_yaw", -0.78, -1.1, 35, 0.22, -0.15, 0.12],
];
for (const [name, armP, elbP, yawDeg, bodyYaw, tp, tr] of cases) {{
  const yawRad = (-yawDeg * Math.PI) / 180;
  const shoulder = new THREE.Group(); shoulder.position.set(-5, 2, 0); shoulder.rotation.x = armP;
  const mid = new THREE.Group(); mid.position.set(0, by, 0); mid.rotation.x = elbP / 2;
  const low = new THREE.Group(); low.rotation.x = elbP;
  shoulder.add(mid); mid.add(low);
  const root = new THREE.Group(); root.quaternion.copy(builtRootQ); root.add(shoulder);
  const tiltG = new THREE.Group(); tiltG.quaternion.setFromEuler(new THREE.Euler(tp, 0, tr)); tiltG.add(root);
  const yawOut = yawRad + bodyYaw;
  const outer = new THREE.Group(); outer.rotation.y = yawOut; outer.add(tiltG);
  const held = new THREE.Group(); held.position.copy(basePos); held.quaternion.copy(baseQ); low.add(held);
  const fistG = new THREE.Object3D(); fistG.position.copy(fistLocal); low.add(fistG);
  let q = new THREE.Quaternion();
  for (let o = held.parent; o && o !== root; o = o.parent) q = o.quaternion.clone().multiply(q);
  const world = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yawOut, 0))
    .multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(tp, 0, tr)))
    .multiply(builtRootQ).multiply(q);
  const want = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yawOut, 0));
  held.quaternion.copy(world.invert().multiply(want));
  held.position.copy(fistLocal).add(new THREE.Vector3(0, -0.4, 2.6).applyQuaternion(held.quaternion));
  outer.updateMatrixWorld(true);
  const fp = new THREE.Vector3(), hp = new THREE.Vector3();
  fistG.getWorldPosition(fp); held.getWorldPosition(hp);
  const relOuter = hp.clone().sub(fp).applyAxisAngle(new THREE.Vector3(0, 1, 0), -yawOut);
  const hq = new THREE.Quaternion(); held.getWorldQuaternion(hq);
  const upW = new THREE.Vector3(0, 1, 0).applyQuaternion(hq);
  const fwdW = new THREE.Vector3(0, 0, 1).applyQuaternion(hq);
  const wantFwd = new THREE.Vector3(Math.sin(yawOut), 0, Math.cos(yawOut));
  if (upW.distanceTo(new THREE.Vector3(0, 1, 0)) > 1e-4) throw new Error(name + " not upright: " + upW.toArray());
  if (fwdW.distanceTo(wantFwd) > 1e-4) throw new Error(name + " bad facing: " + fwdW.toArray());
  if (relOuter.distanceTo(new THREE.Vector3(0, -0.4, 2.6)) > 1e-4) throw new Error(name + " bad offset: " + relOuter.toArray());
}}
console.log("OK");
"""
        proc = _subprocess.run([node_bin, "--input-type=module", "-e", js], capture_output=True, text=True, check=False)
        _report("v8_mob_item_forward_offset_all_poses", proc.returncode == 0 and proc.stdout.strip() == "OK", proc.stderr or proc.stdout)
    else:
        _report("v8_mob_item_forward_offset_all_poses", False, "node or three.module.js missing")


def fixture_v9_skeleton_well_slop_regressions(tmp: Path) -> None:
    """Verify v9 real-geometry/continuity gates catch Helium skeleton-well slop AND accept genuine craft fixes."""
    import reference_gate as rg
    import safecraft as sc

    # 1. Bad fixture reproducing every real visual/physical/scope defect from why-does-this-skeleton-live-in-a-well
    bad = tmp / "v9-slop"
    (bad / "anim").mkdir(parents=True, exist_ok=True)
    (bad / "sets").mkdir(parents=True, exist_ok=True)
    (bad / "sets" / "spawn.voxel.json").write_text(json.dumps({"palette": {"g": "grass_block"}, "ops": [{"op": "block", "at": [0, -1, 0], "block": "g"}]}), encoding="utf-8")
    (bad / "sets" / "well-yard.voxel.json").write_text(json.dumps({
        "palette": {"g": "grass_block", "c": "cobblestone", "w": "water", "l": "oak_leaves"},
        "sky": {"preset": "day"},
        "ops": [
            {"op": "fill", "from": [-4, -1, -6], "to": [4, -1, 6], "block": "g"},
            {"op": "block", "at": [0, 0, -1], "block": "w"},
            {"op": "fill", "from": [-1, 4, -6], "to": [1, 5, -4], "block": "l"},
        ],
    }), encoding="utf-8")
    (bad / "sets" / "smith-shop.voxel.json").write_text(json.dumps({
        "palette": {"p": "oak_planks", "ln": "lantern", "sb": "stone_bricks"},
        "sky": {"preset": "day"},
        "ops": [
            {"op": "fill", "from": [-3, -1, -3], "to": [3, -1, 3], "block": "p"},
            {"op": "fill", "from": [-2, 0, -1], "to": [2, 0, -1], "block": "p"},
            {"op": "fill", "from": [-2, 1, 0], "to": [2, 1, 0], "block": "sb"},
            {"op": "block", "at": [0, 3, 0], "block": "ln"},
        ],
    }), encoding="utf-8")
    (bad / "PLAN.md").write_text(
        "# Episode Plan — Why Does This Mob Live In A Well\n\n"
        "## 1. Story Snapshot\n- Two zones: well-yard, smith-shop.\n\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/enderman-parents/` (`ANALYSIS.md`): vertical height framing and silent pumpkin clue.\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): upright potion prop and burst allowlist.\n\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- hand (04): a -> b -> c -> d -> e -> f.\n"
        "- mine (05): a -> b -> c -> d -> e -> f.\n"
        "- save (10): a -> b -> c -> d -> e -> f.\n\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    cues = [
        "# Why Does This Mob Live In A Well",
        "# clip 01-hook",
        "[01] Why's a skeleton hiding in shade beside our well?",
    ] + [f"[{i:02d}] He ran through the yard today." for i in range(2, 16)] + [
        "# clip 02-turn wait 1.1",
        "[16] He stepped straight into bright sun.",
    ]
    cues[6] = "[05] I swung my pickaxe and an ingot dropped."
    cues[14] = '[13] "Look!" I didn\'t stop moving.'
    (bad / "narration.md").write_text("\n".join(cues) + "\n", encoding="utf-8")
    (bad / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (bad / "anim" / "shots.json").write_text(
        json.dumps({"fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 90, "b": i * 90 - 1, "cam": "wide"} for i in range(1, 17)]}),
        encoding="utf-8",
    )
    b_presets = ["three_quarter", "two_shot", "low_angle", "medium"]
    b_shots = {}
    for i in range(1, 17):
        sid = f"{i:02d}"
        sn = "well-yard" if (i <= 3 or i >= 10) else "smith-shop"
        if i in (1, 2, 3):
            figs = {"hero": {"at": [-1, 0, 2.5]}, "bones": {"at": [1.0, 0, 2.5]}}
            acts = {}
            raw = {"sunDisc": {"size": 1.05}} if i == 1 else ({"fires": [{"cells": [[1, 0, 3]], "f0": 4, "f1": 12}]} if i == 2 else {})
        elif i == 4:
            figs = {"smith": {"at": [0, 0, -1.8]}, "hero": {"at": [0, 0, 0.8]}}
            acts = {}
            raw = {"held": {"smith": [{"f": 0, "item": "iron_pickaxe"}, {"f": 12}], "hero": [{"f": 12, "item": "iron_pickaxe"}]}}
        elif i == 5:
            figs = {"hero": {"at": [0, 0, 2.0]}}
            acts = {"hero": [{"kind": "mine", "f": 4, "len": 16}]}
            raw = {"items": [{"item": "gold_ingot", "from": [0, 1, 1], "land": [0, 0.1, 1.5], "f": 10}], "held": {"hero": [{"f": 0, "item": "gold_ingot"}]}}
        elif i == 6:
            figs = {"hero": {"at": [0, 0, 2.0]}}
            acts = {}
            raw = {"held": {"hero": [{"f": 0, "item": "golden_helmet"}]}}
        elif i == 11:
            figs = {"bones": {"at": [1.0, 0, 2.5]}, "z1": {"at": [2.5, 0, 2.5]}}
            acts = {"z1": [{"kind": "charge", "f": 4, "len": 20}]}
            raw = {}
        elif i == 16:
            figs = {"bones": {"at": [1.0, 0, 3.0]}}
            acts = {}
            raw = {}
        else:
            figs = {"hero": {"at": [0, 0, 2.0]}, "bones": {"at": [1.0, 0, 2.5]}}
            acts = {}
            raw = {}
        b_shots[sid] = {
            "set": sn,
            "cam": {"shot": b_presets[i % 4], "subject": "bones" if i in (1, 16) else "hero"},
            "figs": figs,
            "acts": acts,
            "raw": raw,
        }
    (bad / "anim" / "autokey.json").write_text(
        json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}, "bones": {"mob": "skeleton"}, "smith": {"mob": "villager"}, "z1": {"mob": "zombie"}}, "shots": b_shots}),
        encoding="utf-8",
    )
    bf, bw = rg.check_reference_compliance(bad, strict_flag=True)
    btxt = "\n".join(bf)
    wtxt = "\n".join(bw)
    want = [
        "NARRATION_TOO_THIN", "PLACEHOLDER_SHOTS_JSON", "FLOATING_LANTERN",
        "TINY_WELL_PUDDLE", "DEAD_SUNDISC_NO_CYCLE", "FIRE_IN_AIR",
        "SHADE_CLAIM_NO_COVER", "HANDOFF_BLOCKED_WALL", "HANDOFF_TELEPORT_GAP",
        "ORE_TO_INGOT_SKIP", "HELD_ITEM_CROSS_SHOT_MORPH", "THREAT_ACTOR_VANISHED",
        "SUN_STEP_NOT_FROM_SHADE", "WELL_PREMISE_MISMATCH",
    ]
    missing = [c for c in want if c not in btxt]
    _report("v9_skeleton_well_slop_all_14_gates_fail", not missing and "UNUSED_SET_FILE" in wtxt, f"missing={missing} fails={len(bf)} warns={len(bw)}")

    # 2. Clean positive fixture: grounded lantern, real rimmed well shaft, Stage.add_shade_tree cover,
    #    reaction closeup cutaway doesn't false-fail THREAT_ACTOR_VANISHED, sunDisc WITH cycle passes,
    #    and tester.html previews armor/fires/sunDisc while staying base64-free.
    good = tmp / "v9-clean"
    (good / "anim").mkdir(parents=True, exist_ok=True)
    (good / "sets").mkdir(parents=True, exist_ok=True)
    st = sc.Stage(sky="day")
    st.set_ground(-24, 24, -24, 24, top="grass_block", path_z=None)
    st.fill(-1, -1, -1, 1, -1, 1, "cobblestone")
    st.set(0, -1, 0, "water")
    st.set(0, -2, 0, "water")
    st.set(-1, 0, -1, "cobblestone"); st.set(0, 0, -1, "cobblestone"); st.set(1, 0, -1, "cobblestone")
    st.set(-1, 0, 0, "cobblestone"); st.set(1, 0, 0, "cobblestone")
    st.set(-1, 0, 1, "cobblestone"); st.set(1, 0, 1, "cobblestone")
    st.add_shade_tree(4, 2, h=4, overhang_dx=-2, overhang_dz=0, radius=1)
    st.add_tree_ring(x0=-20, x1=22, z_back=-13, z_front=18)
    st.set(0, 1, -1, "lantern")
    sc.Stage.write_variant(good / "sets", "well-yard", st.build_voxel("well-yard"), backdrop_seed=7)
    (good / "sets" / "forge-room.voxel.json").write_text(json.dumps({
        "palette": {"p": "oak_planks", "fn": "furnace"},
        "sky": {"preset": "day"},
        "ops": [{"op": "fill", "from": [-3, -1, -3], "to": [3, -1, 3], "block": "p"}, {"op": "block", "at": [0, 0, -1], "block": "fn"}],
    }), encoding="utf-8")
    (good / "PLAN.md").write_text(
        "# Plan — Shade Guard\n## 1. Story Snapshot\n- Two zones: well-yard, forge-room.\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/enderman-parents/` (`ANALYSIS.md`): vertical height framing and silent pumpkin clue.\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): upright potion prop and burst allowlist.\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "## 4. 7-Step Key-Verb Action Plan\n"
        "- shade (01): waits -> threat -> leans -> hides -> stays -> relief.\n"
        "- smelt (05): raw gold -> furnace -> places -> heats -> ingot -> ready.\n"
        "- handoff (06): lifts -> walks -> reaches -> switch -> inspects -> keeps.\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    gcues = [
        "# Shade Guard", "# clip 01-a",
        "[01] Why is he hiding in shade beside the rim?",
        "[02] A zombie lunged forward at dusk.",
        "[03] \"Hold on!\" I whispered in terror.",
        "[04] He shot the zombie back into the alley.",
        "[05] I smelted raw gold beside the furnace.",
        "[06] Then he handed me the golden helmet.",
        "# clip 02-turn wait 1.0",
        "[07] Wait — would the helmet really work?",
        "[08] He stepped straight into bright sun.",
    ] + [f"[{i:02d}] The village gate stood warm and quiet." for i in range(9, 13)]
    (good / "narration.md").write_text("\n".join(gcues) + "\n", encoding="utf-8")
    (good / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    g_presets = ["three_quarter", "two_shot", "face_closeup", "low_angle", "medium", "two_shot", "over_shoulder", "hero", "three_quarter", "medium", "low_angle", "two_shot"]
    g_shots = {}
    for i in range(1, 13):
        sid = f"{i:02d}"
        sn = "well-yard" if i not in (5, 6) else "forge-room"
        if i == 1:
            figs = {"bones": {"at": [2.2, 0, 2.0]}, "hero": {"at": [0.5, 0, 2.0]}}
            acts = {}
            raw = {"sunDisc": {"size": 16}, "cycle": [[0, 0.2], [30, 0.25]], "fires": [{"cells": [[-1, 0, -1]], "f0": 0, "f1": 10}]}
        elif i == 2:
            figs = {"bones": {"at": [2.2, 0, 2.0]}, "z1": {"at": [0.2, 0, 2.0]}}
            acts = {"z1": [{"kind": "charge", "f": 4, "len": 16}]}
            raw = {}
        elif i == 3:
            figs = {"hero": {"at": [0.5, 0, 2.0]}}
            acts = {}
            raw = {}
        elif i == 4:
            figs = {"bones": {"at": [2.2, 0, 2.0]}, "z1": {"at": [0.2, 0, 2.0]}}
            acts = {"z1": [{"kind": "hurt", "f": 6, "len": 10}]}
            raw = {}
        elif i == 5:
            figs = {"hero": {"at": [0.5, 0, 0.4]}}
            acts = {"hero": [{"kind": "reach", "f": 4, "len": 10, "target": [0.5, 0.5, -0.5]}]}
            raw = {"held": {"hero": [{"f": 0, "item": "gold_ingot"}]}}
        elif i == 6:
            figs = {"hero": {"at": [0.0, 0, 0.5]}, "smith": {"at": [1.4, 0, 0.5]}}
            acts = {}
            raw = {"held": {"hero": [{"f": 0, "item": "golden_helmet"}, {"f": 10}], "smith": [{"f": 10, "item": "golden_helmet"}]}}
        elif i == 8:
            figs = {"bones": {"walk": {"via": [[2.2, 0, 2.0], [0.0, 0, 4.0]], "speed": 0.1}}, "hero": {"at": [-1.2, 0, 3.0]}}
            acts = {}
            raw = {}
        elif i >= 9:
            figs = {"bones": {"walk": {"via": [[2.2, 0, 2.0], [1.2, 0, 2.6]], "speed": 0.06}}, "hero": {"at": [-1.2, 0, 3.0]}}
            acts = {}
            raw = {}
        else:
            figs = {"hero": {"at": [0.5, 0, 2.5]}, "bones": {"at": [2.2, 0, 2.0]}}
            acts = {}
            raw = {}
        _v9_pool = ["sigh", "hipsHands", "shrug", "patChest", "wipeBrow", "lookUp", "armsCrossed", "doubleTake", "headDrop", "point", "wave", "lean"]
        if not acts:
            acts = {"hero": [{"kind": _v9_pool[(i - 1) % len(_v9_pool)], "f": 0, "len": 12}, {"kind": _v9_pool[(i + 3) % len(_v9_pool)], "f": 12, "len": 12}, {"kind": "reach", "f": 24, "len": 12}, {"kind": "expr", "f": 4, "expr": "worried" if i <= 6 else "happy"}]}
        else:
            _lead_v9 = next(iter(acts.keys()))
            acts[_lead_v9].append({"kind": "expr", "f": 4, "expr": "worried" if i <= 6 else "happy"})
            acts = {k: list(v) for k, v in acts.items()}
            _first_k = next(iter(acts))
            acts[_first_k].extend([{"kind": "lookHands", "f": 16, "len": 10}, {"kind": _v9_pool[i % len(_v9_pool)], "f": 26, "len": 12}])
        if i == 2:
            raw = {**raw, "shake": [{"f": 4, "len": 8, "amp": 0.04}]}
        elif i == 12:
            raw = {**raw, "worldMarks": [{"at": [0.5, 2.2, 2.5], "text": "DAWN", "color": "#ffd84d", "from": 4}]}
        _v9_shot_nm = "high_angle" if i == 9 else g_presets[i - 1]
        g_shots[sid] = {"set": sn, "cam": {"shot": _v9_shot_nm, "subject": "bones" if i in (1, 8) else "hero", "fov": 48, "fovTo": 41, "azimuth": -18, "azimuthTo": 18}, "figs": figs, "acts": acts, "raw": raw}
    (good / "anim" / "autokey.json").write_text(
        json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}, "bones": {"mob": "skeleton"}, "smith": {"mob": "villager"}, "z1": {"mob": "zombie"}}, "shots": g_shots}),
        encoding="utf-8",
    )
    gf, gw = rg.check_reference_compliance(good, strict_flag=True)
    mhtml = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    digest = rg.build_reference_digest()
    _report(
        "v9_clean_shade_well_cutaway_and_tester_fx_pass",
        not gf and not gw
        and "fxState.fires" in mhtml and "fxState.sunDisc" in mhtml and "isArmorPreview" in mhtml
        and "data:image/png;base64" not in mhtml
        and "metrics=[" not in digest,
        f"gf={gf} gw={gw}",
    )


def fixture_v10_prior_attempt_bypasses_closed(tmp: Path) -> None:
    """Verify every bypass & tester.html runtime bug found in the v9 review stays closed."""
    import reference_gate as rg

    # 1. Digest must NOT leak extra gary-overslept tokens (159.4s, interlocking) while keeping 1.80s contract.
    dig = rg.build_reference_digest()
    _report(
        "v10_digest_stops_gary_token_leak",
        "1.80s" in dig and "159.4s" not in dig and "interlocking" not in dig,
        f"has_159={'159.4s' in dig} has_interlock={'interlocking' in dig}",
    )

    presets = ["three_quarter", "two_shot", "low_angle", "medium", "over_shoulder", "hero"]

    def _mk(name: str, shots: dict, cues: list[str], extra_sets: dict | None = None, end_cue: str = "[12] Quiet breath.") -> tuple[list[str], list[str]]:
        p = tmp / name
        (p / "anim").mkdir(parents=True, exist_ok=True)
        (p / "sets").mkdir(parents=True, exist_ok=True)
        (p / "sets" / "yard.voxel.json").write_text(json.dumps({
            "palette": {"g": "grass_block", "c": "cobblestone", "w": "water", "fl": "poppy", "o": "oak_planks"},
            "sky": {"preset": "day"},
            "ops": [
                {"op": "fill", "from": [-5, -1, -5], "to": [5, -1, 5], "block": "g"},
                {"op": "block", "at": [0, 0, 0], "block": "w"},
                {"op": "block", "at": [1, 0, 0], "block": "fl"},
                {"op": "block", "at": [0, 4, 0], "block": "o"},
            ],
        }), encoding="utf-8")
        (p / "sets" / "shop.voxel.json").write_text(json.dumps({
            "palette": {"p": "oak_planks", "f": "furnace"},
            "sky": {"preset": "day"},
            "ops": [
                {"op": "fill", "from": [-5, -1, -5], "to": [5, -1, 5], "block": "p"},
                {"op": "block", "at": [-3, 0, -3], "block": "f"},
            ],
        }), encoding="utf-8")
        for k, v in (extra_sets or {}).items():
            (p / "sets" / f"{k}.voxel.json").write_text(json.dumps(v), encoding="utf-8")
        (p / "PLAN.md").write_text(
            "# Plan\n## 1. Story Snapshot\n- Two zones: yard, shop.\n"
            "## 2. Reference Study Ledger\n"
            "- `topics/in-this-town/reference/enderman-parents/` (`ANALYSIS.md`): vertical height framing and silent pumpkin clue.\n"
            "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): upright potion prop and burst allowlist.\n"
            "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
            "## 4. 7-Step Key-Verb Action Plan\n"
            "- a (01): a -> b -> c -> d -> e -> f.\n- b (02): a -> b -> c -> d -> e -> f.\n- c (03): a -> b -> c -> d -> e -> f.\n"
            "## 5. Burst Allowlist\n- none\n",
            encoding="utf-8",
        )
        (p / "narration.md").write_text("# Test\n# clip 01-a\n" + "\n".join(cues) + f"\n# clip 02-b wait 1.0\n{end_cue}\n", encoding="utf-8")
        (p / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
        (p / "anim" / "autokey.json").write_text(
            json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}, "smith": {"mob": "villager"}, "z1": {"mob": "zombie"}, "bones": {"mob": "skeleton"}}, "shots": shots}),
            encoding="utf-8",
        )
        return rg.check_reference_compliance(p, strict_flag=True)

    def _base_shots() -> dict:
        return {
            f"{i:02d}": {
                "set": "yard" if i < 6 else "shop",
                "cam": {"shot": presets[i % len(presets)], "subject": "hero"},
                "figs": {"hero": {"at": [0, 0, 2]}},
                "acts": {},
                "raw": {},
            }
            for i in range(1, 13)
        }

    base_cues = [f"[{i:02d}] Why did the lantern glow? \"Run!\" I didn't wait." for i in range(1, 12)]

    # 2. cycle=0 sunrise must NOT falsely trigger DEAD_SUNDISC_NO_CYCLE
    s_cyc0 = _base_shots()
    s_cyc0["01"]["raw"] = {"sunDisc": {"size": 16}, "cycle": 0}
    fc0, _ = _mk("v10-cycle0", s_cyc0, base_cues)
    _report("v10_cycle_zero_allowed", not any("DEAD_SUNDISC_NO_CYCLE" in x for x in fc0), str(fc0))

    # 3. HELD_ITEM_CROSS_SHOT_MORPH catches f=1, empty-shot gap, noun "smith", AND allows swapping gold_ingot -> iron_pickaxe!
    s_f1 = _base_shots()
    s_f1["01"]["raw"] = {"held": {"hero": [{"f": 0, "item": "gold_ingot"}]}}
    s_f1["02"]["raw"] = {"held": {"hero": [{"f": 0}, {"f": 1, "item": "golden_helmet"}]}}
    ff1, _ = _mk("v10-f1", s_f1, base_cues)

    s_emp = _base_shots()
    s_emp["01"]["raw"] = {"held": {"hero": [{"f": 0, "item": "gold_ingot"}]}}
    s_emp["02"]["raw"] = {"held": {"hero": [{"f": 0}]}}
    s_emp["03"]["raw"] = {"held": {"hero": [{"f": 0, "item": "golden_helmet"}]}}
    femp, _ = _mk("v10-emp", s_emp, base_cues)

    s_sn = _base_shots()
    s_sn["01"]["raw"] = {"held": {"hero": [{"f": 0, "item": "gold_ingot"}]}}
    s_sn["02"]["raw"] = {"held": {"hero": [{"f": 0, "item": "golden_helmet"}]}}
    c_sn = list(base_cues); c_sn[1] = "[02] The smith laughed from the porch."
    fsn, _ = _mk("v10-smith-noun", s_sn, c_sn)

    s_diff = _base_shots()
    s_diff["01"]["raw"] = {"held": {"hero": [{"f": 0, "item": "gold_ingot"}]}}
    s_diff["02"]["raw"] = {"held": {"hero": [{"f": 0, "item": "iron_pickaxe"}]}}
    fdiff, _ = _mk("v10-diff-mat", s_diff, base_cues)

    _report(
        "v10_cross_shot_morph_bypasses_closed_and_material_aware",
        any("HELD_ITEM_CROSS_SHOT_MORPH" in x for x in ff1)
        and any("HELD_ITEM_CROSS_SHOT_MORPH" in x for x in femp)
        and any("HELD_ITEM_CROSS_SHOT_MORPH" in x for x in fsn)
        and not any("HELD_ITEM_CROSS_SHOT_MORPH" in x for x in fdiff),
        f"f1={ff1} emp={femp} sn={fsn} diff={fdiff}",
    )

    # 4. HANDOFF_TELEPORT_GAP catches unrelated apple raw.items
    s_app = _base_shots()
    s_app["02"]["figs"] = {"hero": {"at": [0, 0, 2]}, "smith": {"at": [0, 0, -2]}}
    s_app["02"]["raw"] = {
        "held": {"smith": [{"f": 0, "item": "iron_pickaxe"}, {"f": 10}], "hero": [{"f": 10, "item": "iron_pickaxe"}]},
        "items": [{"item": "apple", "from": [0, 1, 0], "land": [1, 0, 0], "dur": 10}],
    }
    fapp, _ = _mk("v10-apple", s_app, base_cues)

    # 5. ORE_TO_INGOT_SKIP catches mine act + gold_ingot without "pickaxe"/"ingot" words
    s_ore = _base_shots()
    s_ore["02"]["acts"] = {"hero": [{"kind": "mine", "f": 4, "len": 16}]}
    s_ore["02"]["raw"] = {"items": [{"item": "gold_ingot", "from": [0, 1, 0], "land": [1, 0, 0], "dur": 10}]}
    c_ore = list(base_cues); c_ore[1] = "[02] I mined the glowing gold ore."
    fore, _ = _mk("v10-ore", s_ore, c_ore)

    # 6. FIRE_IN_AIR catches water & flower cells
    s_fw = _base_shots()
    s_fw["02"]["raw"] = {"fires": [{"cells": [[0, 0, 0]], "f0": 0, "f1": 10}]}
    s_fw["03"]["raw"] = {"fires": [{"cells": [[1, 0, 0]], "f0": 0, "f1": 10}]}
    ffw, _ = _mk("v10-fire-nonsolid", s_fw, base_cues)

    # 7. THREAT_ACTOR_VANISHED catches closeup cutaway before zone switch
    s_tv = _base_shots()
    s_tv["04"]["figs"] = {"hero": {"at": [0, 0, 2]}, "z1": {"at": [2, 0, 2]}}
    s_tv["04"]["acts"] = {"z1": [{"kind": "charge", "f": 4, "len": 20}]}
    s_tv["05"]["cam"] = {"shot": "face_closeup", "subject": "hero"}
    s_tv["05"]["figs"] = {"hero": {"at": [0, 0, 2]}}
    s_tv["06"]["set"] = "shop"
    ftv, _ = _mk("v10-threat-cu", s_tv, base_cues)

    # 8. TINY_WELL_PUDDLE catches 2 flat water blocks without raised rim
    s_wp = _base_shots()
    s_wp["01"]["set"] = "well-flat"
    fwp, _ = _mk("v10-well2", s_wp, base_cues, extra_sets={
        "well-flat": {
            "palette": {"g": "grass_block", "w": "water"}, "sky": {"preset": "day"},
            "ops": [
                {"op": "fill", "from": [-5, -1, -5], "to": [5, -1, 5], "block": "g"},
                {"op": "block", "at": [0, 0, 0], "block": "w"},
                {"op": "block", "at": [1, 0, 0], "block": "w"},
            ],
        },
    })

    # 9. SHADE_CLAIM_NO_COVER catches 1.8m diagonal roof (xz_pad fix) AND ignores "hiding beside a barrel"
    s_sh = _base_shots()
    s_sh["01"]["figs"] = {"hero": {"at": [-1, 0, 2]}, "bones": {"at": [1.8, 0, 1.0]}}
    fsh, _ = _mk("v10-shade-diag", s_sh, ["[01] Skeleton hiding in shade beside well."] + base_cues[1:])
    fbar, _ = _mk("v10-hiding-barrel", s_sh, ["[01] Skeleton hiding beside a barrel."] + base_cues[1:])

    _report(
        "v10_handoff_ore_fire_threat_well_shade_bypasses_closed",
        any("HANDOFF_TELEPORT_GAP" in x for x in fapp)
        and any("ORE_TO_INGOT_SKIP" in x for x in fore)
        and sum("FIRE_IN_AIR" in x for x in ffw) == 2
        and any("THREAT_ACTOR_VANISHED" in x for x in ftv)
        and any("TINY_WELL_PUDDLE" in x for x in fwp)
        and any("SHADE_CLAIM_NO_COVER" in x for x in fsh)
        and not any("SHADE_CLAIM_NO_COVER" in x for x in fbar),
        f"app={fapp} ore={fore} fw={ffw} tv={ftv} wp={fwp} sh={fsh} bar={fbar}",
    )

    # 10. NARRATION_TOO_THIN catches 15-shot/15-cue/90-word dodge AND 26-cue 1-word padding
    s15 = {f"{i:02d}": {"set": "yard" if i < 8 else "shop", "cam": {"shot": presets[i % len(presets)], "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 2]}}, "acts": {}, "raw": {}} for i in range(1, 16)}
    c15 = [f"[{i:02d}] Why? \"No!\" I didn't move yet." for i in range(1, 15)]
    f15, _ = _mk("v10-thin15", s15, c15, end_cue="[15] Quiet breath.")
    _report("v10_thin_narration_15_shot_caught", any("NARRATION_TOO_THIN" in x for x in f15), str(f15))

    # 11. Real Node runtime check of tester.html buildShotFX/updateShotFX (no undefined warn(), midnight sun hidden!)
    html = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    b_start = html.index("function buildShotFX(s) {")
    s_start = html.index("function switchShot(s) {")
    fx_src = html[b_start:s_start]
    node_bin = shutil.which("node")
    if node_bin:
        import subprocess
        probe = (
            "const window = {};\n"
            "const THREE_NOOP = class { constructor(){ this.position={set(){}}; this.rotation={}; this.scale={set(){},setScalar(){}}; this.visible=true; this.children=[]; } add(...a){this.children.push(...a);} clear(){this.children=[];} traverse(){} lookAt(){} };\n"
            "const T = { Group: THREE_NOOP, Mesh: THREE_NOOP, PlaneGeometry: class{}, MeshBasicMaterial: class{} };\n"
            "const E = {}, fxGroup = new THREE_NOOP(), sceneRoot = new THREE_NOOP(), issues = [], logs = [];\n"
            "let fxState = { chests: [], blockProps: [], items: [], tethers: [], marks: [], texts: [], bursts: [], glints: [], fires: [], sunDisc: null };\n"
            "const origWarn = console.warn; console.warn = (...a) => logs.push(a.join(' '));\n"
            "function column(){ return []; }\n"
            "function evalPairScalar(spec, f, def){ return typeof spec === 'number' ? spec : (Array.isArray(spec) && spec.length ? spec[0][1] : def); }\n"
            "const clamp = (v,a,b) => Math.max(a, Math.min(b, v));\n"
            + fx_src + "\n"
            "const shotNoon = { id: '01', a: 0, fx: { fires: [{ cells: [[1,0,3]], f0: 0, life: 12 }], sunDisc: { size: 16 }, cycle: [[0, 0.25]] } };\n"
            "buildShotFX(shotNoon);\n"
            "updateShotFX(shotNoon, 0);\n"
            "const noonVis = fxState.sunDisc.mesh.visible;\n"
            "const shotMid = { id: '02', a: 30, fx: { sunDisc: { size: 16 }, cycle: [[0, 0.75]] } };\n"
            "buildShotFX(shotMid);\n"
            "updateShotFX(shotMid, 0);\n"
            "const midVis = fxState.sunDisc.mesh.visible;\n"
            "const shotC0 = { id: '03', a: 60, fx: { sunDisc: { size: 16 }, cycle: 0 } };\n"
            "buildShotFX(shotC0);\n"
            "const hasC0 = !!fxState.sunDisc;\n"
            "console.warn = origWarn;\n"
            "console.log(JSON.stringify({ noonVis, midVis, hasC0, issuesLen: issues.length, logsLen: logs.length }));\n"
        )
        res = subprocess.run([node_bin, "-e", probe], capture_output=True, text=True, timeout=10)
        ok_js = False
        detail = res.stderr.strip() or res.stdout.strip()
        if res.returncode == 0:
            out = json.loads(res.stdout.strip().splitlines()[-1])
            ok_js = bool(out["noonVis"] is True and out["midVis"] is False and out["hasC0"] is True and out["issuesLen"] == 1 and out["logsLen"] == 1)
            detail = str(out)
        _report("v10_tester_fx_runtime_no_warn_crash_and_midnight_sun_hidden", ok_js, detail)
    else:
        _report("v10_tester_fx_runtime_no_warn_crash_and_midnight_sun_hidden", False, "node missing")


def fixture_saboteur_audit_fixes(tmp: Path) -> None:
    """Verify hidden script/skill saboteurs stay fixed: linear cam ease, maxCuts=3, tight fog, real shots.json cam, palms handoff, clean skill docs."""
    from mcshort import autokey as mc_ak, cam_director, core as mc_core, motion as mc_motion
    import beatkit
    import narration
    import reference_gate as rg
    import safecraft as sc
    from prefabs import (
        build_cavern_village,
        build_house_interior,
        build_organic_village,
        build_storytime_bedroom,
        build_town_porch_and_doors,
    )

    # 1. Linear camera ease defaults (no slow->FAST->slow speed-bumps)
    mv_ok = all(cam_director.MOVES[m]["ease"] == "linear" for m in ("track", "orbit", "low_hero", "crane", "hold"))
    st_ok = all(
        cam_director._expand_spec({"shot": "wide", "subject": "hero"}, "hero", camera_style=st)["ease"] == "linear"
        for st in ("explainer", "server-lore", "story-time", "in-this-town")
    )
    core_ok = cam_director._ease_fn("unknown") is cam_director.EASE["linear"] and mc_core.cam(0, [0, 0, 0], [0, 0, 1], 45)["ease"] == "linear"
    mot_ok = mc_motion.ease_keys([{"f": 0, "at": [0, 0, 0]}])[0]["ease"] == "linear" and mc_motion.gait_keys([0, 0, 0], 0, 20)[0]["ease"] == "linear"
    ak_src = (ROOT / "scripts" / "mcshort" / "autokey.py").read_text(encoding="utf-8")
    ak_ok = 'defs.get("maxCuts", 3)' in ak_src and 'else "inOut"' not in ak_src and 'fov, "inOut"' not in ak_src
    _report("saboteur_linear_cam_and_maxcuts_defaults", mv_ok and st_ok and core_ok and mot_ok and ak_ok,
            f"mv={mv_ok} st={st_ok} core={core_ok} mot={mot_ok} ak={ak_ok}")

    # 2. Atmospheric Film #4 fog defaults + cavern_village accepts sky/fog kwargs
    st_def = sc.Stage()
    spec_def = beatkit.SceneSpec("organic_village")
    builders = [
        build_organic_village()[0],
        build_house_interior()[0],
        build_cavern_village(sky="night", fog_near=14, fog_far=40)[0],
        build_storytime_bedroom()[0],
        build_town_porch_and_doors()[0],
    ]
    fog_ok = (
        st_def.fog_far <= 52
        and spec_def.fog_far <= 52
        and all(b.fog_far <= 52 for b in builders)
        and "fog_far=110" not in (ROOT / "templates" / "explainer_template.py").read_text(encoding="utf-8")
        and "fog_far=120" not in (ROOT / "templates" / "story_time_template.py").read_text(encoding="utf-8")
    )
    _report("saboteur_tight_fog_defaults_and_cavern_kwargs", fog_ok,
            f"stage={st_def.fog_far} spec={spec_def.fog_far} builders={[b.fog_far for b in builders]}")

    # 3. narration.py source preserves real cam.shot from autokey.json (not hardcoded "wide")
    nar_src = (ROOT / "scripts" / "narration.py").read_text(encoding="utf-8")
    nar_ok = 'cam_by_shot.get(sid_s, "wide")' in nar_src and '"cam": "wide"' not in nar_src
    _report("saboteur_narration_preserves_autokey_cam_preset", nar_ok)

    # 4. reference_gate._shot_has_real_handoff accepts 3rd-person 'palms' alongside patChest/present
    ho_ok = rg._shot_has_real_handoff({
        "acts": {"hero": [{"kind": "palms"}, {"kind": "reach"}, {"kind": "lookHands"}]},
        "raw": {"held": {"hero": [{"f": 0, "item": "bread"}]}},
    })
    _report("saboteur_reference_gate_accepts_palms_handoff", ho_ok)

    # 5. Skill docs & templates drop dead 3rd-person present, require raw.cycle with sunDisc, drop ghost ~/.claude paths
    rules_txt = (ROOT / "skills" / "minecraft-story" / "RULES.md").read_text(encoding="utf-8")
    skill_txt = (ROOT / "skills" / "minecraft-story" / "SKILL.md").read_text(encoding="utf-8")
    cine_txt = (ROOT / "skills" / "minecraft-story" / "CINEMATOGRAPHY.md").read_text(encoding="utf-8")
    recipes_txt = (ROOT / "templates" / "RECIPES.md").read_text(encoding="utf-8")
    agent_docs = [(p.name, p.read_text(encoding="utf-8")) for p in sorted((ROOT / "skills" / "minecraft-story" / "agents").glob("*.md"))]
    bad_agents = [nm for nm, txt in agent_docs if "~/.claude/skills/minecraft-story/" in txt and "guard_paths.mjs" not in txt.split("~/.claude/skills/minecraft-story/", 1)[1][:30]]
    # Check strictly that no doc prose still cites ~/.claude/skills/minecraft-story/{RULES,ENGINE_API,FX_BACKLOG,VOICE,SERIES_LOG}
    prose_ghost = [nm for nm, txt in agent_docs if any(f"~/.claude/skills/minecraft-story/{fn}" in txt for fn in ("RULES.md", "ENGINE_API.md", "FX_BACKLOG.md", "VOICE.md", "SERIES_LOG.md")) or "`SKILL` = `~/.claude/skills/minecraft-story`" in txt]
    docs_ok = (
        "palms" in rules_txt and "raw.cycle" in rules_txt and "REFERENCE_BASELINE_CARD.md" in rules_txt
        and "raw.cycle" in skill_txt and "REFERENCE_BASELINE_CARD.md" in skill_txt and "reference_gate.py" in skill_txt
        and "gerak linear terasa seperti mesin" not in cine_txt
        and "heldBy` + `present`" not in recipes_txt
        and not prose_ghost
    )
    _report("saboteur_skill_docs_and_templates_cleaned", docs_ok, f"prose_ghost={prose_ghost}")


def fixture_last_pass_saboteur_fixes(tmp: Path) -> None:
    """Verify final complaint-driven saboteur fixes: south chest default, ci_gate/ship_check fw_ver, golem legSwing, GAIT_MIN, tester duck depth."""
    from prefabs import chest_open_jump

    sc_txt = (ROOT / "scripts" / "safecraft.py").read_text(encoding="utf-8")
    chest_ok = (
        'act.get("facing") or "north"' not in sc_txt
        and sc_txt.count('act.get("facing") or "south"') == 2
        and chest_open_jump([0, 0, 0], [0, 0, 2], [1, 0, 2])["chest"].get("facing") == "south"
    )
    ci_txt = (ROOT / "scripts" / "ci_gate.py").read_text(encoding="utf-8")
    sh_txt = (ROOT / "scripts" / "ship_check.py").read_text(encoding="utf-8")
    fw_ok = (
        'proj / "anim" / "project.json"' in ci_txt
        and 'proj / "anim" / "autokey.json"' in ci_txt
        and 'ak_ver = int(pj_cfg.get("frameworkVersion") or 1)' in sh_txt
    )
    dir_txt = (ROOT / "src" / "minecraft" / "direction.ts").read_text(encoding="utf-8")
    mod_txt = (ROOT / "src" / "minecraft" / "mobs" / "models.ts").read_text(encoding="utf-8")
    mob_txt = (ROOT / "src" / "minecraft" / "mobs" / "Mob.tsx").read_text(encoding="utf-8")
    html_txt = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    rig_ok = (
        "GAIT_MIN = 0.012" in dir_txt
        and "spd < 0.025 && !run ? 0.06 : 0.15" in dir_txt
        and "legSwing: 0.55" in mod_txt
        and 'model.legSwing ?? (model.rig !== "humanoid" ? 0.5 : 1)' in mob_txt
        and "body.position.y = -wHold * 0.36" not in html_txt
        and "body.position.y = -wHold * (0.34" not in html_txt
    )
    _report("last_pass_chest_south_fw_gates_and_rig_fixes", chest_ok and fw_ok and rig_ok,
            f"chest={chest_ok} fw={fw_ok} rig={rig_ok}")


def fixture_v11_continuous_motion_and_front_angles(tmp: Path) -> None:
    """Verify v11 upgrades: tight blend + continuous drift, front-angle safety, grounded library lanterns, keep-alive tail, and 4 new reference_gate checks."""
    from mcshort import cam_director
    import reference_gate as rg
    import safecraft as sc

    # 1. cam_director tight blend & auto continuous glide on flat specs
    blend_ok = all(cam_director.MOVES[m]["blend"] <= 0.24 for m in cam_director.MOVES)
    exp = cam_director._expand_spec({"shot": "wide", "subject": "hero", "azimuth": 0, "fov": 48}, "hero", camera_style="in-this-town")
    drift_ok = abs(float(exp["az1"]) - float(exp["az0"])) >= 8.0 and float(exp["fov1"]) < float(exp["fov0"])
    cd_src = (ROOT / "scripts" / "mcshort" / "cam_director.py").read_text(encoding="utf-8")
    front_ok = "abs(az) > 72.0" in cd_src and "for de in (0.0, 10.0, 20.0, 28.0):" in cd_src
    _report("v11_cam_director_continuous_glide_and_front_angles", blend_ok and drift_ok and front_ok,
            f"blend={blend_ok} drift={drift_ok} front={front_ok} exp=({exp['az0']}->{exp['az1']}, {exp['fov0']}->{exp['fov1']})")

    # 2. safecraft: library lanterns grounded to y=5 under y=6 roof, rear single-actor rejected, auto-drift & keep-alive tail active
    st_lib = sc.Stage(sky="day")
    st_lib.add_library()
    lantern_ys = {y for (x, y, z), b in st_lib.grid.items() if b == "lantern_hang"}
    sb = sc.ShotBuilder("in-this-town", cast={"hero": {"mob": "player", "h": 1.8}})
    rear_blocked = False
    try:
        sb.add_shot("01", set_name="s", shot="over_shoulder", subject="hero", figs={"hero": {"at": [0, 0, 2], "facing": 0}}, acts={"hero": [{"kind": "nod", "f": 4, "len": 10}]})
    except ValueError:
        rear_blocked = True
    sb.add_shot("01", set_name="s", shot="three_quarter", subject="hero", figs={"hero": {"at": [0, 0, 2], "facing": 0}}, acts={"hero": [{"kind": "wave", "f": 4, "len": 14}]})
    s01 = sb.shots["01"]
    cam01 = s01["cam"]
    acts01 = s01["acts"]["hero"]
    sc_ok = (
        lantern_ys == {5}
        and rear_blocked
        and abs(float(cam01["azimuthTo"]) - float(cam01["azimuth"])) >= 9.5
        and float(cam01["fov0"] if "fov0" in cam01 else cam01["fov"]) - float(cam01["fovTo"]) >= 4.5
        and any(a.get("kind") == "wave" for a in acts01)
        and not any(a.get("kind") in ("lookHands", "sigh", "hipsHands", "shrug", "patChest", "armsCrossed") for a in acts01)
    )
    _report("v11_safecraft_grounded_lanterns_rear_ban_drift_and_keepalive", sc_ok,
            f"lantern_ys={lantern_ys} rear_blocked={rear_blocked} cam={cam01} acts={acts01}")

    # 3. tester.html raw camera parity (camMeta, sub_shots, negated Minecraft yaw, 0 base64)
    html_txt = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    t_ok = (
        "camMeta:" in html_txt
        and "Array.isArray(meta.shots)" in html_txt
        and "-(rs.facing || 0) * rad" in html_txt
        and "data:image/png;base64" not in html_txt
    )
    _report("v11_tester_raw_camera_honors_subshots_drift_and_mc_yaw", t_ok)

    # 4. reference_gate catches all 4 new checks on a sloppy 12-shot fw4 episode
    slop = tmp / "v11-slop"
    (slop / "anim").mkdir(parents=True, exist_ok=True)
    (slop / "PLAN.md").write_text(
        "# Plan\n## 1. Story Snapshot\n- Two zones: yard, hut.\n"
        "## 2. Reference Study Ledger\n"
        "- `topics/in-this-town/reference/creeper-parents/` (`ANALYSIS.md`): 2.03s median cuts and physical comedy.\n"
        "- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): 7-step verb plan and burst allowlist.\n"
        "## 3. 6-Point Baseline Scorecard\nScore: 6/6\n"
        "## 4. 7-Step Key-Verb Action Plan\n- a (01): s1->s2->s3->s4->s5->s6.\n- b (02): s1->s2->s3->s4->s5->s6.\n- c (03): s1->s2->s3->s4->s5->s6.\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    cues = ["# Slop", "# clip 01-a", "[01] Why did he stare at the wooden fence?"] + [f"[{i:02d}] He stepped past the fence quietly." for i in range(2, 12)] + ["# clip 02-b wait 1.0", "[12] Quiet breath at dawn."]
    (slop / "narration.md").write_text("\n".join(cues) + "\n", encoding="utf-8")
    (slop / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4}), encoding="utf-8")
    (slop / "anim" / "shots.json").write_text(json.dumps({"fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 75, "b": i * 75 - 1, "cam": "wide"} for i in range(1, 13)]}), encoding="utf-8")
    shots12 = {
        f"{i:02d}": {
            "set": "yard-day" if i <= 6 else "hut-dawn",
            "cam": {"shot": "over_shoulder" if i == 2 else "wide", "subject": "hero"},
            "figs": {"hero": {"at": [0, 0, 2], "facing": 0}},
            "acts": {"hero": [{"kind": "nod", "f": 4, "len": 12}]},
            "raw": {},
        }
        for i in range(1, 13)
    }
    (slop / "anim" / "autokey.json").write_text(json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}}, "shots": shots12}), encoding="utf-8")
    sf, _ = rg.check_reference_compliance(slop, strict_flag=True, fw_ver=4)
    stxt = "\n".join(sf)
    need_v11 = ("ACT_DEAD_TAIL_FREEZE", "SINGLE_ACTOR_REAR_ANGLE", "FLAT_WIDE_NAMED_OBJECT", "STATIC_CAM_NO_DRIFT")
    missing_v11 = [k for k in need_v11 if k not in stxt]
    _report("v11_reference_gate_catches_dead_tail_rear_wide_and_static_cam", not missing_v11, f"missing={missing_v11}")


def fixture_v12_hand_head_accessories_and_fullscreen(tmp: Path) -> None:
    """Ensure bone-locked hand items, universal head/body accessories, sign framing, and tester fullscreen stay wired."""
    import safecraft
    import prefabs

    # 1. hold_item + ShotBuilder auto-sync props.heldBy -> raw.held
    hi = safecraft.hold_item("golem", "poppy", f=4, to=48, prop_id="p-poppy")
    assert hi["heldBy"] == "golem" and hi["item"] == "poppy" and hi["id"] == "p-poppy"
    sb = safecraft.ShotBuilder("in-this-town", cast={"golem": {"mob": "iron_golem", "wear": [safecraft.wear_accessory("sunglasses", color="#111111")]}})
    sb.add_shot("01", set_name="main", subject="golem", figs={"golem": {"at": [0, 0, 0], "facing": 0}},
                props=[hi], acts={"golem": [{"kind": "reach", "f": 4, "len": 16, "target": [0, 1, 1]}]})
    assert sb.shots["01"]["raw"]["held"]["golem"] == [{"f": 4, "item": "poppy"}, {"f": 48}]
    assert "_hold_f" not in sb.shots["01"]["props"][0] and "_hold_to" not in sb.shots["01"]["props"][0]
    sb.add_shot("02", set_name="main", subject="golem", figs={"golem": {"at": [0, 0, 0], "facing": 0}},
                held={"golem": "emerald"}, acts={"golem": [{"kind": "nod", "f": 0, "n": 2}]})
    assert sb.shots["02"]["raw"]["held"]["golem"] == [{"f": 0, "item": "emerald"}]
    _report("v12_hold_item_and_autosync", True, "")

    # 2. wear_accessory helper + prefabs exports + autokey forwarding
    w_sg = prefabs.wear_accessory("sunglasses")
    w_it = prefabs.wear_accessory("poppy", "ear_r", scale=0.8)
    assert w_sg == {"kind": "sunglasses", "slot": "eyes"}
    assert w_it == {"item": "poppy", "slot": "ear_r", "scale": 0.8}
    ak_txt = (ROOT / "scripts/mcshort/autokey.py").read_text(encoding="utf-8")
    assert 'cf.get("wear")' in ak_txt and 'm["wear"]' in ak_txt
    _report("v12_wear_accessory_helper_and_autokey", True, "")

    # 3. Remotion accessories module, Mob.tsx cracked-golem fist fix, Actors.tsx, schema, compile.ts
    acc_p = ROOT / "src/minecraft/mobs/accessories.ts"
    mob_txt = (ROOT / "src/minecraft/mobs/Mob.tsx").read_text(encoding="utf-8")
    act_txt = (ROOT / "src/minecraft/Actors.tsx").read_text(encoding="utf-8")
    sch_txt = (ROOT / "src/director/schema/minecraft.ts").read_text(encoding="utf-8")
    cmp_txt = (ROOT / "src/director/minecraft/compile.ts").read_text(encoding="utf-8")
    ok_ts = (
        acc_p.is_file()
        and "export const slotAnchor" in acc_p.read_text(encoding="utf-8")
        and "export const attachWear" in acc_p.read_text(encoding="utf-8")
        and 'model.defaultTexture.startsWith("entity/iron_golem")' in mob_txt
        and 'model.defaultTexture === "entity/iron_golem/iron_golem"' not in mob_txt
        and "attachWear(" in mob_txt
        and "wear?: import(\"./types\").WearItem[]" in act_txt
        and "WearItemSchema" in sch_txt
        and "for (const w of mob.wear ?? [])" in cmp_txt
    )
    _report("v12_remotion_accessories_and_golem_fist", ok_ts, "")

    # 4. Tester HTML fullscreen fix, held auto-sync, api.hold/api.wear, tx.size, zero base64
    th_txt = (ROOT / "tools/tester/tester.html").read_text(encoding="utf-8")
    ok_th = (
        "grid-template-rows: minmax(0, 1fr) 158px;" in th_txt
        and "grid-template-rows: 0 minmax(0, 1fr) 158px 0;" not in th_txt
        and "Auto-sync props=[{heldBy, item}] into held[who]" in th_txt
        and "function _slotAnchor(" in th_txt
        and "function _attachWear(" in th_txt
        and "hold: (id, item, f = 0, to = null)" in th_txt
        and "wear: (id, specOrList)" in th_txt
        and "tx.size != null" in th_txt
        and "data:image/png;base64" not in th_txt
    )
    _report("v12_tester_fullscreen_hold_wear_and_signs", ok_th, "")

    # 5. Reference gate catches HELD_PROP_NOT_RENDERED and SIGN_UNFRAMED_OR_EMPTY
    pdir = tmp / "v12_gate_proj"
    (pdir / "anim").mkdir(parents=True, exist_ok=True)
    shots_map = {}
    nar_lines = []
    for i in range(1, 13):
        sid = f"{i:02d}"
        shots_map[sid] = {
            "set": "main",
            "cam": {"shot": "medium", "subject": "hero", "fov": 44, "fovTo": 40, "azimuth": 10, "azimuthTo": 2},
            "figs": {"hero": {"at": [0, 0, 0], "facing": 0}},
            "acts": {"hero": [{"kind": "nod", "f": 4, "len": 48}]},
            "props": [{"id": "p1", "item": "poppy", "heldBy": "hero"}] if i == 2 else [],
            "raw": {},
        }
        nar_lines.append(f"[{sid}] He slapped a sign on the wall." if i == 3 else f"[{sid}] Line {sid} moved fast.")
    (pdir / "anim/autokey.json").write_text(json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player"}}, "shots": shots_map}), encoding="utf-8")
    (pdir / "anim/project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town", "title": "Test"}), encoding="utf-8")
    (pdir / "anim/shots.json").write_text(json.dumps({"fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 60, "b": i * 60 - 1} for i in range(1, 13)]}), encoding="utf-8")
    (pdir / "narration.md").write_text("\n".join(nar_lines) + "\n", encoding="utf-8")
    import reference_gate
    fails, _ = reference_gate.check_reference_compliance(pdir, strict_flag=True, fw_ver=4)
    ftxt = "\n".join(fails)
    ok_rg = "HELD_PROP_NOT_RENDERED" in ftxt and "SIGN_UNFRAMED_OR_EMPTY" in ftxt
    _report("v12_reference_gate_held_and_sign_parity", ok_rg, f"found={[x.split(':')[0] for x in fails if 'HELD_PROP' in x or 'SIGN_UNFRAMED' in x]}")


def fixture_v13_shader_nametags_skin_phasing_and_look_cam(tmp: Path) -> None:
    """Verify server-shaders default, official InThisTown skin, vanilla oak sign, bigger held items, NameTags, 9:16 sign fit, and anti-phasing/look-cam/mismatch gates."""
    import safecraft
    import reference_gate

    # 1. Default shader = server-shaders + official InThisTown skin auto-default + vanilla oak sign + sign span auto-fit
    assert safecraft.TOPIC_CONFIGS["in-this-town"]["shader"] == "server-shaders"
    sb = safecraft.ShotBuilder("in-this-town", cast={"hero": {"mob": "player"}, "friend": {"mob": "player"}})
    assert sb.cast["hero"]["skin"] == "wide/itt_red" and sb.cast["friend"]["skin"] == "wide/itt_girl"
    sign = safecraft.make_sign_board([4.5, 1.15, -0.92], standing=True)
    assert sign["boxes"][0]["tex"] == "block/oak_planks" and sign["boxes"][1]["tex"] == "block/spruce_planks"
    sb.add_shot("01", set_name="main", subject="face:hero", shot="face_closeup",
                figs={"hero": {"at": [0, 0, 0], "facing": 0}},
                acts={"hero": [{"kind": "nod", "f": 4, "len": 40}]})
    assert sb.shots["01"]["figs"]["hero"].get("look") != "cam", "Guard 2b must not auto-inject look='cam'"
    sb.add_shot("02", set_name="main", subject="hero", shot="three_quarter", cut=True,
                sub_shots=[safecraft.sub_shot("prop_closeup", {"at": [4.5, 1.5, -0.9], "h": 1.2}, 0, 40)],
                figs={"hero": {"at": [2.0, 0, 0], "facing": -90}},
                acts={"hero": [{"kind": "nod", "f": 4, "len": 40}]},
                raw={"texts": [{"at": [4.5, 1.5, -0.9], "face": "+z", "text": "OPEN"}]})
    assert sb.shots["02"]["cam"]["shots"][0]["subject"].get("span") == 2.0
    _report("v13_safecraft_shader_skin_sign_and_no_auto_look_cam", True, "")

    # 2. Tester HTML shader parity, ACESFilmic, PCF shadows, NameTags, larger held items, clean sign ink, 9:16 fit, wall push-out
    th_txt = (ROOT / "tools/tester/tester.html").read_text(encoding="utf-8")
    ok_th = (
        "const _MC_SHADER_RIG =" in th_txt
        and "T.ACESFilmicToneMapping" in th_txt
        and "R.shadowMap.enabled = true;" in th_txt
        and "function _makeNameTagSprite(" in th_txt
        and "const holdSz = isGolemH ? 0.92" in th_txt
        and "Clean vanilla Minecraft sign ink directly on the oak_planks board" in th_txt
        and "const dFitW = (spanEff * 0.68)" in th_txt
        and "Anti-clipping & occlusion:" in th_txt
        and "data:image/png;base64" not in th_txt
    )
    _report("v13_tester_shader_nametag_prop_sign_and_anticlip", ok_th, "")

    # 3. Reference gate catches EXCESSIVE_LOOK_CAM, STANDING_PAN_SPAM, ACTOR_PHASING, SMOKE_BURST_MISSING, SIGN_UNFRAMED_OR_EMPTY(town board)
    pdir = tmp / "v13_gate_proj"
    (pdir / "anim").mkdir(parents=True, exist_ok=True)
    shots_map = {}
    nar_lines = []
    for i in range(1, 13):
        sid = f"{i:02d}"
        figs = {"hero": {"at": [0.0, 0.0, 0.0], "facing": 0, "look": "cam"}}
        if i == 2:
            figs["cat"] = {"at": [0.1, 0.0, 0.0], "facing": 0}
        shots_map[sid] = {
            "set": "main",
            "cam": {"shot": "medium", "subject": "hero", "fov": 44, "fovTo": 40, "azimuth": 10, "azimuthTo": 2},
            "figs": figs,
            "acts": {"hero": [{"kind": "nod", "f": 4, "len": 48}]},
            "raw": {},
        }
        if i == 3:
            nar_lines.append(f"[{sid}] Black smoke puffed up from the pan.")
        elif i == 4:
            nar_lines.append(f"[{sid}] He asked him to read the town board.")
        elif i == 5:
            nar_lines.append(f"[{sid}] He offered a flower to his friend.")
        else:
            nar_lines.append(f"[{sid}] Line {sid} runs along.")
    (pdir / "anim/autokey.json").write_text(json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player", "skin": "wide/itt_red"}, "cat": {"mob": "cat"}}, "shots": shots_map}), encoding="utf-8")
    (pdir / "anim/project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town", "title": "Test V13"}), encoding="utf-8")
    (pdir / "anim/shots.json").write_text(json.dumps({"fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 60, "b": i * 60 - 1} for i in range(1, 13)]}), encoding="utf-8")
    (pdir / "narration.md").write_text("\n".join(nar_lines) + "\n", encoding="utf-8")
    fails, _ = reference_gate.check_reference_compliance(pdir, strict_flag=True, fw_ver=4)
    ftxt = "\n".join(fails)
    need = ["EXCESSIVE_LOOK_CAM", "STANDING_PAN_SPAM", "ACTOR_PHASING", "SMOKE_BURST_MISSING", "SIGN_UNFRAMED_OR_EMPTY", "OFFER_HANDOFF_NO_ARC"]
    miss = [k for k in need if k not in ftxt]
    _report("v13_reference_gate_catches_look_cam_pan_phase_and_mismatch", not miss, f"missing={miss}")


def fixture_v14_anti_blandness_and_zombie_lighting(tmp: Path) -> None:
    """Verify nod-spam removal, 3/4 two-shot bias, zombie-matched tester shading, and anti-blandness gates."""
    import safecraft
    import reference_gate

    # 1. safecraft auto-life & keep-alive tail diversify instead of spamming `nod`
    sb = safecraft.ShotBuilder("in-this-town", cast={"hero": {"mob": "player"}, "pal": {"mob": "player"}})
    _v14_shots = ["two_shot", "three_quarter", "medium", "low_angle"]
    for i in range(1, 5):
        sb.add_shot(f"{i:02d}", set_name="main", subject="two:hero,pal", shot=_v14_shots[i - 1],
                    figs={"hero": {"at": [-1.0, 0, 2.0], "facing": 0}, "pal": {"at": [1.0, 0, 2.0], "facing": 0}},
                    acts={"hero": [{"kind": "shrug", "f": 4, "len": 12}]})
    kinds = {a["kind"] for sp in sb.shots.values() for al in (sp.get("acts") or {}).values() for a in al if isinstance(a, dict)}
    _report("v14_safecraft_no_nod_spam_autolife", "nod" not in kinds and kinds <= {"expr", "shrug"}, f"kinds={sorted(kinds)}")

    # 2. Tester HTML uses warm lavender-bounce zombie lighting + 3/4 grpYaw two-shot bias
    th_txt = (ROOT / "tools/tester/tester.html").read_text(encoding="utf-8")
    ok_th = (
        "hemiSky: '#e1ecff', hemiGround: '#b7a1c6', hemi: 1.35, sun: '#ffdfbb', sunI: 2.45" in th_txt
        and "let grpYaw = 0;" in th_txt
        and "const baseYaw = rs.isPoint ? 0 : isWorldSpace ? (rs.grpYaw || 0)" in th_txt
        and "data:image/png;base64" not in th_txt
    )
    _report("v14_tester_zombie_lighting_and_3q_twoshot", ok_th, "")

    # 3. cam_director shifts opposing two-shots off flat 90-deg side profile
    cd_txt = (ROOT / "scripts/mcshort/cam_director.py").read_text(encoding="utf-8")
    _report("v14_cam_director_3q_twoshot_bias", 'abs(S["fwd"][0]) > 0.85' in cd_txt, "")

    # 4. Reference gate catches NOD_SPAM, SIDE_PROFILE_SPAM, FLAT_CAMERA_RANGE, ACT_MONOTONY
    pdir = tmp / "v14_bland"
    (pdir / "anim").mkdir(parents=True, exist_ok=True)
    shots_map = {}
    for i in range(1, 13):
        shots_map[f"{i:02d}"] = {
            "set": "main",
            "cam": {"shot": "two_shot", "subject": "two:hero,pal", "fov": 45, "fovTo": 41, "azimuth": 14, "azimuthTo": 4},
            "figs": {"hero": {"at": [-1, 0, 2], "facing": -90}, "pal": {"at": [1, 0, 2], "facing": 90}},
            "acts": {"hero": [{"kind": "nod", "f": 4, "len": 40}], "pal": [{"kind": "wave", "f": 4, "len": 40}]},
            "raw": {},
        }
    (pdir / "anim/autokey.json").write_text(json.dumps({"frameworkVersion": 4, "cast": {"hero": {"mob": "player", "skin": "wide/itt_red"}, "pal": {"mob": "player", "skin": "wide/itt_girl"}}, "shots": shots_map}), encoding="utf-8")
    (pdir / "anim/project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town", "title": "Bland Test"}), encoding="utf-8")
    (pdir / "anim/shots.json").write_text(json.dumps({"fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 60, "b": i * 60 - 1} for i in range(1, 13)]}), encoding="utf-8")
    (pdir / "narration.md").write_text("\n".join(f"[{i:02d}] Line {i:02d} plays." for i in range(1, 13)) + "\n", encoding="utf-8")
    fails, _ = reference_gate.check_reference_compliance(pdir, strict_flag=True, fw_ver=4)
    ftxt = "\n".join(fails)
    need = ["NOD_SPAM", "SIDE_PROFILE_SPAM", "FLAT_CAMERA_RANGE", "ACT_MONOTONY"]
    miss = [k for k in need if k not in ftxt]
    _report("v14_reference_gate_catches_blandness", not miss, f"missing={miss}")


def fixture_v15_hy41_fixes_and_simulation_topic(tmp: Path) -> None:
    import subprocess
    import safecraft as sc
    import beatkit as bk
    import verify_tester as vt

    # 1. safecraft raw.held emits real item names ('bone'), never prop IDs ('bone-hero' / 'prop-01-bone')
    pdir = tmp / "hy41-fix-check"
    (pdir / "anim").mkdir(parents=True, exist_ok=True)
    (pdir / "narration.md").write_text(
        "```narration\n# clip 01-test\n"
        "[01] Short hook!\n"
        "[02] Then he grabbed a shiny bone and ran across the wide dark village square.\n"
        "[03] He handed the bone over!\n"
        "```\n",
        encoding="utf-8",
    )
    sb = sc.ShotBuilder(topic="in-this-town", default_set="sq")
    sb.add_shot("01", set_name="sq", subject="hero", shot="wide",
                figs={"hero": {"at": [0.0, 0.0, 0.0], "facing": 0}},
                actions=[{"do": "pickup", "who": "hero", "item": "bone", "f": 8, "from": [0.4, 0.8, 0.5]}])
    sb.add_shot("02", set_name="sq", subject="hero", shot="reaction_closeup", cut=True,
                figs={"hero": {"at": [0.0, 0.0, 0.0], "facing": 0}, "dad": {"at": [1.8, 0.0, 0.0], "facing": 180}},
                actions=[{"do": "handoff", "from": "hero", "to": "dad", "item": "bone", "f": 10}])
    sb.add_shot("03", set_name="sq", subject="hero", shot="low_angle", cut=True,
                figs={"hero": {"at": [0.0, 0.0, 0.0], "facing": 0}},
                acts={"hero": [{"kind": "thumbsUp", "f": 4, "len": 16}]})
    sb.write(pdir)
    ak = json.loads((pdir / "anim" / "autokey.json").read_text(encoding="utf-8"))
    held01 = ak["shots"]["01"]["raw"]["held"]["hero"]
    held02_h = ak["shots"]["02"]["raw"]["held"]["hero"]
    held02_d = ak["shots"]["02"]["raw"]["held"]["dad"]
    assert held01[-1]["item"] == "bone", held01
    assert held02_h[0]["item"] == "bone" and held02_d[-1]["item"] == "bone", (held02_h, held02_d)
    sj = json.loads((pdir / "anim" / "shots.json").read_text(encoding="utf-8"))
    durs = [s["b"] - s["a"] + 1 for s in sj["shots"]]
    cams = [s["cam"] for s in sj["shots"]]
    assert len(set(durs)) >= 2, f"expected varied shots.json durations, got {durs}"
    assert cams == ["wide", "reaction_closeup", "low_angle"], cams
    _report("v15_safecraft_held_items_and_varied_shots_json", True)

    # 2. beatkit run(src='far_left') keeps explicit src instead of overwriting with 'prev'
    bk_code = (ROOT / "scripts" / "beatkit.py").read_text(encoding="utf-8")
    assert 'if who in scene_actor_slot and not is_cut and src == "prev":' in bk_code
    assert 'via_expr = f\'["prev", {src_pt}, {dst_pt}]\'' in bk_code
    assert '"shake": [{"f": 6, "amp": 0.24, "len": 12}]' in bk_code
    assert '"fadeBlack": [[0, 0.0], ["end-14", 0.0], ["end", 1.0]]' in bk_code
    _report("v15_beatkit_run_src_and_polish_defaults", True)

    # 3. tester.html supports 16:9 aspect, 4 new acts, memeFaces/simToasts/simSidebar & MASTER_BASE64=0
    t_html = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    for act_name in ("hipsHands", "lookHands", "thumbsUp", "swing"):
        assert act_name in t_html, f"missing {act_name} in tester.html"
        assert act_name in vt.TESTER_SUPPORTED_ACTS, f"missing {act_name} in verify_tester.py"
    assert "P?.aspect || 9 / 16" in t_html
    assert "memeFaceDecal" in t_html and "simToasts" in t_html and "simSidebar" in t_html
    assert "data:image/png;base64" not in t_html
    _report("v15_tester_16x9_acts_meme_faces_and_master_clean", True)

    # 4. simulation topic helpers, meme face PNGs, and preflight hard gates
    assert len(sc.MEME_FACES) == 9
    for fn in sc.MEME_FACES:
        assert (ROOT / "assets" / "faces" / "meme" / f"{fn}.png").is_file(), f"missing meme face {fn}.png"
    assert sc.meme_face("v001", "wrinkle_shock", 4, 24)["face"] == "wrinkle_shock"
    assert sc.sim_toast("Hi", kind="challenge")["kind"] == "challenge"
    assert sc.sim_sidebar("SIM", [("IQ", -4)])["rows"] == [["IQ", "-4"]]
    # Real file-backed meme SFX pack exists & is registered in sound.py + preflight.py
    for sfx_name in ("anime_wow", "vine_boom", "bruh", "heheheha_laugh", "boo_womp", "metal_pipe", "record_scratch"):
        assert (ROOT / "assets" / "sfx" / f"{sfx_name}.mp3").is_file(), f"missing assets/sfx/{sfx_name}.mp3"
    _sim_bad = ROOT / "projects" / "_tmp-test-sim-bad"
    try:
        shutil.rmtree(_sim_bad, ignore_errors=True)
        (_sim_bad / "anim").mkdir(parents=True)
        (_sim_bad / "sets").mkdir(parents=True)
        (_sim_bad / "anim" / "project.json").write_text(json.dumps({
            "slug": "_tmp-test-sim-bad", "topic": "simulation", "frameworkVersion": 4,
            "width": 1080, "height": 1920,
            "direction": {"continuous": True, "maxCuts": 16, "shader": "server-shaders", "cameraStyle": "simulation", "captions": {"style": "none"}},
        }))
        (_sim_bad / "anim" / "shots.json").write_text(json.dumps({
            "fps": 30, "shots": [{"id": "01", "a": 0, "b": 1799, "trans": "cut", "cam": "wide", "cues": []}]
        }))
        (_sim_bad / "anim" / "autokey.json").write_text(json.dumps({
            "topic": "simulation", "frameworkVersion": 4, "cast": sc.TOPIC_CONFIGS["simulation"]["cast"],
            "shots": {"01": {"set": "s", "cam": {"subject": "v001", "shot": "wide"}, "figs": {"v001": {"at": [0, 0, 0], "facing": 0}}, "acts": {"v001": [{"kind": "wave", "f": 2, "len": 12}]}, "raw": {}}},
        }))
        (_sim_bad / "sound.json").write_text(json.dumps({"film": "_tmp-test-sim-bad", "silent": True, "music": {"track": "assets/music/up_happy.m4a", "gain": -13, "sections": [{"from": "01", "mood": "playful", "gain": 0}]}, "beds": [], "sfx": [{"at": 1.0, "sfx": "pop"}]}))
        (_sim_bad / "narration.md").write_text("# silent\n")
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "preflight.py"), "_tmp-test-sim-bad", "--strict"], capture_output=True, text=True)
        out = r.stdout + r.stderr
        assert r.returncode != 0
        assert "SIM_NOT_WIDESCREEN" in out, out
        assert "SIM_MISSING_SFX_SPAM" in out, out
        assert "SIM_MISSING_MEME_FACES" in out, out
    finally:
        shutil.rmtree(_sim_bad, ignore_errors=True)
    # verify_tester rejects BAD_SHAKE pair list and accepts valid shake dict
    bad_h = tmp / "bad_shake.html"
    bad_p = {"slug": "s", "files": [["anim/autokey.json", json.dumps({"shots": {"01": {"raw": {"shake": [[0, 0.2]]}}}})]]}
    bad_h.write_text(f"<script>window.__PRELOADED_PROJECT__={json.dumps(bad_p)};</script>")
    errs, _ = vt.verify_html(bad_h, expected_slug="s")
    assert any("BAD_SHAKE" in e for e in errs), errs
    ok_h = tmp / "ok_sim.html"
    ok_p = {"slug": "s", "files": [["anim/autokey.json", json.dumps({"shots": {"01": {"acts": {"v001": [{"kind": "hipsHands", "f": 0}, {"kind": "lookHands", "f": 4}, {"kind": "thumbsUp", "f": 8}, {"kind": "swing", "f": 12}]}, "raw": {"shake": [{"f": 6, "amp": 0.2, "len": 12}], "held": {"v001": [{"f": 0, "item": "emerald"}]}, "memeFaces": [{"who": "v001", "face": "wrinkle_shock", "f": 0}], "simToasts": [{"title": "Boom", "f": 2}], "simSidebar": {"title": "SIM", "rows": [["IQ", -1]]}}}}})]]}
    ok_h.write_text(f"<script>window.__PRELOADED_PROJECT__={json.dumps(ok_p)};</script>")
    errs2, warns2 = vt.verify_html(ok_h, expected_slug="s")
    assert not errs2 and not warns2, (errs2, warns2)
    _report("v15_simulation_topic_meme_faces_sfx_and_verify_tester", True)


def fixture_v16_upright_faces_no_slow_pan_simkit_and_beatkit(tmp: Path) -> None:
    """Verify v16 fixes: upright meme faces, no slow pan on simulation, simkit causal storytelling, 4 new sim gates, BeatKit auto-FX + cam_bake."""
    import subprocess
    from mcshort import cam_director, cam_bake
    import safecraft as sc
    import beatkit as bk
    import simkit as sk

    # 1. Meme faces MUST use rotation.x = Math.PI (NOT rotation.y) in both Mob.tsx and tester.html
    mob_src = (ROOT / "src" / "minecraft" / "mobs" / "Mob.tsx").read_text(encoding="utf-8")
    t_html = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    mob_idx = mob_src.index('mDecal.name = "memeFaceDecal"')
    mob_slice = mob_src[mob_idx : mob_idx + 1000]
    th_idx = t_html.index("decal.name = 'memeFaceDecal'")
    th_slice = t_html[th_idx : th_idx + 1000]
    assert "mDecal.rotation.x = Math.PI;" in mob_slice and "mDecal.rotation.y = Math.PI" not in mob_slice, mob_slice
    assert "decal.rotation.x = Math.PI;" in th_slice and "decal.rotation.y = Math.PI" not in th_slice, th_slice
    assert "entity/zombie_villager" in mob_slice and "entity/zombie_villager" in th_slice
    assert "entity/iron_golem" in mob_slice and "entity/iron_golem" in th_slice
    assert "-4.60" in mob_slice and "-4.60" in th_slice and "-5.65" in mob_slice and "-5.65" in th_slice
    assert "dispose" in mob_src[mob_idx - 800 : mob_idx] and "dispose" in t_html[th_idx - 1400 : th_idx]
    assert "_memeFaceTexCache" in mob_src
    assert "data:image/png;base64" not in t_html
    stage_src = (ROOT / "scripts" / "stage_composition.py").read_text(encoding="utf-8")
    assert 'public' in stage_src and 'faces' in stage_src and 'meme' in stage_src
    items_src = (ROOT / "src" / "minecraft" / "Items.tsx").read_text(encoding="utf-8")
    assert "Math.max(1, s.toss ??" in items_src
    _report("v16_meme_face_upright_orientation", True)

    # 2. Living varied simulation camera (no slow-pan monotony & no dead [p0,p0] holds!) + no talk + real-length keep-alive tail
    exp_sim = cam_director._expand_spec({"shot": "wide", "subject": "v001", "azimuth": 0, "fov": 48}, "v001", camera_style="simulation")
    assert exp_sim["move"] != "hold" and (
        abs(exp_sim["az1"] - exp_sim["az0"]) >= 1.0
        or abs(exp_sim["el1"] - exp_sim["el0"]) >= 1.0
        or abs(exp_sim["fov1"] - exp_sim["fov0"]) >= 0.8
    ), exp_sim

    sb_sim = sc.ShotBuilder("simulation", default_set="sq")
    talk_blocked = False
    try:
        sb_sim.add_shot("01", set_name="sq", subject="v001", shot="wide",
                        figs={"v001": {"at": [0, 0, 0], "facing": 0}},
                        acts={"v001": [{"kind": "talk", "f": 0, "len": 16}]})
    except ValueError:
        talk_blocked = True
    assert talk_blocked, "ShotBuilder(simulation) must forbid 'talk' acts!"
    sb_sim.add_shot("01", set_name="sq", subject="v001", shot="wide",
                    figs={"v001": {"at": [0, 0, 0], "facing": 0}},
                    acts={"v001": [{"kind": "lookUp", "f": 2, "len": 20}]})
    assert sb_sim.shots["01"]["cam"]["move"] == "cut" and "static_cam" in sb_sim.shots["01"]["raw"]["tags"]
    assert "azimuthTo" not in sb_sim.shots["01"]["cam"]

    # Narrative archetypes vary across 4 shots + keep-alive scales to long shot (115f)
    sb_itt = sc.ShotBuilder("in-this-town", cast={"hero": {"mob": "player", "h": 1.8}}, default_set="sq",
                            cues={"01": "One " * 10 + "word."})
    _sh_seq = ("three_quarter", "medium", "low_angle", "wide")
    for idx_a, sh_nm in enumerate(_sh_seq, 1):
        sb_itt.add_shot(f"{idx_a:02d}", set_name="sq", subject="hero", shot=sh_nm, cut=True,
                        figs={"hero": {"at": [0, 0, 0], "facing": 0}},
                        acts={"hero": [{"kind": "wave", "f": 2, "len": 12}]})
    az_deltas = [round(float(sb_itt.shots[f"{i:02d}"]["cam"]["azimuthTo"]) - float(sb_itt.shots[f"{i:02d}"]["cam"]["azimuth"]), 1) for i in range(1, 5)]
    assert len(set(az_deltas)) >= 3, f"expected varied camera archetypes, got az_deltas={az_deltas}"
    max_end_01 = max(a["f"] + a.get("len", 0) for a in sb_itt.shots["01"]["acts"]["hero"] if isinstance(a.get("f"), (int, float)))
    assert max_end_01 <= 20, f"expected NO hash-picked filler keep-alive tail on ~115f shot, got end {max_end_01}f"
    assert {a["kind"] for a in sb_itt.shots["01"]["acts"]["hero"]} >= {"wave"}, sb_itt.shots["01"]["acts"]["hero"]
    assert "isSimTopic" in t_html and "simLockDefault" in t_html and "isSnapMove" in t_html
    _report("v16_no_slow_pan_simulation_and_varied_camera_defaults", True)

    # 3. simkit compiles user's exact apple-tree outline + preflight catches all 4 new simulation gates
    sim_dir = tmp / "v16-apple-sim"
    (sim_dir / "sets").mkdir(parents=True, exist_ok=True)
    apple_shots = [
        sk.look_up_spot("v001", [1.0, 0.0, 4.2], [2.0, 3.6, 2.2], set_name="sq", dur=84, prop_item="apple"),
        sk.stomp_tree_drop("v001", [2.0, 0.0, 2.3], [2.0, 1.2, 1.5], item="apple", drop_from=[2.0, 3.6, 2.2], drop_land=[2.0, 0.25, 2.8], set_name="sq", dur=86),
        sk.pickup_and_eat("v001", [1.0, 0.0, 4.2], [2.0, 0.25, 2.8], item="apple", set_name="sq", dur=92),
        sk.woods_peek_idea("v002", [-5.0, 0.0, 2.9], [1.8, 1.2, 3.0], eater="v001", eater_pos=[1.8, 0.0, 3.4], eater_item="apple", set_name="sq", dur=84),
        sk.anvil_bonk_drop("v002", [0.0, 0.0, 3.5], set_name="sq", dur=84),
        sk.chase_sprint("v003", [-3.0, 0.0, 3.2], [4.0, 0.0, 3.2], "v002", [-5.5, 0.0, 3.6], [1.8, 0.0, 3.6], set_name="sq", dur=86),
        sk.payoff_share("v001", [0.0, 0.0, 3.5], "v002", [1.8, 0.0, 3.5], set_name="sq", dur=90, fade_out=True),
    ]
    # Short-duration clamping check (no <=0 memeFace length or out-of-range keys)
    short_s = sk.stomp_tree_drop("v001", [2.0, 0.0, 2.3], [2.0, 1.2, 1.5], drop_from=[2.0, 3.6, 2.2], drop_land=[2.0, 0.25, 2.8], dur=42)
    assert all(m["len"] >= 1 and m["f"] < 42 for m in short_s.raw["memeFaces"])
    assert all(it["toss"] >= 4 and it["toss"] == it["dur"] for it in short_s.raw["items"])

    ak_p, snd_p = sk.build_simulation(sim_dir, apple_shots)
    ak_obj = json.loads(ak_p.read_text(encoding="utf-8"))
    snd_obj = json.loads(snd_p.read_text(encoding="utf-8"))
    assert all(a.get("kind") != "talk" for sp in ak_obj["shots"].values() for al in (sp.get("acts") or {}).values() for a in al)
    for sid_s, sp_s in ak_obj["shots"].items():
        rcam = sp_s["raw"].get("cam") or []
        assert rcam, f"missing baked raw.cam on shot {sid_s}"
        fs_c = [k["f"] for k in rcam]
        assert fs_c == sorted(fs_c) and len(fs_c) == len(set(fs_c)), f"non-strict raw.cam frames on {sid_s}: {fs_c}"
        for it_e in sp_s["raw"].get("items") or []:
            assert it_e.get("toss", 1) >= 1, f"zero toss on {sid_s}: {it_e}"
    # snap_zoom arrival key (f_snap) MUST carry expoOut (both direction.ts & tester.html read arrival key ease!)
    rc04 = ak_obj["shots"]["04"]["raw"]["cam"]
    snap_arr = [rc04[i] for i in range(1, len(rc04)) if not rc04[i].get("cut") and (rc04[i - 1]["fov"] - rc04[i]["fov"]) >= 8.0]
    assert snap_arr and snap_arr[0]["ease"] == "expoOut", rc04
    # look_up_spot (01) hangs stationary via holdBefore (f == dur); stomp_tree_drop (02) & anvil_bonk_drop (05) sync fall dur == toss to exact impact frame, arc=0
    it01 = ak_obj["shots"]["01"]["raw"]["items"][0]
    assert it01.get("holdBefore") is True and it01["f"] == 84, it01
    it02 = ak_obj["shots"]["02"]["raw"]["items"][0]
    it05 = ak_obj["shots"]["05"]["raw"]["items"][0]
    shk05 = ak_obj["shots"]["05"]["raw"]["shake"][0]
    assert it02["dur"] == it02["toss"] and it02["arc"] == 0.0 and it02["f"] + it02["dur"] == 58
    assert it02.get("holdBefore") is True, f"expected stomp_tree_drop apple visible before f_fall: {it02}"
    items_src2 = (ROOT / "src" / "minecraft" / "Items.tsx").read_text(encoding="utf-8")
    types_src = (ROOT / "src" / "minecraft" / "types.ts").read_text(encoding="utf-8")
    assert "holdBefore?: boolean;" in types_src
    assert "if (!s.holdBefore) return null;" in items_src2
    assert "s.holdBefore && f < s.f" in items_src2
    assert "sp.until != null" in t_html and "if (sp.holdBefore)" in t_html and "(sp.holdBefore || sp.toss || sp.dur) && f < f0" in t_html and "sp.dur ?? sp.toss ?? 12" in t_html
    assert it05["dur"] == it05["toss"] and it05["arc"] == 0.0 and it05["f"] + it05["dur"] == shk05["f"]
    # pickup_and_eat (03) actually emits eat_crumbs bursts
    assert any(b.get("cause") == "eat_crumbs" for b in ak_obj["shots"]["03"]["raw"].get("bursts") or [])
    # chase_sprint (06) whip completes inside <=9f with expoOut arrival easing (zero 42f drag!)
    rc06 = ak_obj["shots"]["06"]["raw"]["cam"]
    whip_segs = [(rc06[i - 1]["f"], rc06[i]["f"], rc06[i]["ease"]) for i in range(1, len(rc06)) if not rc06[i].get("cut") and rc06[i]["ease"] == "expoOut"]
    assert whip_segs and whip_segs[0][1] - whip_segs[0][0] <= 9, rc06
    # payoff_share (07) fadeBlack ends strictly at dur-1
    assert ak_obj["shots"]["07"]["raw"]["fadeBlack"][-1][0] == 89
    assert len(snd_obj["sfx"]) >= 8 and snd_obj.get("silent") is True

    _sim_bad2 = ROOT / "projects" / "_tmp-test-sim-v16-bad"
    try:
        shutil.rmtree(_sim_bad2, ignore_errors=True)
        (_sim_bad2 / "anim").mkdir(parents=True)
        (_sim_bad2 / "sets").mkdir(parents=True)
        (_sim_bad2 / "anim" / "project.json").write_text(json.dumps({
            "slug": "_tmp-test-sim-v16-bad", "topic": "simulation", "frameworkVersion": 4,
            "width": 1920, "height": 1080,
            "direction": {"continuous": True, "maxCuts": 16, "shader": "server-shaders", "cameraStyle": "simulation", "captions": {"style": "none"}},
        }))
        bad_shots = {
            f"{i:02d}": {
                "set": "s",
                "cam": {"subject": "v001", "shot": "wide", "azimuth": 0, "azimuthTo": 20, "ease": "cubicOut"},
                "figs": {"v001": {"at": [0, 0, 0], "facing": 0}},
                "acts": {"v001": [{"kind": "talk" if i == 1 else "shrug", "f": 2, "len": 16}]},
                "raw": {
                    "memeFaces": [{"who": "v001", "face": "wrinkle_shock", "f": 0}],
                    **({"cam": [{"f": 0, "pos": [0, 1.5, 4], "look": [0, 1, 0], "fov": 48, "ease": "linear"}, {"f": 40, "pos": [2.2, 1.5, 4], "look": [0, 1, 0], "fov": 48, "ease": "cubicOut"}]} if i >= 5 else {}),
                },
            }
            for i in range(1, 9)
        }
        (_sim_bad2 / "anim" / "shots.json").write_text(json.dumps({
            "fps": 30, "shots": [{"id": f"{i:02d}", "a": (i - 1) * 90, "b": i * 90 - 1, "trans": "cut", "cam": "wide", "cues": []} for i in range(1, 9)]
        }))
        (_sim_bad2 / "anim" / "autokey.json").write_text(json.dumps({
            "topic": "simulation", "frameworkVersion": 4, "cast": sc.TOPIC_CONFIGS["simulation"]["cast"], "shots": bad_shots
        }))
        (_sim_bad2 / "sound.json").write_text(json.dumps({
            "film": "_tmp-test-sim-v16-bad", "silent": True,
            "music": {"track": "assets/music/up_happy.m4a", "gain": -13, "sections": [{"from": "01", "mood": "playful", "gain": 0}]},
            "beds": [], "sfx": [{"at": round(0.5 + k * 1.5, 2), "sfx": "pop"} for k in range(16)],
        }))
        (_sim_bad2 / "narration.md").write_text("# silent\n")
        r_bad = subprocess.run([sys.executable, str(ROOT / "scripts" / "preflight.py"), "_tmp-test-sim-v16-bad", "--strict"], capture_output=True, text=True)
        out_bad = r_bad.stdout + r_bad.stderr
        assert r_bad.returncode != 0
        for code in ("SIM_DIALOGUE_ACT_FORBIDDEN", "SIM_SLOW_PAN_SPAM", "SIM_FACE_SWAP_NO_ACTION", "SIM_LOW_PROP_CAUSALITY"):
            assert code in out_bad, f"missing {code} in:\n{out_bad}"
    finally:
        shutil.rmtree(_sim_bad2, ignore_errors=True)
    _report("v16_simkit_apple_tree_outline_and_gates", True)

    # 4. BeatKit auto show-it FX + non-pan sub_shots + wide/closeup anti-repeat + cam_bake
    bk_dir = tmp / "v16-bk-fx"
    film = bk.BeatFilm(
        title="Auto FX Check",
        topic="in-this-town",
        premise="Everyone sleeps while one kid digs past smoke and blinks awake.",
        cost_act="The hero stays awake by the lantern while neighbors sleep.",
        payoff="Everyone wakes up together at sunrise and smiles.",
        cast={"hero": "itt_hero", "pal": "itt_girl"},
        scenes={"sq": bk.SceneSpec("organic_village", sky="day"), "pr": bk.SceneSpec("town_porch", sky="night")},
        beats=[
            bk.Beat("In this town, everyone only sleeps once the smoke fades.", "sq", bk.walk("hero", dst="right", src="left"), actors=["hero", "pal"]),
            bk.Beat("So I shut my eyes and blinked hard under the roof.", "sq", bk.react("hero", "worried"), actors=["hero"]),
            bk.Beat("Then I dug in the yard to stop the gray ash smoke.", "pr", bk.react("hero", "point"), actors=["hero"]),
            bk.Beat("The water hit, and the smoke stopped at once.", "pr", bk.cheer(["hero", "pal"]), actors=["hero", "pal"]),
        ],
    )
    errs_bk, _ = bk.compile_film(film, bk_dir, register=False, run_builders=True)
    assert not errs_bk, errs_bk
    ak_bk = json.loads((bk_dir / "anim" / "autokey.json").read_text(encoding="utf-8"))
    s01_bk, s02_bk, s03_bk, s04_bk = ak_bk["shots"]["01"], ak_bk["shots"]["02"], ak_bk["shots"]["03"], ak_bk["shots"]["04"]
    assert any("Z" in str(m.get("text", "")).upper() for m in s01_bk["raw"].get("worldMarks") or []), s01_bk["raw"]
    assert not any(b.get("cause") == "smoke" for b in s01_bk["raw"].get("bursts") or []), s01_bk["raw"]
    assert s02_bk["raw"].get("eyelids"), s02_bk["raw"]
    causes03 = {b.get("cause") for b in s03_bk["raw"].get("bursts") or []}
    assert "smoke" in causes03 and "dig_dirt" in causes03, causes03
    assert not any(b.get("cause") == "smoke" for b in s04_bk["raw"].get("bursts") or []), s04_bk["raw"]
    assert all(s["raw"].get("cam") for s in ak_bk["shots"].values()), "expected baked raw.cam on every BeatKit shot"
    assert bk._pick_preset(6, bk.Beat("Line.", "sq", bk.react("hero", "wave"), shot=None), ["wide"]) not in ("wide", "establishing", "macro_wide")
    assert bk._pick_preset(7, bk.Beat("Line.", "sq", bk.react("hero", "wave"), shot=None), ["face_closeup"]) not in ("closeup", "face_closeup", "reaction_closeup", "prop_closeup")
    # _avoid_walk_phasing clears intermediate waypoints, multiple collinear bystanders, and blocked_xz sub-segments
    import importlib.util as _ilu
    _ba_spec = _ilu.spec_from_file_location("_tmp_ba_check", bk_dir / "anim" / "build_autokey.py")
    assert _ba_spec and _ba_spec.loader
    _ba_mod = _ilu.module_from_spec(_ba_spec)
    _ba_spec.loader.exec_module(_ba_mod)
    _seg_min = lambda pts, ox, oz: min(
        math.hypot(
            ox - (pts[i][0] + max(0.0, min(1.0, ((ox - pts[i][0]) * (pts[i + 1][0] - pts[i][0]) + (oz - pts[i][2]) * (pts[i + 1][2] - pts[i][2])) / max(1e-8, (pts[i + 1][0] - pts[i][0]) ** 2 + (pts[i + 1][2] - pts[i][2]) ** 2))) * (pts[i + 1][0] - pts[i][0])),
            oz - (pts[i][2] + max(0.0, min(1.0, ((ox - pts[i][0]) * (pts[i + 1][0] - pts[i][0]) + (oz - pts[i][2]) * (pts[i + 1][2] - pts[i][2])) / max(1e-8, (pts[i + 1][0] - pts[i][0]) ** 2 + (pts[i + 1][2] - pts[i][2]) ** 2))) * (pts[i + 1][2] - pts[i][2])),
        )
        for i in range(len(pts) - 1)
    )
    import math
    _figs_mid = {
        "walker": {"walk": {"via": [[1.0, 0.0, 4.8], [-1.8, 0.0, 4.8], [1.0, 0.0, 4.8]], "start": 0, "speed": 0.06}},
        "hero": {"at": [-1.8, 0.0, 4.8]},
    }
    _ba_mod._avoid_walk_phasing(_figs_mid, "walker", {}, set())
    assert _seg_min(_figs_mid["walker"]["walk"]["via"], -1.8, 4.8) >= 0.9, _figs_mid["walker"]["walk"]["via"]
    _figs_multi = {
        "z1": {"walk": {"via": [[-15.5, 0.0, 4.2], [3.6, 0.0, 4.8]], "start": 0, "speed": 0.06}},
        "farmer": {"at": [-14.0, 0.0, 4.2]},
        "z2": {"at": [-0.4, 0.0, 4.8]},
        "hero": {"at": [1.0, 0.0, 4.8]},
    }
    _blk = {(-3, 2), (-2, 2), (-1, 2)}
    _ba_mod._avoid_walk_phasing(_figs_multi, "z1", {}, _blk)
    _v_m = _figs_multi["z1"]["walk"]["via"]
    for _ox, _oz in ((-14.0, 4.2), (-0.4, 4.8), (1.0, 4.8)):
        assert _seg_min(_v_m, _ox, _oz) >= 0.9, (f"phased past {(_ox, _oz)}", _v_m)
    for _i in range(len(_v_m) - 1):
        assert _ba_mod._ray_clear_xz(_v_m[_i], _v_m[_i + 1], _blk), (f"clipped block on seg {_i}", _v_m)
    # Pass 1 doorway-wall safety (never shift mid waypoint across a solid wall)
    _blk_door = {(-1, 1), (-2, 1), (1, 1), (2, 1)}
    _figs_door = {"w": {"walk": {"via": [[-3.0, 0.0, 0.0], [0.0, 0.0, 0.0], [3.0, 0.0, 0.0]], "start": 0, "speed": 0.06}}, "b": {"at": [0.0, 0.0, 0.0]}}
    _ba_mod._avoid_walk_phasing(_figs_door, "w", {}, _blk_door)
    _v_d = _figs_door["w"]["walk"]["via"]
    assert _seg_min(_v_d, 0.0, 0.0) >= 0.9, _v_d
    assert all(_ba_mod._ray_clear_xz(_v_d[_i], _v_d[_i + 1], _blk_door) for _i in range(len(_v_d) - 1)), _v_d
    # Pass 1 surrounded mid-waypoint (original next leg already blocked; must still clear bystander without adding wall hits)
    _blk_surr = {(0, 1), (0, -1), (1, 0)}
    _figs_surr = {"w": {"walk": {"via": [[-3.0, 0.0, 0.0], [0.0, 0.0, 0.0], [3.0, 0.0, 0.0]], "start": 0, "speed": 0.06}}, "b": {"at": [0.0, 0.0, 0.0]}}
    _ba_mod._avoid_walk_phasing(_figs_surr, "w", {}, _blk_surr)
    _v_s = _figs_surr["w"]["walk"]["via"]
    assert _seg_min(_v_s, 0.0, 0.0) >= 0.9, _v_s
    assert all(_ba_mod._ray_clear_xz(_v_s[_i], _v_s[_i + 1], _blk_surr) for _i in range(len(_v_s) - 1)), _v_s
    # Pass 2 3-block alley squeeze (z in {-1, 0, 1}, walls at z=-2 and z=2)
    _blk_alley = {(x, -2) for x in range(-6, 7)} | {(x, 2) for x in range(-6, 7)}
    _figs_alley = {"w": {"walk": {"via": [[-5.0, 0.0, 0.5], [5.0, 0.0, 0.5]], "start": 0, "speed": 0.06}}, "b": {"at": [0.0, 0.0, 0.5]}}
    _ba_mod._avoid_walk_phasing(_figs_alley, "w", {}, _blk_alley)
    _v_a = _figs_alley["w"]["walk"]["via"]
    assert _seg_min(_v_a, 0.0, 0.5) >= 0.70, _v_a
    assert all(_ba_mod._ray_clear_xz(_v_a[_i], _v_a[_i + 1], _blk_alley) for _i in range(len(_v_a) - 1)), _v_a
    _report("v16_beatkit_auto_fx_and_cam_bake", True)


def fixture_v17_reference_locks_and_video_metrics_gate(tmp: Path) -> None:
    import reference_gate as rg
    import video_metrics_gate as vmg
    import beatkit as bk
    import safecraft as sc

    # 1. video_metrics_gate topic floors pass all real reference hits & reject dark/washed/frozen slop
    assert vmg.evaluate_metrics({"luma": 80.62, "sat": 16.81, "motion": 6.08}, "simulation") == []
    assert vmg.evaluate_metrics({"luma": 117.5, "sat": 35.3, "motion": 9.90}, "in-this-town") == []
    assert vmg.evaluate_metrics({"luma": 123.1, "sat": 34.7, "motion": 4.24}, "server-lore") == []
    assert vmg.evaluate_metrics({"luma": 108.4, "sat": 28.1, "motion": 5.48}, "explainer") == []
    bad_sim = vmg.evaluate_metrics({"luma": 42.0, "sat": 6.0, "motion": 1.9}, "simulation")
    assert len(bad_sim) == 3 and any("LUMA" in e for e in bad_sim) and any("SAT" in e for e in bad_sim) and any("MOTION" in e for e in bad_sim), bad_sim
    wf_txt = (ROOT / ".github" / "workflows" / "render-chunked-tts.yml").read_text(encoding="utf-8")
    assert "scripts/reference_gate.py" in wf_txt and "scripts/video_metrics_gate.py" in wf_txt
    _report("v17_video_metrics_gate_floors_and_ci_wiring", True)

    # 2. reference_gate catches all simulation baseline regressions (monotony, missing HUD, 1 sky, timer spam, gaps, low props)
    pdir = tmp / "sim-locks-bad"
    (pdir / "anim").mkdir(parents=True, exist_ok=True)
    (pdir / "sets").mkdir(parents=True, exist_ok=True)
    (pdir / "sets" / "sq.voxel.json").write_text(json.dumps({"sky": {"preset": "day"}, "ops": []}), encoding="utf-8")
    (pdir / "narration.md").write_text("# silent\n", encoding="utf-8")
    (pdir / "PLAN.md").write_text(
        "# Plan\n## 1. Story Snapshot\n- Premise: test\n"
        "## 2. Reference Study Ledger\n"
        "- `the-player-who-sold-everything-for-a-zombie`: Read `MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`; 7-step verb plan.\n"
        "- `creeper-parents`: Read `ANALYSIS.md` (`100.4s`, median shot `2.03s`, longest sampled still `0.3s`).\n"
        "## 3. 6-Point Baseline Scorecard\n1. a: 1\n2. b: 1\n3. c: 1\n4. d: 1\n5. e: 1\n6. f: 1\n"
        "## 4. 7-Step Key-Verb Action Plan\n- Stomp -> fall -> eat -> peek\n"
        "## 5. Burst Allowlist\n- none\n",
        encoding="utf-8",
    )
    (pdir / "anim" / "project.json").write_text(json.dumps({
        "slug": "sim-locks-bad", "topic": "simulation", "frameworkVersion": 4, "width": 1920, "height": 1080,
    }), encoding="utf-8")
    shots_map = {}
    shots_rows = []
    for i in range(1, 13):
        sid = f"{i:02d}"
        shots_map[sid] = {
            "set": "sq",
            "cam": {"subject": "v001", "shot": "wide" if i % 2 else "medium"},
            "figs": {"v001": {"at": [0, 0, 3], "facing": 0}},
            "acts": {"v001": [{"kind": "stomp", "f": 4, "len": 12}]},
            "raw": {"dur": 60, "memeFaces": [sc.meme_face("v001", "derp_bandaid", 0, 30)]},
        }
        shots_rows.append({"id": sid, "a": (i - 1) * 60, "b": i * 60 - 1, "trans": "cut", "cam": "wide", "cues": []})
    (pdir / "anim" / "autokey.json").write_text(json.dumps({
        "topic": "simulation", "frameworkVersion": 4, "cast": sc.TOPIC_CONFIGS["simulation"]["cast"], "shots": shots_map,
    }), encoding="utf-8")
    (pdir / "anim" / "shots.json").write_text(json.dumps({"fps": 30, "shots": shots_rows}), encoding="utf-8")
    # 12 identical SFX spaced identically every 1.5s -> triggers MONOTONY + GAP (>3.5s tail to 24s) + TIMER_SPAM!
    (pdir / "sound.json").write_text(json.dumps({
        "film": "sim-locks-bad", "silent": True,
        "music": {"track": "assets/music/up_happy.m4a", "gain": -13, "sections": [{"from": "01", "mood": "playful", "gain": 0}]},
        "beds": [],
        "sfx": [{"at": round(0.5 + k * 1.5, 2), "sfx": "pop"} for k in range(12)],
    }), encoding="utf-8")
    fails, _ = rg.check_reference_compliance(pdir, strict_flag=True)
    joined = "\n".join(fails)
    for code in (
        "SIM_MEME_FACE_MONOTONY",
        "SIM_MISSING_HUD_STORYTELLING",
        "SIM_MISSING_LIGHT_ARC",
        "SIM_NO_CHEKHOV_PROP_VARIETY",
        "SIM_SFX_MONOTONY",
        "SIM_SFX_GAP_TOO_WIDE",
        "SIM_SFX_TIMER_SPAM",
    ):
        assert code in joined, f"missing {code} in {fails}"
    _report("v17_reference_gate_simulation_locks", True)

    # 3. beatkit validate_film warns LOW_LOCOMOTION_MIX on 12 mostly static react/talk beats
    film = bk.BeatFilm(
        title="Static Test",
        topic="in-this-town",
        premise="A town where everyone stares.",
        cost_act="He drops one bread.",
        payoff="They smile back.",
        cast={"hero": "itt_hero", "dad": "villager_farmer"},
        scenes={"sq": bk.SceneSpec("organic_village", sky="day")},
        setup_payoff=[("01", "12"), ("02", "11")],
        beats=[
            bk.Beat(say="In this town, nobody ever walks past the square!", scene="sq", action={"do": "react", "who": "hero", "pose": "shrug"})
            for _ in range(12)
        ],
    )
    _, warns = bk.validate_film(film)
    assert any("LOW_LOCOMOTION_MIX" in w for w in warns), warns
    _report("v17_beatkit_low_locomotion_warning", True)


def fixture_v18_living_cam_3q_gimmick_and_upsidedown(tmp: Path) -> None:
    """Lock v18 gates: living camera, expr/lookUp/prop density, 3Q gimmick, clone/escalation, and upsideDown."""
    import reference_gate as rg

    # 1. Narrative short with frozen raw.cam, cloned poses, low expr, lookUp spam, and low interactive props
    nar = tmp / "v18-flat-nar"
    (nar / "anim").mkdir(parents=True, exist_ok=True)
    nar_shots = {}
    nar_sjson = []
    for i in range(1, 17):
        sid = f"{i:02d}"
        nar_sjson.append({"id": sid, "a": (i - 1) * 60, "b": i * 60 - 1, "words": ["hi"] * 8})
        nar_shots[sid] = {
            "set": "sq" if i <= 8 else "pr",
            "cam": {"shot": "wide" if i % 2 else "medium", "subject": "hero"},
            "figs": {"hero": {"at": [0, 0, 0], "facing": 0}},
            "acts": {"hero": [{"kind": "lookUp", "f": 4, "len": 20}, {"kind": "lookUp", "f": 28, "len": 20}]},
            "raw": {
                "cam": [
                    {"f": 0, "pos": [0.0, 2.0, 6.0], "look": [0.0, 1.2, 0.0], "fov": 48.0},
                    {"f": 59, "pos": [0.0, 2.0, 6.0], "look": [0.0, 1.2, 0.0], "fov": 48.0},
                ]
            },
        }
    (nar / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town"}), encoding="utf-8")
    (nar / "anim" / "shots.json").write_text(json.dumps({"shots": nar_sjson}), encoding="utf-8")
    (nar / "anim" / "autokey.json").write_text(json.dumps({
        "frameworkVersion": 4, "topic": "in-this-town",
        "cast": {"hero": {"mob": "player", "h": 1.8}, "dad": {"mob": "villager", "h": 1.95, "upsideDown": True}},
        "shots": nar_shots,
    }), encoding="utf-8")
    (nar / "narration.md").write_text(
        "```narration\n" + "\n".join(f"[{i:02d}] In this town a strange rule flipped every roof upside down!" for i in range(1, 17)) + "\n```\n",
        encoding="utf-8",
    )
    (nar / "PLAN.md").write_text("# Plan\n\n## 1. Story Snapshot\nTest.\n", encoding="utf-8")
    fails_n, _ = rg.check_reference_compliance(nar, strict_flag=True)
    jn = "\n".join(fails_n)
    for code in ("BAKED_CAM_FROZEN", "BAKED_CAM_REPETITIVE", "EXPR_DENSITY_LOW", "LOOKUP_SPAM", "LOW_INTERACTIVE_PROPS"):
        assert code in jn, f"missing {code} in {fails_n}"

    # 2. Simulation missing 3Q gimmick, cloning Orchard starter, and flat back half
    sim = tmp / "v18-flat-sim"
    (sim / "anim").mkdir(parents=True, exist_ok=True)
    sim_shots = {}
    sim_sjson = []
    for i in range(1, 17):
        sid = f"{i:02d}"
        sim_sjson.append({"id": sid, "a": (i - 1) * 86, "b": i * 86 - 1})
        sim_shots[sid] = {
            "set": "orch" if i <= 8 else "yard",
            "cam": {"shot": "wide", "subject": "v1"},
            "figs": {"v1": {"at": [0, 0, 0], "facing": 0}},
            "acts": {"v1": [{"kind": "walk", "f": 4, "len": 20}]},
            "raw": {
                "dur": 86,
                "cam": [
                    {"f": 0, "pos": [0.0, 2.0, 6.0], "look": [0.0, 1.2, 0.0], "fov": 48.0},
                    {"f": 85, "pos": [0.0, 2.0, 6.0], "look": [0.0, 1.2, 0.0], "fov": 48.0},
                ],
            },
        }
    (sim / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "simulation"}), encoding="utf-8")
    (sim / "anim" / "shots.json").write_text(json.dumps({"shots": sim_sjson}), encoding="utf-8")
    (sim / "anim" / "autokey.json").write_text(json.dumps({
        "frameworkVersion": 4, "topic": "simulation",
        "cast": {"v1": {"mob": "villager", "h": 1.95}},
        "shots": sim_shots,
    }), encoding="utf-8")
    (sim / "PLAN.md").write_text(
        "# Plan\n\n## 1. Story Snapshot\nORCHARD CHAOS — #001 stomps the tree and an apple falls.\n",
        encoding="utf-8",
    )
    fails_s, _ = rg.check_reference_compliance(sim, strict_flag=True)
    js = "\n".join(fails_s)
    for code in ("SIM_TEMPLATE_CLONE", "SIM_MISSING_3Q_GIMMICK", "SIM_NO_BACKHALF_ESCALATION"):
        assert code in js, f"missing {code} in {fails_s}"

    # 3. Verify upsideDown trait propagates in autokey.py + tester.html + Actors.tsx
    for rel, needle in (
        ("src/minecraft/Actors.tsx", "upsideDown"),
        ("src/minecraft/types.ts", "upsideDown"),
        ("scripts/mcshort/autokey.py", "upsideDown"),
        ("tools/tester/tester.html", "upsideDown"),
        ("scripts/preflight.py", "upsideDown"),
    ):
        txt = (ROOT / rel).read_text(encoding="utf-8")
        assert needle in txt, f"{rel} missing {needle}"

    # 4. Verify BeatKit empty-list expr splice & tense mood fallback never emit invalid Python or happy-in-rain
    bk_txt = (ROOT / "scripts" / "beatkit.py").read_text(encoding="utf-8")
    assert "_ex_sep" in bk_txt and "_card_mood" in bk_txt, "beatkit expr splice/mood fix missing"
    _report("v18_living_cam_3q_gimmick_and_upsidedown", True)


def fixture_v19_no_cut_worlds_planet_sphere_and_tester_audio(tmp: Path) -> None:
    """Lock v19: anti-cut-world gates, spherical planet helper, greedy RLE build_voxel, and Tester BGM/SFX."""
    import reference_gate as rg
    import safecraft as sc
    import tester as ts

    # 1. Greedy RLE build_voxel preserves 100% identical voxels while compressing massively
    st_rle = sc.Stage(sky="day")
    st_rle.set_ground(x0=-20, x1=20, z0=-20, z1=20, path_z=None)
    st_rle.add_planet_sphere(0, 24, -10, radius=8, clouds=True, crack_arc=True, seed=7)
    vd_rle = st_rle.build_voxel("rle-test")
    expanded = {}
    for op in vd_rle["ops"]:
        if op["op"] == "block":
            expanded[tuple(op["at"])] = op["block"]
        else:
            a, b = op["from"], op["to"]
            for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1):
                for z in range(min(a[2], b[2]), max(a[2], b[2]) + 1):
                    for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1):
                        expanded[(x, y, z)] = op["block"]
    assert expanded == st_rle.grid, "RLE build_voxel changed voxel contents!"
    assert len(vd_rle["ops"]) < len(st_rle.grid) * 0.65, f"RLE compression too weak: {len(vd_rle['ops'])} vs {len(st_rle.grid)}"
    assert any(k in vd_rle["palette"] for k in ("blue_concrete", "lapis_block", "cyan_concrete")), "planet missing ocean blocks"
    assert any(k in vd_rle["palette"] for k in ("green_wool", "green_concrete", "lime_concrete")), "planet missing continent blocks"
    assert "white_wool" in vd_rle["palette"] or "snow_block" in vd_rle["palette"], "planet missing polar/cloud blocks"

    # 2. Cut-off diorama slab triggers WORLD_TOO_SMALL, BACKDROP_DISABLED_CUT_WORLD, and WORLD_EDGE_VOID
    cw = tmp / "v19-cut-world"
    (cw / "anim").mkdir(parents=True, exist_ok=True)
    (cw / "sets").mkdir(parents=True, exist_ok=True)
    st_small = sc.Stage(sky="day", fog_near=50, fog_far=180)
    st_small.set_ground(x0=-8, x1=8, z0=-8, z1=8, path_z=None)
    st_small.add_tree_ring(x0=-6, x1=6, z_back=-6, z_front=6, spacing=6)
    (cw / "sets" / "tiny-yard.voxel.json").write_text(json.dumps(st_small.build_voxel("tiny-yard")), encoding="utf-8")
    (cw / "sets" / "tiny-yard.backdrop.json").write_text(json.dumps({"off": True, "radius": 20}), encoding="utf-8")
    shots_cw = {}
    sj_cw = []
    for i in range(1, 13):
        sid = f"{i:02d}"
        sj_cw.append({"id": sid, "a": (i - 1) * 55, "b": i * 55 - 1})
        shots_cw[sid] = {
            "set": "tiny-yard",
            "cam": {"shot": "wide", "subject": "hero"},
            "figs": {"hero": {"at": [0, 0, 0], "facing": 0}},
            "acts": {"hero": [{"kind": "walk", "f": 4, "len": 25}, {"kind": "expr", "f": 2, "expr": "shock"}]},
            "raw": {"cam": [{"f": 0, "pos": [0.0, 2.2, 10.0], "look": [0.0, 0.2, -12.0], "fov": 62.0}]},
        }
    (cw / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town"}), encoding="utf-8")
    (cw / "anim" / "shots.json").write_text(json.dumps({"shots": sj_cw}), encoding="utf-8")
    (cw / "anim" / "autokey.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town", "cast": {"hero": {"mob": "player", "h": 1.8}}, "shots": shots_cw}), encoding="utf-8")
    (cw / "narration.md").write_text("```narration\n" + "\n".join(f"[{i:02d}] A test line?" for i in range(1, 13)) + "\n```\n", encoding="utf-8")
    (cw / "PLAN.md").write_text("# Plan\n", encoding="utf-8")
    fails_cw, _ = rg.check_reference_compliance(cw, strict_flag=True)
    jcw = "\n".join(fails_cw)
    for code in ("WORLD_TOO_SMALL", "BACKDROP_DISABLED_CUT_WORLD", "WORLD_EDGE_VOID"):
        assert code in jcw, f"missing {code} in {fails_cw}"

    # 3. Default Stage.set_ground & set_builders now exceed 40x40 & write radius=220 backdrop
    st_def = sc.Stage(sky="day")
    st_def.set_ground()
    xs = [p[0] for p in st_def.grid]
    zs = [p[2] for p in st_def.grid]
    assert (max(xs) - min(xs) + 1) >= 60 and (max(zs) - min(zs) + 1) >= 60, "default set_ground still too narrow!"
    bd_dir = tmp / "bd-out"
    sc.Stage.write_variant(bd_dir, "bd-check", st_def.build_voxel("bd-check"))
    bd_json = json.loads((bd_dir / "bd-check.backdrop.json").read_text(encoding="utf-8"))
    assert bd_json.get("radius", 0) >= 220, bd_json

    # 4. Tester audio embedding picks up real assets/sfx/*.mp3 + music track & master keeps 0 base64
    aud = ts.collect_embed_audio(None, [["sound.json", json.dumps({
        "music": {"track": "assets/music/in_this_town_sad.m4a", "gain": -14, "loop": False, "sections": []},
        "sfx": [{"shot": "01", "at": 0.1, "sfx": "vine_boom", "gain": -6}],
    })]])
    assert aud.get("music", {}).get("dataUrl", "").startswith("data:audio/"), "missing embedded BGM dataUrl"
    assert aud.get("sfx", {}).get("vine_boom", "").startswith("data:audio/"), "missing embedded SFX MP3 dataUrl"
    tester_txt = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    assert "data:image/" not in tester_txt and "data:audio/" not in tester_txt, "master tester.html polluted with base64!"
    assert "const _snd =" in tester_txt and "bdGroup.userData.isBackdrop = true" in tester_txt
    _report("v19_no_cut_worlds_planet_sphere_and_tester_audio", True)


def fixture_v20_common_sense_script_and_safecraft_guard(tmp: Path) -> None:
    """Lock v20: scripts/common_sense.py rules + safecraft.py inline rear-cam/prop-ID/write guards + captions Y."""
    import common_sense as cs
    import safecraft as sc

    # 1. Dedicated common_sense.py catches floating house, frozen 'sank closer', missing crash/baby/cry, rear cam, prop ID, tragic CTA, kneel warn
    p = tmp / "v20-cs-bad"
    (p / "anim").mkdir(parents=True, exist_ok=True)
    (p / "sets").mkdir(parents=True, exist_ok=True)
    st = sc.Stage(sky="day", fog_near=50, fog_far=180)
    st.set_ground(x0=-40, x1=40, z0=-40, z1=40, path_z=None)
    # Floating detached house in midair!
    st.fill(-2, 10, -2, 2, 13, 2, "oak_planks")
    (p / "sets" / "sky-bad.voxel.json").write_text(json.dumps(st.build_voxel("sky-bad")), encoding="utf-8")
    (p / "sets" / "sky-bad.backdrop.json").write_text(json.dumps({"radius": 220}), encoding="utf-8")
    shots = {}
    for i in range(1, 13):
        sid = f"{i:02d}"
        shots[sid] = {
            "set": "sky-bad",
            "cam": {"shot": "wide", "subject": "hero"},
            "figs": {"hero": {"at": [0, 0, 0], "facing": 180}},
            "acts": {"hero": [{"kind": "moonwalk" if i == 1 else "walk", "f": 4, "len": 20}]},
            "raw": {
                "dur": 60,
                "held": {"hero": [{"item": "prop-01-lantern", "f": 0}]} if i == 1 else {},
                "cam": [{"f": 0, "pos": [0.0, 2.0, 8.0], "look": [0.0, 1.2, 0.0], "fov": 52.0}],
            },
        }
    (p / "anim" / "project.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town"}), encoding="utf-8")
    (p / "anim" / "autokey.json").write_text(json.dumps({"frameworkVersion": 4, "topic": "in-this-town", "cast": {"hero": {"mob": "player", "h": 1.8}}, "shots": shots}), encoding="utf-8")
    nar_lines = [
        "[01] Hook line!",
        "[02] Before Dad died in a car crash when I was two.",
        "[03] Mom burst into tears.",
        "[04] The second Earth sank closer.",
        "[05] Still watching.", "[06] Still watching.", "[07] Still watching.", "[08] Still watching.",
        "[09] Still watching.", "[10] Still watching.", "[11] No more pain.",
        "[12] Subscribe for more!",
    ]
    (p / "narration.md").write_text("```narration\n" + "\n".join(nar_lines) + "\n```\n", encoding="utf-8")
    cf, cw = cs.check_common_sense(p, include_world_bounds=True, include_tester_warns=True)
    jf = "\n".join(cf)
    for code in (
        "FLOATING_STRUCTURE_DETACHED",
        "REAR_CAMERA_RAW",
        "PROP_ID_AS_ITEM",
        "NARRATION_CRASH_MISSING",
        "NARRATION_YOUNGER_SELF_MISSING",
        "NARRATION_CRY_MISSING_EXPR",
        "WORLD_MOTION_FROZEN",
        "DEAD_ENDING_CTA",
    ):
        assert code in jf, f"missing {code} in {cf}"
    assert any("UNSUPPORTED_TESTER_ACT" in w for w in cw), cw

    # 2. safecraft.ShotBuilder.add_shot() blocks REAR_CAMERA_RAW and PROP_ID_AS_ITEM directly!
    sb = sc.ShotBuilder("in-this-town", cast={"hero": {"mob": "player", "h": 1.8}})
    try:
        sb.add_shot(
            "01", set_name="sq", subject="hero", shot="wide",
            figs={"hero": {"at": [0, 0, 0], "facing": 180}},
            acts={"hero": [{"kind": "wave", "f": 4, "len": 20}]},
            raw={"cam": [{"f": 0, "pos": [0.0, 2.0, 8.0], "look": [0.0, 1.2, 0.0], "fov": 52.0}]},
        )
        raise AssertionError("safecraft.add_shot failed to block REAR_CAMERA_RAW")
    except ValueError as exc:
        assert "REAR_CAMERA_RAW" in str(exc), exc
    try:
        sb.add_shot(
            "01", set_name="sq", subject="hero", shot="wide",
            figs={"hero": {"at": [0, 0, 0], "facing": 0}},
            acts={"hero": [{"kind": "wave", "f": 4, "len": 20}]},
            raw={"held": {"hero": [{"item": "prop-01-lantern", "f": 0}]}},
        )
        raise AssertionError("safecraft.add_shot failed to block PROP_ID_AS_ITEM")
    except ValueError as exc:
        assert "PROP_ID_AS_ITEM" in str(exc), exc

    # 3. tester.html captions sit lower (`top: 74%`, NOT face-blocking `56%`!)
    tester_txt = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    assert "top: 74%;" in tester_txt and "top: 56%;" not in tester_txt, "caption still blocking faces at 56%!"
    _report("v20_common_sense_script_and_safecraft_guard", True)


def fixture_v21_no_wide_spam_and_shot_variety(tmp: Path) -> None:
    """Verify WIDE_SHOT_SPAM, MONOTONE_SHOT_GRAMMAR, SHOT_TYPE_REPEAT_STREAK, EFFECTIVE_WIDE_LENS_SPAM, and SHOTS_JSON_WIDE_SPAM."""
    import reference_gate as rg
    p = tmp / "v21-wide-spam"
    (p / "anim").mkdir(parents=True, exist_ok=True)
    shots = {}
    sj_rows = []
    for i in range(1, 13):
        sid = f"{i:02d}"
        shots[sid] = {
            "set": "square",
            "cam": {"shot": "wide", "subject": "hero"},
            "figs": {"hero": {"at": [0.0, 0.0, 0.0], "facing": 0}},
            "acts": {"hero": [{"kind": "lookUp", "f": 2, "len": 20}, {"kind": "expr", "f": 2, "expr": "shock"}]},
            "raw": {
                "dur": 45,
                "cam": [
                    {"f": 0, "pos": [0.0, 2.0, 14.0], "look": [0.0, 1.5, 0.0], "fov": 66, "ease": "linear"},
                    {"f": 44, "pos": [0.0, 2.1, 12.0], "look": [0.0, 1.5, 0.0], "fov": 62, "ease": "cubicOut"},
                ],
            },
        }
        sj_rows.append({"id": sid, "a": (i - 1) * 45, "b": i * 45 - 1, "trans": "cut", "cam": "wide", "cues": []})
    (p / "anim" / "autokey.json").write_text(json.dumps({"cast": {"hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8}}, "shots": shots}), encoding="utf-8")
    (p / "anim" / "shots.json").write_text(json.dumps({"fps": 30, "shots": sj_rows}), encoding="utf-8")
    (p / "narration.md").write_text("```narration\n# clip 01-a\n" + "\n".join(f"[{i:02d}] Test line {i}." for i in range(1, 13)) + "\n```\n", encoding="utf-8")
    fails, _ = rg.check_reference_compliance(p, strict_flag=True, fw_ver=4)
    ft = "\n".join(fails)
    need = ("WIDE_SHOT_SPAM", "MONOTONE_SHOT_GRAMMAR", "SHOT_TYPE_REPEAT_STREAK", "EFFECTIVE_WIDE_LENS_SPAM", "SHOTS_JSON_WIDE_SPAM")
    missing = [k for k in need if k not in ft]
    _report("v21_no_wide_spam_and_shot_variety", not missing, f"missing={missing} fails={len(fails)}")


def fixture_v22_city_builders_and_crabwalk_ban(tmp: Path) -> None:
    """Verify Stage voxel city builders + ROBOTIC_CRABWALK_MOONWALK catches sideways/backward walking while facing camera."""
    import safecraft as sc
    import common_sense as cs
    st = sc.Stage(sky="day")
    st.add_city_street(0, 0, length=40, road_w=10, axis="z", bus_lane=True, crosswalks=True)
    st.add_city_park(0, -18, rx=10, rz=8)
    st.add_skyscraper(-16, -24, w=8, d=8, h=20)
    st.add_rowhouse(10, -10, w=6, d=6, h=10)
    st.add_modern_house(16, 4, w=8, d=7)
    st.add_city_car(-3, 2, kind="taxi", axis="z")
    vox = st.build_voxel("city-smoke")
    p = tmp / "v22-crabwalk"
    (p / "anim").mkdir(parents=True, exist_ok=True)
    (p / "sets").mkdir(parents=True, exist_ok=True)
    (p / "anim" / "autokey.json").write_text(json.dumps({
        "cast": {"hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8}},
        "shots": {"01": {
            "set": "city-smoke",
            "cam": {"shot": "medium", "subject": "hero"},
            "figs": {"hero": {"at": [-2.0, 0.0, 0.0], "facing": 0.0, "walk": {"via": [[-2.0, 0.0, 0.0], [2.0, 0.0, 0.0]], "start": 0, "speed": 0.08}}},
            "acts": {"hero": [{"kind": "expr", "f": 2, "expr": "neutral"}]},
            "raw": {"dur": 50},
        }},
    }), encoding="utf-8")
    fails, _ = cs.check_common_sense(p, include_world_bounds=False, include_tester_warns=False)
    ok = len(vox["ops"]) > 50 and any("ROBOTIC_CRABWALK_MOONWALK" in ln for ln in fails)
    _report("v22_city_builders_and_crabwalk_ban", ok, f"ops={len(vox['ops'])} fails={fails}")


def fixture_v23_planet_hook_overlap(tmp: Path) -> None:
    """Verify PLANET_HOOK_OVERLAP catches already-collided approaching Earth blockProps in Shot 01."""
    import common_sense as cs
    p = tmp / "v23-planet-overlap"
    (p / "anim").mkdir(parents=True, exist_ok=True)
    bp = lambda y0, y1: {"tags": ["earth", "planet"], "path": [{"f": 0, "at": [0, y0, -14]}, {"f": 59, "at": [0, y1, -14]}], "boxes": [{"size": [2, 2, 2], "off": [0, 8, 0]}]}
    (p / "anim" / "autokey.json").write_text(json.dumps({
        "cast": {"hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8}},
        "shots": {"01": {"set": "space", "cam": {"shot": "wide", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, -40], "hidden": True}}, "acts": {}, "raw": {"dur": 60, "blockProps": [bp(22, 15), bp(-6, 1)]}}},
    }), encoding="utf-8")
    fails, _ = cs.check_common_sense(p, include_world_bounds=False, include_tester_warns=False)
    _report("v23_planet_hook_overlap", any("PLANET_HOOK_OVERLAP" in ln for ln in fails), f"fails={fails}")


def fixture_v24_no_lazy_vanilla_standin_and_sunset_shader(tmp: Path) -> None:
    """Verify LAZY_VANILLA_ITEM_STANDIN catches iron_ingot/paper/clock stand-ins and allows custom_prop."""
    import common_sense as cs
    p = tmp / "v24-standin"
    (p / "anim").mkdir(parents=True, exist_ok=True)
    (p / "narration.md").write_text(
        "```narration\n# clip 01\n[01] He handed his spare keys to his brother.\n"
        "[02] She gave him a folded paper star.\n[03] On the table sat her stopped watch.\n```\n",
        encoding="utf-8",
    )
    (p / "anim" / "autokey.json").write_text(json.dumps({
        "cast": {"hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8}},
        "shots": {
            "01": {"set": "s", "cam": {"shot": "two_shot", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 0]}}, "acts": {}, "raw": {"dur": 40, "held": {"hero": [{"item": "iron_ingot", "f": 0}]}}},
            "02": {"set": "s", "cam": {"shot": "closeup", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 0]}}, "acts": {}, "raw": {"dur": 40, "held": {"hero": [{"item": "paper", "f": 0}]}}},
            "03": {"set": "s", "cam": {"shot": "closeup", "subject": "hero"}, "figs": {"hero": {"at": [0, 0, 0]}}, "acts": {}, "raw": {"dur": 40, "blockProps": [{"tags": ["custom_prop", "watch"], "path": [{"f": 0, "at": [0, 1, 0]}], "boxes": [{"size": [0.3, 0.3, 0.1], "tex": "block/iron_block"}]}]}},
        },
    }), encoding="utf-8")
    fails, _ = cs.check_common_sense(p, include_world_bounds=False, include_tester_warns=False)
    hit = next((ln for ln in fails if "LAZY_VANILLA_ITEM_STANDIN" in ln), "")
    ok = bool(hit) and "01:" in hit and "02:" in hit and "03:" not in hit
    vw = (ROOT / "src" / "minecraft" / "VoxelWorld.tsx").read_text(encoding="utf-8")
    ok = ok and ("server-shaders-sunset" in vw)
    _report("v24_no_lazy_vanilla_standin_and_sunset_shader", ok, f"hit={hit!r}")


def fixture_v25_anim_templates_16_faces_and_expr_bounce(tmp: Path) -> None:
    """Verify >=15 ANIM_TEMPLATES, 16 Minecraft pixel face expressions, head bounce wired, and no return-null stub."""
    import prefabs
    n_tpl = len(prefabs.ANIM_TEMPLATES)
    sample = prefabs.apply_anim("kneel_cry", f=12, length=30)
    expr_ts = (ROOT / "src" / "minecraft" / "mobs" / "expr.ts").read_text(encoding="utf-8")
    mob_tsx = (ROOT / "src" / "minecraft" / "mobs" / "Mob.tsx").read_text(encoding="utf-8")
    ok = (
        n_tpl >= 15
        and len(prefabs.MC_FACE_EXPRS) >= 16
        and any(a.get("kind") == "kneel" and a.get("f") == 12 for a in sample)
        and "new THREE.CanvasTexture(cv)" in expr_ts
        and "headG.scale.set(bounce[0], bounce[1], bounce[0])" in mob_tsx
    )
    _report("v25_anim_templates_16_faces_and_expr_bounce", ok, f"n_tpl={n_tpl} n_expr={len(prefabs.MC_FACE_EXPRS)}")


def fixture_v26_expr_rightside_up_and_hand_attach(tmp: Path) -> None:
    """Verify expr overlay uses rotation.x=PI (not rotation.y!), lazy skin sampling, and blockProps[].attach."""
    import director_contract as dc
    expr_ts = (ROOT / "src" / "minecraft" / "mobs" / "expr.ts").read_text(encoding="utf-8")
    tester_html = (ROOT / "tools" / "tester" / "tester.html").read_text(encoding="utf-8")
    errs = dc.validate_block_props({"blockProps": [{
        "path": [{"f": 0, "at": [0, 1, 0]}],
        "boxes": [{"size": [0.2, 0.2, 0.1], "tex": "block/iron_block"}],
        "attach": [{"who": "hero", "f0": 0, "f1": 30}],
    }]})
    ok = (
        "mesh.rotation.x = Math.PI" in expr_ts
        and "mesh.rotation.y = Math.PI" not in expr_ts
        and "ov.rotation.x = Math.PI" in tester_html
        and "ov.userData.loaded" in tester_html
        and "itemAnchor" in tester_html
        and errs == []
    )
    _report("v26_expr_rightside_up_and_hand_attach", ok, f"errs={errs}")


def main() -> int:
    print("director contract regression suite\n")
    tmp = Path(tempfile.mkdtemp(prefix="direction-"))
    try:
        run = [
            fixture_good_film, fixture_ventriloquist, fixture_believe_me_bro,
            fixture_wallpaper_beat, fixture_snap_motion, fixture_missing_word,
            fixture_sidelook, fixture_doc_hook, fixture_lore_and_shots_gap,
            fixture_law2_and_possessive_mine, fixture_law12_deadpan_emotion,
            fixture_zone_camping, fixture_ai_slop_and_vanished,
            fixture_storytime_rules, fixture_statue_expr_and_anatomy,
            fixture_weak_model_traps,
        ]
        for fn in run:
            try:
                fn(tmp)
            except Exception:
                _report(fn.__name__, False, traceback.format_exc())
        for fn in (fixture_auto_talk, fixture_at_word_on_body, fixture_human_speech):
            try:
                fn()
            except Exception:
                _report(fn.__name__, False, traceback.format_exc())
        for fn in (fixture_prefabs_and_storytime_order, fixture_v3_logic_motion_retention, fixture_v3_lantern_locks, fixture_custom_prop_contract):
            try:
                fn(tmp)
            except Exception:
                _report(fn.__name__, False, traceback.format_exc())
        for fn in (fixture_v3_narration_event_locks, fixture_smoke_ship_gates, fixture_hook_overzoom,
                   fixture_qwen_critic_no_yesman, fixture_qwen_batched_all_sheets, fixture_fast_worker_and_limits,
                   fixture_worker_first_framework, fixture_beatkit_and_gate_text_clip,
                   fixture_gary_upgrades_and_anti_monotony,
                   fixture_amnesia_proof_worker_and_ratelimit,
                   fixture_second_inspect_fixes,
                   fixture_round3_fixes,
                   fixture_round4_review_fixes,
                   fixture_framework_anti_mismatch_upgrades,
                   fixture_round3_setup_payoff_and_pickup,
                   fixture_reference_gate_remaster,
                   fixture_remaster_v5_anti_slop_and_tester,
                   fixture_v6_review_regressions,
                   fixture_v7_engine_and_calibration_fixes,
                   fixture_v8_review_fixes,
                   fixture_v9_skeleton_well_slop_regressions,
                   fixture_v10_prior_attempt_bypasses_closed,
                   fixture_saboteur_audit_fixes,
                   fixture_last_pass_saboteur_fixes,
                   fixture_v11_continuous_motion_and_front_angles,
                   fixture_v12_hand_head_accessories_and_fullscreen,
                   fixture_v13_shader_nametags_skin_phasing_and_look_cam,
                   fixture_v14_anti_blandness_and_zombie_lighting,
                   fixture_v15_hy41_fixes_and_simulation_topic,
                   fixture_v16_upright_faces_no_slow_pan_simkit_and_beatkit,
                   fixture_v17_reference_locks_and_video_metrics_gate,
                   fixture_v18_living_cam_3q_gimmick_and_upsidedown,
                   fixture_v19_no_cut_worlds_planet_sphere_and_tester_audio,
                   fixture_v20_common_sense_script_and_safecraft_guard,
                   fixture_v21_no_wide_spam_and_shot_variety,
                   fixture_v22_city_builders_and_crabwalk_ban,
                   fixture_v23_planet_hook_overlap,
                   fixture_v24_no_lazy_vanilla_standin_and_sunset_shader,
                   fixture_v25_anim_templates_16_faces_and_expr_bounce,
                   fixture_v26_expr_rightside_up_and_hand_attach):
            try:
                fn(tmp)
            except Exception:
                _report(fn.__name__, False, traceback.format_exc())
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{PASS} passed, {FAIL} failed")
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
