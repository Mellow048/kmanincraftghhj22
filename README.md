# kmanincraftghhj22 — Universal Agent Map

Minecraft-native vertical Shorts (`1080x1920`, 30 fps) framework combining real Java-textured voxel sets, Remotion Three Fiber (`N8AO` + bloom + channel shaders), continuous `cam_director.py` camera choreography, Edge-TTS + PocketSphinx forced alignment, procedural `sound.py` mixes, crisp 2D pixel captions, and chunked GitHub Actions rendering.

> **DO NOT brute-force read all 50+ `.md` files or full 1,400–3,100-line manuals upfront.** Follow the **4-Step Reading Order** below, then open ONLY the exact row matching your task or symptom.
>
> *(Using `<200k` / small models? Switch to companion repo **`kmanincraftghhj22-SafeSmall`** with compact maps + line indexes.)*

---

## 1. Mandatory 4-Step Reading Order (Lean Context, Zero Missed Rules)

0. **[docs/retention/DIRECTOR-CONTRACT.md](docs/retention/DIRECTOR-CONTRACT.md)** — **the 12 laws agents keep breaking, each one now machine-checked**, the one-pass workflow, and the gate message reference. Read this before anything else; `npm run test:direction` proves the laws are still enforced.
1. **[AGENTS.md](AGENTS.md)** — Core pipeline + ALL non-negotiable engine, narration-sync, anti-scene-reuse, cast persistence, golem/mob crouch ban, and audio contracts.
2. **ONE Topic Guide** — Open ONLY your project's channel playbook (`topics/in-this-town/README.md`, `topics/explainer/README.md`, `topics/server-lore/README.md`, or `topics/story-time/README.md`).
3. **[Universal Story Director MAP](docs/story-director/UNIVERSAL_STORY_DIRECTOR_MAP.md)** + **[HOW-TO-WRITE-A-SCRIPT.md](docs/retention/HOW-TO-WRITE-A-SCRIPT.md)** + **[WHOLESOME-STORY-CRAFT.md](docs/retention/WHOLESOME-STORY-CRAFT.md)** — Progressive specialists (`story-craft`, `hook-craft`, `script-writing`, `human-writing`, `storyboarding`, `sound-design`, `art-direction`, `color-design`, `packaging`) adapted for Kmanincraft + `# clip ... wait 1.3` pauses & exact line index in [`STORYTELLING-MAP.md`](docs/retention/STORYTELLING-MAP.md).
4. **[docs/retention/CAMERA-MAP.md](docs/retention/CAMERA-MAP.md)** — Shot Cards, `"it depends on the scene"` framing & `9:16` eyelines + exact line index into [`CAMERA-TECHNIQUES.md`](docs/retention/CAMERA-TECHNIQUES.md).

---

## 2. Universal Symptom & Task Router (Jump Only Where Needed)

| What you are doing / Symptom you need to fix | Open ONLY this file / section |
|---|---|
| **First run / CLI workflow / Patch-and-Glue CI** | [AGENTS.md](AGENTS.md) & [ENGINE.md](ENGINE.md) |
| **Story arc / AI-slop voice / Weak hook / Shot-intent planning** | [UNIVERSAL_STORY_DIRECTOR_MAP.md](docs/story-director/UNIVERSAL_STORY_DIRECTOR_MAP.md) -> exact specialist `SKILL.md` |
| **Narration & video mismatch / "Just narrating, not showing" / Dead statues / Mouths not moving / Snaps instead of motion** | [DIRECTOR-CONTRACT.md](docs/retention/DIRECTOR-CONTRACT.md) (the 12 laws + exact gate messages), then [STORYTELLING-MAP.md](docs/retention/STORYTELLING-MAP.md) & [STORYTELLING.md §2–6](docs/retention/STORYTELLING.md#L45-L412) |
| **Stuck in 1 plaza/corner (`SCENE_REUSE`, >2–3 uses) / Disappearing cast (`CAST_POP`)** | [AGENTS.md §2](AGENTS.md#L16-L31) & [`in-this-town-nobody-can-touch-me/`](topics/in-this-town/reference/nobody-can-touch-me/README.md) |
| **Iron Golem or Villager crouching awkwardly** | Never use `crouch` on non-players (`AGENTS.md §2`); use `reach` / `headDrop` / `present` |
| **In This Town deepening/sad beat lacks emotional music** | [topics/in-this-town/README.md](topics/in-this-town/README.md) (`assets/music/in_this_town_sad.m4a`, `"loop": false`) |
| **9:16 Side-look spam / Rigid camera presets / Framing** | [docs/retention/CAMERA-MAP.md](docs/retention/CAMERA-MAP.md) -> cited lines in [CAMERA-TECHNIQUES.md](docs/retention/CAMERA-TECHNIQUES.md) |
| **Channel DNA: `in-this-town` (fast `<8s` conflict, `itt_girl`, sad bridge)** | [topics/in-this-town/README.md](topics/in-this-town/README.md), [OWNER.md](topics/in-this-town/OWNER.md), [SCRIPT.md](topics/in-this-town/SCRIPT.md), [templates/in_this_town_template.py](templates/in_this_town_template.py) |
| **Channel DNA: `explainer` (visual proof + `tradeGui`/`craftGrid`/`hud`)** | [topics/explainer/README.md](topics/explainer/README.md), [SCRIPT.md](topics/explainer/SCRIPT.md), [REFERENCE-STUDY.md](topics/explainer/REFERENCE-STUDY.md), [templates/explainer_template.py](templates/explainer_template.py) |
| **Channel DNA: `server-lore` (`chatHud`, `crouch` on players, `waves`, `up_happy`/`up_sad`)** | [topics/server-lore/README.md](topics/server-lore/README.md), [SCRIPT.md](topics/server-lore/SCRIPT.md), [REFERENCE-SCRIPTS.md](topics/server-lore/REFERENCE-SCRIPTS.md), [templates/server_lore_template.py](templates/server_lore_template.py) |
| **Channel DNA: `story-time` (`9–15 min` `1920x1080`, online photos + `<=7s` fair-use clips + `DeskComputer`/voxel reenactment)** | [topics/story-time/README.md](topics/story-time/README.md), [RESEARCH-AND-MEDIA.md](topics/story-time/RESEARCH-AND-MEDIA.md), [SCRIPT.md](topics/story-time/SCRIPT.md), [SHOTS.md](topics/story-time/SHOTS.md), [templates/story_time_template.py](templates/story_time_template.py) |
| **Online fact/image/`<=7s` clip/skin fetching (`StoryTime`)** | `python3 scripts/fetch_media.py --help` & [RESEARCH-AND-MEDIA.md](topics/story-time/RESEARCH-AND-MEDIA.md) |
| **"Too stiff / robot acting / flat lighting / boring pacing"** | [docs/retention/STYLE.md](docs/retention/STYLE.md) & [STORYTELLING.md §3–4, §10](docs/retention/STORYTELLING.md#L144-L316) |
| **"Weak hook / <60% stayed to watch"** | [docs/retention/WHY-THE-3-HITS-BLEW-UP.md](docs/retention/WHY-THE-3-HITS-BLEW-UP.md) & [docs/retention/VIRAL-DIRECTION-MANUAL.md](docs/retention/VIRAL-DIRECTION-MANUAL.md) |
| **"Narrator says jargon over unrelated blocks"** | [docs/retention/NARRATION-RULES.md](docs/retention/NARRATION-RULES.md) |
| **"Camera clips walls / LOOK_UNDERGROUND / SEE FAIL / BACKWARD_ARM"** | [docs/retention/CAMERA-CHOREOGRAPHY.md](docs/retention/CAMERA-CHOREOGRAPHY.md), [scripts/mccheck/check/README.md](scripts/mccheck/check/README.md) |
| **Fast safe Python builders (`Stage`, `ShotBuilder`, `SAFE_BLOCKS`)** | [scripts/safecraft.py](scripts/safecraft.py) & `templates/` |
| **Valid `direction.json` FX, Minecraft UI overlays & Skins** | [skills/minecraft-story/ENGINE_API.md](skills/minecraft-story/ENGINE_API.md), [topics/CHARACTERS.md](topics/CHARACTERS.md), [scripts/mcshort/GOTCHAS.md](scripts/mcshort/GOTCHAS.md) |
| **TTS pacing / SFX sync / `sound.py` mixes** | [docs/retention/VOICE-AND-TTS.md](docs/retention/VOICE-AND-TTS.md) & `topics/<topic>/SOUND.md` |

---

## Quick Daily Commands

```bash
npm ci && python3 scripts/setup_assets.py   # bootstrap Java textures once
npm run new -- "Title" --topic explainer     # scaffold sets/build_sets.py & anim/build_autokey.py
npm run tts -- <slug> && npm run narration -- build <slug> --require-alignment
npm run sound -- build <slug>
npm run stage -- <CompId>                    # rebuilds stale .py, runs preflight.py & gate.py
npm run smoke -- <CompId>                    # renders 6-8 frame PNG sheet out/smoke/<slug>/sheet.png
npm run ship -- <CompId>                     # full pre-render verification + thumbnail check
```
