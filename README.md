# kmanincraftghhj22

Minecraft-native vertical Shorts (`1080x1920`, 30 fps) framework combining real Java-textured voxel sets, Remotion Three Fiber (`N8AO` + bloom + channel shaders), Gaussian/eased continuous camera choreography, Edge-TTS + PocketSphinx forced alignment, procedural `sound.py` mixes, crisp 2D pixel captions, and chunked GitHub Actions rendering.

> **Do NOT read all docs at once.** Brute-forcing 50+ `.md` files causes context bloat and missed constraints. Follow the router below: start with **[AGENTS.md](AGENTS.md)** + ONE topic folder, then open ONLY the playbook matching your task or symptom.
>
> *(Running `<30` weak / small models? Use the streamlined companion fork **`kmanincraftghhj22-SafeSmall`** with 2,600-word total docs and high-level `safecraft.py` builders.)*

---

## Symptom & Task Router (Read Only What You Need)

| What you are doing / Symptom reported | Open ONLY this file(s) |
|---|---|
| **First run / end-to-end build commands** | [AGENTS.md](AGENTS.md) & [ENGINE.md](ENGINE.md) |
| **Planning Cinematography / Side-Look Spam / Framing** | [docs/retention/CAMERA-MAP.md](docs/retention/CAMERA-MAP.md) -> exact lookup index into [CAMERA-TECHNIQUES.md](docs/retention/CAMERA-TECHNIQUES.md) (**"It depends on the scene"** — avoid `9:16` solo off-screen side-looks; write Shot Cards BEFORE animating!) |
| **Writing / fixing `in-this-town`** (fast conflict `<8s`, isolated sets + wood wipe, `itt_girl`, `in_this_town_sad.m4a`) | [topics/in-this-town/README.md](topics/in-this-town/README.md), [SCRIPT.md](topics/in-this-town/SCRIPT.md), [SHOTS.md](topics/in-this-town/SHOTS.md), [templates/in_this_town_template.py](templates/in_this_town_template.py) |
| **Writing / fixing `explainer`** (bright daylight proof, concrete Minecraft visual analogies) | [topics/explainer/README.md](topics/explainer/README.md), [SCRIPT.md](topics/explainer/SCRIPT.md), [REFERENCE-STUDY.md](topics/explainer/REFERENCE-STUDY.md), [templates/explainer_template.py](templates/explainer_template.py) |
| **Writing / fixing `server-lore`** (`chatHud`, `waves` build, `up_happy`/`up_sad`, SMP comeback) | [topics/server-lore/README.md](topics/server-lore/README.md), [SCRIPT.md](topics/server-lore/SCRIPT.md), [REFERENCE-SCRIPTS.md](topics/server-lore/REFERENCE-SCRIPTS.md), [templates/server_lore_template.py](templates/server_lore_template.py) |
| **"Too stiff / robot acting / broken arms / flat posing"** | [docs/retention/STYLE.md](docs/retention/STYLE.md) & [skills/minecraft-story/CINEMATOGRAPHY.md](skills/minecraft-story/CINEMATOGRAPHY.md) |
| **"Weak hook / low retention / <60% stayed to watch"** | [docs/retention/WHY-THE-3-HITS-BLEW-UP.md](docs/retention/WHY-THE-3-HITS-BLEW-UP.md), [docs/retention/VIRAL-DIRECTION-MANUAL.md](docs/retention/VIRAL-DIRECTION-MANUAL.md) |
| **"Narrator says anatomy/jargon over plain redstone/blocks"** | [docs/retention/NARRATION-RULES.md](docs/retention/NARRATION-RULES.md) & [topics/explainer/SCRIPT.md](topics/explainer/SCRIPT.md) |
| **"Camera clips walls / teleports / LOOK_UNDERGROUND / SEE FAIL"** | [docs/retention/CAMERA-CHOREOGRAPHY.md](docs/retention/CAMERA-CHOREOGRAPHY.md), [docs/retention/CAMERA-BIBLE.md](docs/retention/CAMERA-BIBLE.md), [scripts/mccheck/check/README.md](scripts/mccheck/check/README.md) |
| **Building sets/shots fast & safely in Python** (`Stage`, `ShotBuilder`, `floor_crack`) | [scripts/safecraft.py](scripts/safecraft.py) & `templates/` |
| **Expanding visual value with Minecraft UI (`hud`, `tradeGui`, `craftGrid`, `actionBar`, `chickHud`, `chatHud`)** | [skills/minecraft-story/ENGINE_API.md](skills/minecraft-story/ENGINE_API.md), [topics/explainer/README.md](topics/explainer/README.md), [topics/server-lore/README.md](topics/server-lore/README.md) |
| **Need valid `direction.json` fields, acts, FX, or skins** | [skills/minecraft-story/ENGINE_API.md](skills/minecraft-story/ENGINE_API.md), [topics/CHARACTERS.md](topics/CHARACTERS.md), [scripts/mcshort/GOTCHAS.md](scripts/mcshort/GOTCHAS.md) |
| **"TTS pacing too slow / SFX quiet / sad music looped"** | [docs/retention/VOICE-AND-TTS.md](docs/retention/VOICE-AND-TTS.md), `topics/<topic>/SOUND.md` |
| **Pre-render QA (`preflight`, `smoke`, `ship`)** | `npm run preflight`, `npm run smoke -- <CompId>`, `npm run ship -- <CompId>` |

---

## Quick Setup & Daily Commands

```bash
npm ci && python3 scripts/setup_assets.py   # bootstrap Java textures once
npm run new -- "Title" --topic explainer     # scaffold sets/build_sets.py & anim/build_autokey.py
npm run tts -- <slug> && npm run narration -- build <slug> --require-alignment
npm run sound -- build <slug>
npm run stage -- <CompId>                    # rebuilds stale .py, runs preflight.py & gate.py
npm run smoke -- <CompId>                    # renders 6-8 frame PNG sheet out/smoke/<slug>/sheet.png
npm run ship -- <CompId>                     # full pre-render verification + thumbnail check
```
