# START-HERE.md — One-Page Weak-Model Survival Guide (BeatKit v4)

> **Stop reading 21,000 lines of old docs.** If you are a sub-30/40 model or Arena agent building a Minecraft Short, **read ONLY this page + [docs/AUTONOMOUS-BASELINE-GUIDE.md](docs/AUTONOMOUS-BASELINE-GUIDE.md) + [docs/HIT-PLAYBOOK.md](docs/HIT-PLAYBOOK.md).**
>
> **Autonomous rule:** Do NOT stop to ask *"is this good?"* / *"good enough?"* — score yourself against the **4-reference baseline** (all 3 20k–24k hits with archived `source/` + *Flower* 71% stayed / 2.5k views). If Qwen returns **`CRITIC_OFFLINE` (exit 4, HTTP 502/503/504 outage)**, switch immediately to the **Offline Critic Self-Audit** in `docs/AUTONOMOUS-BASELINE-GUIDE.md §3C` instead of waiting forever!
>
> **Hard rule:** NEVER render MP4s, run TTS/mix, or run Chromium smoke locally — all heavy work runs in GitHub Actions (`render-chunked-tts.yml` / `qwen-critic.yml`). Arena agents work on `arena/<slug>-<tag>` branches with zero API keys/NIM calls.

---

## 1. The 3-Command Workflow (60–120 Lines Instead of 1,554!)

Do **NOT** hand-write 1,500 lines of raw 3D coordinates in `build_autokey.py`. Edit **ONE file: `projects/<slug>/story.py`**.

```bash
# 1. Scaffold a compact story.py
python3 scripts/beatkit.py new "In This Town, I Am The Only Snow Golem" --topic in-this-town

# 2. Edit projects/<slug>/story.py (fill premise, cost_act, payoff, cast, scenes, beats)
#    then validate & compile narration.md, sound.json, build_sets.py, build_autokey.py, review.md:
python3 scripts/beatkit.py build projects/<slug>/story.py

# 3. Verify static gates (MUST exit 0, 0 FAIL!):
python3 scripts/preflight.py <slug> --strict
python3 scripts/test_direction.py
```

`beatkit.py` **automatically guarantees**:
- Unique cast skins (`DUPLICATE_CAST_SKIN` impossible)
- Front-facing readable Shot `01` (never rear/over-shoulder/over-zoom)
- Zero 3-in-a-row camera preset repeats
- Auto `sub_shots` on long (`>11`-word) or montage lines so nothing freezes >3.8s
- Real `talk` acts, `actions=[pickup/handoff]`, `doors`, `chests`, `bells`, and `visible_*` props (NO fake `tags=["bread"]` sticks!)
- Hard compile error if `say` names a bread/dog/cat/door/chest/bell/flower/sword/pumpkin/creeper/enderman/zombie/golem that is **missing** from that beat!
- Automatic `in_this_town_sad.m4a` (`loop: false`) switch on `mood="sad"|"mercy"|"reveal"`
- Clean `review.md` draft honestly marked `DRAFT` (replace after inspecting CI smoke sheets!)

---

## 2. BeatKit Cheat Sheet (Copy-Paste Primitives)

```python
# Scenes (all have verified +Z camera lanes — never walls blocking the lens):
SceneSpec("organic_village", sky="day", mud_pen=False)  # curving village, well, cottages
SceneSpec("town_porch", sky="night")                    # hero porch, doors, bakery counter
SceneSpec("house_interior", sky="day")                  # bedroom + kitchen (no grass hills inside!)
SceneSpec("cavern_village", sky="night")                # underground cavern
SceneSpec("smp_spawn", sky="day")                       # SMP crossroads + clue cabin
SceneSpec("storytime_bedroom", sky="day")               # 16:9 creator desk room

# Actions (1 line = full animated choreography):
talk("hero", to="mom")                                  # front 3/4 dialogue + moving mouths
walk("hero", dst="center", src="left")                  # continuous A->B walk
run("hero", dst="right", src="left")                    # urgent run
react("hero", "wave"|"nod"|"shake"|"point"|"shrug"|"sit"|"kneel"|"happy"|"sad"|"worried"|"scared"|"happy_tears")
crowd_flee(["mom", "tiny"], "hero", at="hello")         # Creeper-runs-from-Cat stampede
pickup("hero", "bread", at="bread")                     # real animated pickup + held item
handoff("hero", "tiny", "bread", at="bread")            # real giver->receiver transfer
drop("hero", "lantern", at="dropped")                   # real toss/drop + landing
open_door("hero", kick=False)                           # real door swing (add kick=True for kick)
open_chest("hero", jump=False)                          # real chest lid (jump=True = safe leap)
ring_bell("hero", at="bell")                            # visible framed bell + rings
defend("golem", ["tiny"])                               # golem swing/defend (never crouches!)
stare("hero", "mom", expr="worried")                    # tense stand/look beat
reveal_up("hero", "mom")                                # Enderman-style head-up reveal
cheer(["hero", "mom", "tiny"])                          # joyful payoff group jump/wave
flashback_kid("other_kid", act="wave")                  # distinct skin (never hero!)
```

Beat extras: `props=["bread", "rose", "paper_bird", "bed", "chest", "vase", "letter", "basket", "key", "ring", "rope", "ladder", "mirror", "clock", "map"]`, `bubble="HELLO!"`, `sign="NO CATS"`, `mood="town"|"sad"|"mercy"|"reveal"|"tense"|"hope"`, `pause=0.25`, `silence=True` (for reveal holds >0.43s), `rain=True`.

---

## 3. Before You Compile — 3-Question Hit Check (From 20k+ Hits)

1. **Concrete Hook?** Line 1 names a visible Minecraft mob/body paradox — **NOT** *"expected names"*, *"burns for truth"*, or *"apology grows a flower"*.
2. **Muted Frame-0?** Could a 9-year-old draw Frame 0 with zero text and laugh/care?
3. **Earned Ending?** `premise`, `cost_act` (visible risk), `witness`, and `payoff` are all filled — no "YAY we sorted it out" ending!

---

## 4. What Else Was Fixed in `gate.py`

- **`TEXT_CLIP`:** Projects every `raw.texts` sign quad through the actual camera — crops like `EXPECTED -> CTED/TED` now **FAIL locally before CI/Qwen**!
- **`BELL_OFFSCREEN` / `DOOR_OFFSCREEN`:** Active ringing bells and swinging doors must actually be inside the camera frame!

*Need deep reference docs? Only jump to [docs/HIT-PLAYBOOK.md](docs/HIT-PLAYBOOK.md), [AGENTS.md](AGENTS.md), or [docs/retention/DIRECTOR-CONTRACT.md](docs/retention/DIRECTOR-CONTRACT.md) when debugging a specific gate.*
