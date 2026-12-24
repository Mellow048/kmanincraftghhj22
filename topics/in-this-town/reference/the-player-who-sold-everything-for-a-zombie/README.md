# Reference: The Player Who Sold Everything For A Zombie

**Complete production bundle + the agent handbook it produced** — final MP4, full authored `McShort` source, shot log, contact sheet, craft analysis, the standards library, and [`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`](MAKING_A_VIDEO_THAT_IS_NOT_BORING.md).

- **Read first (agent handbook):** [`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`](MAKING_A_VIDEO_THAT_IS_NOT_BORING.md) — every flaw, fix and rule learned from this film + the studio's other productions (13 sections + pre-ship checklist).
- **Video:** [`ThePlayerWhoSoldEverythingForAZombie.mp4`](ThePlayerWhoSoldEverythingForAZombie.mp4) — `1080×1920`, `30 fps`, `1870 frames`, `62.33 s`, H.264/AAC, 39.3 MB (shipped round-3 cut, GitHub Actions run `51479489043`, release asset `render-141`).
- **Contact sheet:** [`contact-sheet-one-frame-per-shot.jpg`](contact-sheet-one-frame-per-shot.jpg) — one labeled frame per shot (29 tiles, key beat frame shown).
- **Shot log:** [`shot-log.md`](shot-log.md) — frame ranges, durations, narration lines and staging per shot.
- **Craft analysis:** [`ANALYSIS.md`](ANALYSIS.md) — the story architecture, setup→payoff ledger, and the round-3 + round-4 defect audit.
- **Full Authored Source (`source/`):** [`narration.md`](source/narration.md), [`sound.json`](source/sound.json), [`sets/build_sets.py`](source/sets/build_sets.py), [`anim/build_autokey.py`](source/anim/build_autokey.py), [`review.md`](source/review.md), [`PLAN.md`](source/PLAN.md), [all 7 standards](source/standards/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md).

## Source Files Included (`source/`)

| Path | What it is |
|---|---|
| `narration.md` | 29 numbered lines across 6 TTS clips (`01-hook` … `06-cure`) with deliberate pauses. |
| `sound.json` / `sound.lock.json` | Music bed, ambience and word-synced SFX plan (`edge-tts` `en-US-GuyNeural`, `--rate=+10%`). |
| `sets/build_sets.py` + `sets/*.voxel.json` | Procedural market/plaza set with a 3-block tall glass cage + 5 lighting variants (`market-day/dusk/night/dawn/cured`), tree ring, fog. |
| `anim/build_autokey.py` → `autokey.json`, `shots.json`, `project.json` | 29-shot choreography: locked/static cameras per beat, InThisTown skin for Sam, physical prop handoffs, stored-crossing item flights, burst allowlist. |
| `anim/cast/` | Cast definitions (Sam, Mr. Wren zombie/librarian, King Villager, witch, iron golem). |
| `audio/` | `timing.json`, `words.json`, `narration.mp3`, `mix.mp3` from the shipped build. |
| `review.md` / `PLAN.md` | QA record (gate/preflight/frame evidence/self-review) and production plan. |
| `standards/` | All 7 studio standards including `MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`. |

## What to study

1. **Story architecture (ServerLore):** a player sells every diamond for a golden apple and a cage to protect a zombie librarian; the King gives three days; the library has no cure; a witch gives a weakness potion he is afraid to use; on day three he throws it and feeds the last apple just before the golem's arm falls. Every prop is planted (apple, potion, cage, threat) and every plant pays off.
2. **Deterministic claims sold the setup:** day one groan, day two lantern, day three King + golem, "Time is up, smash the zombie", golem stomp, potion splash, golden apple, white cure sparks, gold OPEN board + Subscribe CTA.
3. **Round-3 hardening:** burst allowlist (only consequence bursts), shot 26 split into close two-shot → hard cut wide, shot 23 single locked camera with 4 distinct staging beats, golem kept in frame.
4. **Round-4 lessons (see `MAKING_A_VIDEO_THAT_IS_NOT_BORING.md` §9.2):** the potion was still a tiny untinted edge-on sliver in shots 15/16/17/23 and shot 24's line said "tripped" while the staging was a kneel + scripted drop. The handbook specifies the engine fixes (`Item.tsx` overlay tint, `Actors.tsx` upright item grip, `Mob.tsx` humanoid item anchor + world-upright basis, `compile.ts` `spriteOverlayTint`, Tester mirror), the shot redesigns, and the rewrite of line [24] to *"He ran for the cage and threw the weakness potion at Mr. Wren."*

> **Snapshot note:** the MP4 in this folder is the round-3 render (`render-141`). The round-4 potion/throw patch is specified in the handbook and is staged for a CI re-render + frame-exact splice into a follow-up asset; refresh this folder's MP4/contact sheet when that lands.

See also: [`topics/in-this-town/reference/README.md`](../README.md) and the studio's [`references/ServerLore/`](../../../../references/ServerLore/).
