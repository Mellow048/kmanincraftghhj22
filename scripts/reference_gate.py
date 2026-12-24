#!/usr/bin/env python3
"""
reference_gate.py — Executable Reference-Study & Anti-Slop Quality Gate.

Why this exists: 200k-context and sub-30/40 AA models skip passive markdown rules in
`topics/in-this-town/reference/` and produce boring, single-zone reskin, Level-0 shorts
with unfilled PLAN.md placeholders and fake box-prop mobs. This module turns the
6-reference baseline (`docs/REFERENCE_BASELINE_CARD.md`) into deterministic checks called
by `preflight.py`, `ship_check.py`, and `ci_gate.py`.

Pure Python stdlib — safe for laptop-idle checks and GitHub Actions.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "topics" / "in-this-town" / "reference"
CARD_REL = "docs/REFERENCE_BASELINE_CARD.md"
HANDBOOK_REL = "topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md"

# Lighting/state suffixes stripped when checking whether sets are truly distinct base zones.
_ZONE_SUFFIX_RE = re.compile(
    r"-(?:day|night|dawn|dusk|sunset|sunrise|morning|evening|noon|midnight|"
    r"storm|rain|snow|lit|dark|dim|dead|alive|open|closed|cured|party|sleep|"
    r"feast|empty|full|broken|fixed|burnt|warm|cold|winter|summer|home|after)$",
    re.I,
)

# Template placeholders from old & new templates/PLAN_TEMPLATE.md that must NEVER remain.
_PLACEHOLDER_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\(concrete character\b", re.I), "One-line premise"),
    (re.compile(r"\(what a 9-year-old\b", re.I), "Frame-0 hook"),
    (re.compile(r"\(what the hero risks\b", re.I), "Costly causal act"),
    (re.compile(r"\(who sees it\b", re.I), "Witness"),
    (re.compile(r"Early plant\s*->\s*ending payoff", re.I), "Setup -> Payoff"),
    (re.compile(r"\(unique skins;\s*>=2 scenes", re.I), "Cast & scenes"),
    (re.compile(r"\(only real rigs from", re.I), "Cast & scenes"),
    (re.compile(r"<folder-[12]>", re.I), "Reference Study Ledger"),
    (re.compile(r"\(name 2\+ folders\b", re.I), "Reference Study Ledger"),
    (re.compile(r"\(second real folder\b", re.I), "Reference Study Ledger"),
    (re.compile(r"\(score 0/1\)", re.I), "6-Point Baseline Scorecard"),
    (re.compile(r"\(verb\s*->\s*prev state\b", re.I), "7-Step Key-Verb Action Plan"),
]

# Mobs NOT present in src/minecraft/mobs/models.ts (BUILT_MOBS).
# Excludes items/blocks/fx that DO exist (sniffer egg, shulker box, happy ghast).
_UNBUILT_MOBS: dict[str, str] = {
    "snow golem": "snow_golem",
    "ender dragon": "ender_dragon",
    "wither": "wither",
    "elder guardian": "elder_guardian",
    "warden": "warden",
    "phantom": "phantom",
    "breeze": "breeze",
    "camel": "camel",
    "frog": "frog",
    "axolotl": "axolotl",
    "allay": "allay",
    "armadillo": "armadillo",
}

# Built-in rigs from src/minecraft/mobs/models.ts (for helpful FIX hints).
BUILT_MOBS_HINT = (
    "cow, pig, sheep, horse, creeper, zombie, skeleton, villager, player, witch, chicken, "
    "pillager, vindicator, evoker, ravager, vex, zombified_piglin, piglin, piglin_brute, "
    "zombie_villager, iron_golem, cat, bat, wolf, wandering_trader, trader_llama"
)

_UNSTAGEABLE_PROP_RE = re.compile(
    r"\b(?:quilted(?:\s+\w+)?\s+suit|wool\s+suit|sewed\s+(?:him|her|them|it)\s+a|"
    r"measuring\s+tape|knit(?:ted)?\s+sweater)\b",
    re.I,
)

_LEVEL_ZERO_PROSE_RE = re.compile(
    r"\b(?:books?\s+(?:were|was|started)\s+screaming|"
    r"had\s+opinions|"
    r"stirred\s+me\s+back|"
    r"poured\s+himself\s+in|"
    r"arms?\s+got\s+thin|"
    r"head\s+sank|"
    r"coal\s+eyes\s+blinked)\b",
    re.I,
)

_TELL_DONT_SHOW_RE = re.compile(
    r"\b(?:nobody\s+thanks\s+(?:him|her|me|them)|"
    r"everyone\s+says?\s+thank\s+you|"
    r"whole\s+town\s+hugs?\s+(?:him|her|them)\s+back|"
    r"everyone\s+cheered|"
    r"he\s+even\s+smiled|"
    r"she\s+even\s+smiled)\b",
    re.I,
)

_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "onto", "over", "under",
    "then", "than", "but", "not", "are", "was", "were", "has", "have", "had", "her", "his",
    "him", "she", "they", "them", "their", "our", "you", "your", "its", "will", "would",
    "can", "could", "all", "one", "two", "more", "out", "off", "own",
}


def available_reference_folders(ref_dir: Path | None = None) -> set[str]:
    """Return actual reference bundle directories present under topics/in-this-town/reference/."""
    d = ref_dir or REF_DIR
    if not d.is_dir():
        return set()
    return {p.name for p in d.iterdir() if p.is_dir() and not p.name.startswith(".")}


def base_zone_name(set_name: str) -> str:
    """Strip lighting/weather/time suffixes so `square-day` and `square-night` collapse to `square`."""
    cur = str(set_name or "").strip().lower()
    for _ in range(3):
        nxt = _ZONE_SUFFIX_RE.sub("", cur)
        if nxt == cur or not nxt:
            break
        cur = nxt
    return cur


def _substantive_words(text: str) -> list[str]:
    return [
        w for w in re.findall(r"[A-Za-z0-9_'-]+", text)
        if len(w) >= 3 and w.lower() not in _STOPWORDS
    ]


def _extract_section(md: str, heading_re: re.Pattern[str]) -> str:
    """Extract markdown section body from matching `## ...` line until next `## ` heading."""
    lines = md.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if heading_re.match(ln.strip()):
            start = i + 1
            break
    if start is None:
        return ""
    body: list[str] = []
    for ln in lines[start:]:
        if re.match(r"^##\s+", ln.strip()):
            break
        body.append(ln)
    return "\n".join(body).strip()


def _parse_narration_cues(nar_path: Path) -> list[tuple[str, str]]:
    if not nar_path.is_file():
        return []
    out: list[tuple[str, str]] = []
    for ln in nar_path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^\s*\[(\d{1,3}[a-z]?)\]\s+(.+?)\s*$", ln, re.I)
        if m:
            out.append((m.group(1), m.group(2).strip()))
    return out


def _read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def check_reference_compliance(
    proj: Path,
    *,
    strict_flag: bool = False,
    fw_ver: int | None = None,
    cues: dict[str, str] | None = None,
    ak: dict | None = None,
    ref_dir: Path | None = None,
) -> tuple[list[str], list[str]]:
    """Validate reference study, PLAN.md completeness, base zones, mob/prop stageability, and bursts.

    Returns (fails, warns) with project-prefixed lines and actionable 1-line `FIX:` tips.
    """
    slug = proj.name
    fails: list[str] = []
    warns: list[str] = []
    rdir = ref_dir or REF_DIR
    real_refs = available_reference_folders(rdir)

    if ak is None:
        ak = _read_json(proj / "anim" / "autokey.json")
    pj = _read_json(proj / "anim" / "project.json")
    if fw_ver is None:
        fw_ver = max(int(pj.get("frameworkVersion") or 1), int(ak.get("frameworkVersion") or 1))
    is_v4 = bool(fw_ver >= 4)

    def fail(msg: str) -> None:
        fails.append(f"[{slug}] FAIL: {msg}")

    def warn(msg: str) -> None:
        warns.append(f"[{slug}] WARN: {msg}")

    def hard_v4(msg: str) -> None:
        (fail if is_v4 else warn)(msg)

    def hard_v4_or_strict(msg: str) -> None:
        (fail if (is_v4 or strict_flag) else warn)(msg)

    shots = ak.get("shots") if isinstance(ak.get("shots"), dict) else {}
    cast = ak.get("cast") if isinstance(ak.get("cast"), dict) else {}
    cast_mobs = {str(v.get("mob") or "").lower() for v in cast.values() if isinstance(v, dict)}
    cue_items: list[tuple[str, str]] = (
        list(cues.items()) if cues is not None else _parse_narration_cues(proj / "narration.md")
    )
    full_nar = " ".join(t for _, t in cue_items)

    # ------------------------------------------------------------------ 1. PLAN.md + Reference Study
    plan_p = proj / "PLAN.md"
    plan_txt = plan_p.read_text(encoding="utf-8", errors="replace") if plan_p.is_file() else ""

    if not plan_p.is_file():
        if is_v4:
            fail(
                "PLAN_MISSING: projects/" + slug + "/PLAN.md is required (frameworkVersion >= 4). "
                f"FIX: copy templates/PLAN_TEMPLATE.md, read {CARD_REL}, and fill Story Snapshot + Reference Study Ledger."
            )
        elif fw_ver >= 3 and len(shots) >= 12:
            warn(
                "PLAN_MISSING: no projects/" + slug + "/PLAN.md found. "
                f"FIX: copy templates/PLAN_TEMPLATE.md and cite >=2 folders from topics/in-this-town/reference/."
            )
    else:
        # 1a. Unfilled template placeholders (catch projects like the-witchs-worst-apprentice!)
        found_ph: list[str] = []
        for pat, section in _PLACEHOLDER_PATTERNS:
            if pat.search(plan_txt) and section not in found_ph:
                found_ph.append(section)
        if found_ph:
            hard_v4_or_strict(
                f"PLAN_UNFILLED_PLACEHOLDER: PLAN.md still contains unfilled template placeholder(s) in {found_ph}. "
                f"FIX: read {CARD_REL} and replace every (...) placeholder with concrete details for this short."
            )

        # 1b. Reference Study Ledger (must cite >=2 real existing folders in topics/in-this-town/reference/)
        ref_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?reference\s+study\b", re.I))
        if not ref_sec:
            hard_v4(
                "REFERENCE_STUDY_MISSING: PLAN.md lacks a `## 2. Reference Study Ledger` section citing "
                "`topics/in-this-town/reference/`! "
                f"FIX: read {CARD_REL} + at least 2 real folders ({sorted(real_refs)[:3]}...) and record exact craft lessons borrowed."
            )
        else:
            # Check for hallucinated/ghost folder paths cited in the ledger
            cited_paths = re.findall(r"topics/in-this-town/reference/([a-z0-9][a-z0-9-]*)", ref_sec, re.I)
            ghost_refs = sorted({c for c in cited_paths if c.lower() not in {r.lower() for r in real_refs}})
            if ghost_refs:
                hard_v4_or_strict(
                    f"REFERENCE_FOLDER_INVALID: PLAN.md cites non-existent reference folder(s) {ghost_refs}! "
                    f"FIX: cite only real folders on disk: {sorted(real_refs)}."
                )

            matched_real: dict[str, str] = {}
            for ln in ref_sec.splitlines():
                if "<folder-" in ln.lower():
                    continue
                for rf in real_refs:
                    if re.search(rf"(?<![a-z0-9-]){re.escape(rf)}(?![a-z0-9-])", ln, re.I):
                        matched_real[rf] = ln
            if len(matched_real) < 2:
                hard_v4(
                    f"REFERENCE_STUDY_THIN: PLAN.md cites only {len(matched_real)} real reference folder(s) "
                    f"({sorted(matched_real)}) — need >= 2 from {sorted(real_refs)}! "
                    f"FIX: study at least 2 folders (e.g. `the-player-who-sold-everything-for-a-zombie` + `creeper-parents`) and list concrete lessons."
                )
            else:
                thin = []
                for rf, ln in sorted(matched_real.items()):
                    cleaned = re.sub(r"topics/in-this-town/reference/[^\s`:)]+", " ", ln, flags=re.I)
                    cleaned = cleaned.replace(rf, " ")
                    if len(_substantive_words(cleaned)) < 5:
                        thin.append(rf)
                if thin:
                    hard_v4(
                        f"REFERENCE_STUDY_THIN: ledger line(s) for {thin} lack concrete craft lessons (<5 substantive words). "
                        f"FIX: write the exact hook, pacing, prop, camera, or payoff lesson borrowed from each reference."
                    )

        # 1c. 6-Point Baseline Scorecard (>= 5/6 for fw >= 4)
        score_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?6-?point\s+baseline\s+scorecard\b", re.I))
        if is_v4 and not score_sec:
            fail(
                "SCORECARD_MISSING: PLAN.md lacks `## 3. 6-Point Baseline Scorecard`. "
                f"FIX: copy §3 from templates/PLAN_TEMPLATE.md and score each item 0 or 1 (>=5/6 required)."
            )
        elif score_sec and "(score 0/1)" not in score_sec.lower():
            ones = len(re.findall(r"(?::|\s)\s*(?:1\s*/\s*1|\b1\b)(?:\s|$|\))", score_sec))
            ratio_m = re.search(r"\b([0-6])\s*/\s*6\b", score_sec)
            if ratio_m and int(ratio_m.group(1)) < 5:
                hard_v4(
                    f"BASELINE_SCORECARD_LOW: PLAN.md scorecard is {ratio_m.group(1)}/6 (< 5/6 floor)! "
                    f"FIX: rewrite the premise/hook/ending yourself to hit >=5/6 per {CARD_REL}."
                )
            elif is_v4 and not ratio_m and ones < 5:
                fail(
                    f"BASELINE_SCORECARD_LOW: PLAN.md 6-point scorecard shows only {ones}/6 passing items (< 5/6 floor). "
                    f"FIX: strengthen weak beats until >=5/6 score 1/1 (or write explicit `N/6` total)."
                )

        # 1d. 7-Step Key-Verb Action Plan (fw >= 4)
        if is_v4:
            verb_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?7-?step\b", re.I))
            if not verb_sec or len(_substantive_words(verb_sec)) < 10:
                fail(
                    "ACTION_PLAN_MISSING: PLAN.md lacks a filled `## 4. 7-Step Key-Verb Action Plan`! "
                    f"FIX: decompose key verbs (prev state -> stimulus -> anticipation -> motion -> contact -> consequence -> persistent state). See {HANDBOOK_REL} §4."
                )

    # ------------------------------------------------------------------ 2. Single Base-Zone Reskin Gate
    # Closes the loophole where `square-day`, `square-night`, `square-dawn` count as "3 sets"!
    used_sets: list[str] = []
    for sp in shots.values():
        if isinstance(sp, dict) and sp.get("set"):
            used_sets.append(str(sp["set"]))
    if not used_sets:
        sets_dir = proj / "sets"
        if sets_dir.is_dir():
            used_sets = [p.stem.replace(".voxel", "") for p in sorted(sets_dir.glob("*.voxel.json"))]
    unique_sets = sorted(set(used_sets))
    base_zones = sorted({base_zone_name(s) for s in unique_sets if base_zone_name(s)})
    allow_single_zone = bool(
        re.search(r"single[_ -]zone[_ -]ok", plan_txt, re.I)
        or any("single_zone_ok" in ((sp.get("raw") or {}).get("tags") or []) for sp in shots.values() if isinstance(sp, dict))
    )
    if len(shots) >= 12 and len(base_zones) < 2 and not allow_single_zone:
        hard_v4_or_strict(
            f"SINGLE_BASE_ZONE: {len(shots)} shots camp in only 1 base zone {base_zones} "
            f"(sets={unique_sets}; `-day/-night/-dawn` reskins do NOT count as new locations!). "
            f"FIX: add a distinct 2nd zone (interior, cave, alley, well, tower, forest, market) and switch locations ~every 8s. Ref: {CARD_REL} §2 #4."
        )

    # ------------------------------------------------------------------ 3. Fake Box-Prop Mobs & Missing Rigs
    if re.search(r"\bstaged\s+box[- ]?prop\b|\bno\s+[a-z][a-z -]{1,24}\s+actor\b", plan_txt, re.I):
        hard_v4_or_strict(
            "BOX_PROP_FAKE_MOB: PLAN.md admits faking a character as a raw `blockProps` box instead of a real rigged mob! "
            f"FIX: pick a real engine mob ({BUILT_MOBS_HINT}) or implement a real model in src/minecraft/mobs/models.ts. Ref: {CARD_REL} §2 #2."
        )
    nar_low = full_nar.lower()
    # Strip known built items/fx that share words with unbuilt mobs
    nar_scrub = re.sub(r"\bsniffer\s+eggs?\b|\bshulker\s+box(?:es)?\b|\bhappy\s+ghasts?\b", " ", nar_low)
    for phrase, mob_id in _UNBUILT_MOBS.items():
        if re.search(rf"\b{re.escape(phrase)}s?\b", nar_scrub) and mob_id not in cast_mobs:
            # Avoid false-positive if only in a passing simile? Treat repeated/subject use as FAIL.
            cnt = len(re.findall(rf"\b{re.escape(phrase)}s?\b", nar_scrub))
            if cnt >= 1:
                hard_v4_or_strict(
                    f"UNBUILT_HERO_MOB: narration names '{phrase}' (x{cnt}), which has NO mob rig in src/minecraft/mobs/models.ts! "
                    f"FIX: cast a real rigged mob ({BUILT_MOBS_HINT}) instead of faking '{phrase}' with box props. Ref: {CARD_REL} §2 #2."
                )

    # ------------------------------------------------------------------ 4. Unstageable Custom Props & Anatomy
    for cid, ctxt in cue_items:
        m_prop = _UNSTAGEABLE_PROP_RE.search(ctxt)
        if m_prop:
            hard_v4_or_strict(
                f"UNSTAGEABLE_PROP [{cid}]: '{m_prop.group(0)}' has no wearable/prop model in the engine — pixels will mismatch narration! "
                f"FIX: rewrite around stageable vanilla props/blocks (wool block, armor, flower, apple, potion, bow, bone, lantern, chest). Ref: {HANDBOOK_REL} §5–6."
            )
        m_l0 = _LEVEL_ZERO_PROSE_RE.search(ctxt)
        if m_l0:
            hard_v4_or_strict(
                f"LEVEL_ZERO_PROSE [{cid}]: '{m_l0.group(0)}' cannot be acted faithfully on screen (Level-0 mismatch!). "
                f"FIX: replace surreal/unstageable prose with a concrete physical action a 9-year-old can draw muted. Ref: {HANDBOOK_REL} §3–4."
            )
        m_tell = _TELL_DONT_SHOW_RE.search(ctxt)
        if m_tell:
            warn(
                f"TELL_DONT_SHOW [{cid}]: '{m_tell.group(0)}' asserts emotion/approval instead of showing it! "
                f"FIX: show the concrete physical behavior (turns away, lowers shoulders, hands bread, walks closer). Ref: {HANDBOOK_REL} §2.3."
            )

    # Creeper has NO arms in vanilla Minecraft (Creeper Parents literally jokes about it!)
    if "creeper" in cast_mobs:
        prev_was_creeper = False
        for cid, ctxt in cue_items:
            low = ctxt.lower()
            mentions_creeper = bool(re.search(r"\bcreepers?\b", low))
            if (mentions_creeper or prev_was_creeper) and re.search(
                r"\barms\s+out\s+to\b|\blong\s+arms\b|\bwrapped\s+his\s+arms\b|\bhugged\b.*\barms\b|\bhis\s+arms\b",
                low,
            ):
                hard_v4_or_strict(
                    f"ANATOMY_HALLUCINATION [{cid}]: creepers have NO arms in vanilla Minecraft ('{ctxt[:70]}')! "
                    f"FIX: use vanilla creeper body language (walks closer, leans chest, hisses, flashes white, hops). Ref: topics/in-this-town/reference/creeper-parents/."
                )
            prev_was_creeper = mentions_creeper

    # ------------------------------------------------------------------ 5. Burst Allowlist Hygiene
    total_bursts = 0
    untagged_heavy: list[str] = []
    for sid, sp in sorted(shots.items()):
        if not isinstance(sp, dict):
            continue
        raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
        bursts = raw.get("bursts") or []
        if not isinstance(bursts, list):
            continue
        total_bursts += len(bursts)
        if len(bursts) >= 3:
            has_cause = all(
                isinstance(b, dict) and (b.get("cause") or b.get("tag") or b.get("consequence"))
                for b in bursts
            )
            if not has_cause:
                untagged_heavy.append(f"{sid}({len(bursts)})")
    if total_bursts > 10 or untagged_heavy:
        hard_v4(
            f"BURST_SPAM: {total_bursts} total raw.bursts (heavy untagged shots: {untagged_heavy or 'none'}). "
            f"FIX: delete random decorative bursts — keep only bursts caused by a visible impact/payoff (and log them in PLAN.md §5). Ref: {HANDBOOK_REL} §1 #8."
        )

    return fails, warns


def format_reference_banner(slug: str) -> str:
    """Short Step-0 banner printed by new_short.py and beatkit.py new."""
    return (
        f"STEP 0 — STUDY REFERENCES FIRST (enforced by scripts/reference_gate.py!):\n"
        f"  * Read {CARD_REL} (45s)\n"
        f"  * Open >= 2 folders in topics/in-this-town/reference/ (incl. MAKING_A_VIDEO_THAT_IS_NOT_BORING.md)\n"
        f"  * Fill projects/{slug}/PLAN.md §§1-5 BEFORE editing story.py / narration.md\n"
        f"  * >= 2 distinct base zones required (`square-day/-night/-dawn` = 1 zone!); real engine mobs only!"
    )


if __name__ == "__main__":
    import sys

    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    strict = "--strict" in sys.argv[1:]
    if not args:
        raise SystemExit("Usage: python3 scripts/reference_gate.py <slug> [--strict]")
    proj_path = ROOT / "projects" / args[0]
    if not proj_path.is_dir():
        raise SystemExit(f"Unknown project: {proj_path}")
    f_out, w_out = check_reference_compliance(proj_path, strict_flag=strict)
    for w in w_out:
        print(w)
    for f in f_out:
        print(f, file=sys.stderr)
    print(f"reference_gate: {proj_path.name}: {len(f_out)} FAIL, {len(w_out)} WARN")
    raise SystemExit(1 if f_out else 0)
